"""Repeat the 14 sanitized raw/envelope pairs as one fresh, bounded study."""

import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import time

from claim_pairs import CUTOFF, ENV, PLAN, RESULT, check_sizes
from collect_tool_outputs import HERE, ROOT, git, read_json, read_jsonl
from ra_chain import CONTEXT, MODEL, MODEL_DIR, THREADS, TOKENS, WEIGHTS, save, utc
from ra_sources import check
from run_model import digest, index_tools, render_prompt, require_under_runs
from verify_tool_evidence import verify

PROJECT = ROOT / "runs/aipostdoc_real_project_benchmark_2026-12-16"
EVIDENCE = ROOT / "runs/aipostdoc_claim_linked_tool_evidence_2026-12-16"
BANK = PROJECT / "bank-05"
PRIOR = EVIDENCE / "matched-02"
TOOLS = {"raw": BANK / "tool-outputs.jsonl",
         "envelope": EVIDENCE / "replay-01/structured-tool-outputs.jsonl"}
PINS = {"raw": "8d7b9b61a7c766bec57b44838520f7b1a4aba1c2f8b28b5deab6bb5f7272c4f6",
        "envelope": "564d255d225536528e3d2879e1a4db59c14065cdb25146186270c7487994373b"}


def matched_inputs():
    old = verify(PROJECT, EVIDENCE, PRIOR)
    check(old["indexed_fields_checked"] == 95 and len(old["paired_cases"]) == 11
          and old["runs"]["envelope"]["missing"] == ["AP01-B", "AP02-A", "AP02-B"],
          "Unexpected original archive")
    check(digest(BANK / "inputs.jsonl") ==
          "a21839544e43902d880e690409282f2d93ad11a88fbf77a3f175da9a3b152b93"
          and all(digest(path) == PINS[arm] for arm, path in TOOLS.items()), "Source drift")
    pairs = read_json(PRIOR / "paired-manifest.json")["pairs"]
    tasks = read_jsonl(BANK / "inputs.jsonl")
    labels = {t["id"] for t in tasks}
    data = {arm: index_tools(read_jsonl(path), {p["id"] for p in pairs}) for arm, path in TOOLS.items()}
    prompts = {}
    for task in tasks:
        if task["tool"]:
            name = task["id"]
            prompts[name] = {a: render_prompt(task, d[name], labels)[0] for a, d in data.items()}
    return pairs, prompts


def check_run(work):
    m = read_json(work / "paired-manifest.json")
    check(m["status"] == "complete" and 0 < m["elapsed_seconds"] <= 10800
          and m["start"] + m["elapsed_seconds"] <= m["deadline"] <= CUTOFF,
          "Expected a complete on-time repeat")
    report = verify(PROJECT, EVIDENCE, work)
    pairs, prompts = matched_inputs()
    check(pairs == m["pairs"] and report["paired_cases"] == list(prompts), "Missing pair")
    check(digest(work / "sizes.json") == m["sizes_sha256"], "Changed token preflight")
    sizes = read_json(work / "sizes.json")
    check_sizes(prompts, sizes)
    for arm in TOOLS:
        check(not report["runs"][arm]["labeled"], "Task label in prompt")
        for row in read_jsonl(work / f"{arm}.jsonl"):
            check(row["usage"]["prompt_tokens"] == sizes[row["id"]][arm]["prompt_tokens"]
                  and 0 < row["usage"]["completion_tokens"] <= TOKENS, "Generation token drift")
    print("Verified", len(pairs), "intact pairs and", report["indexed_fields_checked"], "fields")
    return report


def repeat(work, python):
    check(all(os.environ.get(k) == v for k, v in ENV.items()), f"Use {ENV}")
    start = time.time()
    deadline = min(CUTOFF, start + 10800)
    check(deadline > start, "Campaign closed")
    work.mkdir(parents=True, exist_ok=False)
    manifest = work / "paired-manifest.json"
    meta = dict(command=[sys.executable, *sys.argv], git=git(ROOT, "rev-parse", "HEAD"),
                plan=PLAN, result=RESULT, start=start, started_utc=utc(start), status="preflight",
                deadline=deadline, deadline_utc=utc(deadline), environment=ENV, commands=[],
                output=str(work), tool_sha256=PINS, launcher_sha256=digest(Path(__file__)))
    save(manifest, meta)

    def run(command, output, payload=None):
        argv = list(map(str, command))
        meta["commands"].append(argv)
        save(manifest, meta)
        with (work / output).open("x") as log:
            subprocess.run(argv, input=payload, stdout=log, cwd=ROOT, text=True, check=True,
                           timeout=deadline-time.time())

    try:
        pairs, prompts = matched_inputs()
        meta["pairs"] = pairs
        run([python, HERE / "ra_read_options.py", "_tokenize"], "chatml.json", json.dumps(prompts))
        tokenized = read_json(work / "chatml.json")
        check(tokenized["llama_cpp"] == "0.3.16" and tokenized["model"] == WEIGHTS[MODEL + ".gguf"],
              "Wrong tokenizer")
        sizes = tokenized["sizes"]
        # The tokenizer sorts JSON object keys. Restore the frozen input order.
        sizes = {k: sizes[k] for k in prompts}
        check_sizes(prompts, sizes)
        for pair in pairs:
            check(all(sizes[pair["id"]][a]["prompt_sha256"] == pair[a] for a in TOOLS),
                  "Changed paired prompt")
        save(work / "sizes.json", sizes)
        meta["sizes_sha256"] = digest(work / "sizes.json")
        args = [python, HERE / "run_model.py", "--work", BANK, "--model", MODEL_DIR / (MODEL + ".gguf"),
                "--model-name", MODEL, "--model-sha256", WEIGHTS[MODEL + ".gguf"],
                "--until", utc(deadline), "--condition", "model_plus_tool",
                "--context", CONTEXT, "--tokens", TOKENS, "--threads", THREADS]
        for filename, expected in WEIGHTS.items():
            if filename != MODEL + ".gguf":
                args.extend(["--source-shard", MODEL_DIR / filename, expected])
        for preflight in (True, False):
            for arm, path in TOOLS.items():
                command = [*args, "--tool-outputs", path, "--output", work / f"{arm}.jsonl"]
                if preflight:
                    run(command + ["--preflight-only"], arm + "-preflight.json")
                    info = read_json(work / (arm + "-preflight.json"))
                    check(info["status"] == "preflight_passed" and info["task_ids"] == list(prompts),
                          "Preflight failed")
                    print("Preflight", arm, "largest ChatML prompt",
                          max(s[arm]["prompt_tokens"] for s in sizes.values()), flush=True)
                else:
                    meta["status"] = "running"
                    run(command, arm + ".log")
                    check(all(r["finish_reason"] == "stop" for r in read_jsonl(work / f"{arm}.jsonl")),
                          "Truncation")
                    print("Finished", arm, flush=True)
        meta.update(status="complete", elapsed_seconds=time.time()-start)
        save(manifest, meta)
        save(work / "verification.json", check_run(work))
    except BaseException as exc:
        meta.update(status="partial", error=repr(exc), elapsed_seconds=time.time()-start)
        raise
    finally:
        meta["finished_utc"] = utc(start + meta["elapsed_seconds"])
        save(manifest, meta)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("--generate", metavar="MODEL_PYTHON", type=Path,
                        help="Use the cached model interpreter to start a fresh comparison")
    args = parser.parse_args()
    folder = require_under_runs(args.work, "work")
    if args.generate:
        repeat(folder, args.generate.absolute())
    else:
        check_run(folder)
