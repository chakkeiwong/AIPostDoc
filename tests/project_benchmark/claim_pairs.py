"""Compare citation formats on matched claims and missing evidence, using cached assets."""

import argparse
from contextlib import closing
from datetime import datetime
import importlib.metadata
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import time

from collect_tool_outputs import HERE, ROOT, git, read_json, read_jsonl
from ra_chain import (CONTEXT, DECODING, MARGIN, MODEL, MODEL_DIR, STRING, STRINGS,
                      THREADS, TOKENS, WEIGHTS, measure, messages, save, text_hash, utc)
from ra_source_use import ENV, FORMAT, INSTRUCTION, bank, build_inputs
from ra_sources import check, compact
from run_model import cpu_model_name, digest, require_under_runs

PLAN = "docs/plans/aipostdoc_reuse_closure_2026-12-17.md"
RESULT = "docs/AIpostdoc/results/aipostdoc_reuse_closure_2026-12-17_result.md"
ARCHIVE = ROOT / "runs/aipostdoc_source_use_2026-12-17/inputs-01"
CUTOFF = datetime.fromisoformat("2026-12-18T09:25:00+08:00").timestamp()
CAP = {"format": 3600, "diagnostic": 3 * 3600, "isolate": 3600, "transfer": 6 * 3600}
SPLIT = """Audit the claim using only the supplied source passages. Queries, the claim itself and tool judgments are not source evidence. Each locator.page is a 1-based physical PDF page.
Return one JSON object. In title and identifier give the exact paper title and citation identifier (DOI or PDF path). In page give the physical page number as text and in quotation copy the decisive words or equation verbatim. If no passage settles the claim, leave page and quotation empty. In decision state supported, contradicted, conditional or unestablished. In explanation explain why, including the controlling condition or distinction. If the passages do not settle the claim, say unestablished and name the missing evidence in uncertainties. Give a specific next source check in next_check."""
SPLIT_FIELDS = dict(title=STRING, identifier=STRING, page=STRING, quotation=STRING,
                    decision=STRING, explanation=STRING, uncertainties=STRINGS, next_check=STRING)
SELECT = """Audit the claim using only the supplied source passages. Queries, the claim itself and tool judgments are not source evidence. Each locator.page is a 1-based physical PDF page.
Return one JSON object. In slot select the one passage that settles the claim, using its slot number as text. The software will cite its paper, page and exact text for you. Choose none if no passage settles the claim. In decision state supported, contradicted, conditional or unestablished. In explanation explain why, including the controlling condition or distinction. If the passages do not settle the claim, say unestablished and name the missing evidence in uncertainties. Give a specific next source check in next_check."""
SELECT_FIELDS = dict(slot={"type": "string", "enum": ["1", "2", "none"]}, decision=STRING,
                     explanation=STRING, uncertainties=STRINGS, next_check=STRING)


def response_format(fields):
    return {"type": "json_object", "schema": {
        "type": "object", "properties": fields, "required": list(fields),
        "additionalProperties": False}}


FORMATS = {"original": FORMAT, "separate": response_format(SPLIT_FIELDS),
           "select": response_format(SELECT_FIELDS)}
INSTRUCTIONS = {"original": INSTRUCTION, "separate": SPLIT, "select": SELECT}
SECOND_CLAIM = ("The Deep State Space model can handle missing target observations "
                "by omitting their corresponding likelihood terms.")


def paired_prompts(claims, source, evidence, arms=("original", "separate")):
    """The record and the claim stay identical across answer formats."""
    identity = {k: source[k] for k in ("title", "version", "citation_identifier")}
    groups = {}
    for name, claim in claims.items():
        header = "Claim: " + claim + "\nPaper: " + compact(identity) + "\n"
        for context, payload in evidence.items():
            suffix = "\n\nRetrieved research evidence\n" + compact(payload)
            group = {}
            for arm in arms:
                prompt = header + INSTRUCTIONS[arm] + suffix
                check(not any(tag.casefold() in prompt.casefold() for tag in
                              (*claims, "/home/", '"task_id"', '"must_include"', '"key_quotes"',
                               '"answer_key"', '"library_root"', '<|im_start|>', '<|im_end|>')),
                      "Label, key, local path or delimiter in prompt")
                group[arm] = prompt
            groups[name + "/" + context] = group
    return groups


def format_inputs(review):
    check(digest(ARCHIVE / "inputs.json") ==
          "6dc08854120a0ecaaefa6c9ad0257f9cfc7f9bbff40aa1635003dcc077472d7d",
          "Wrong four-claim archive")
    earlier = build_inputs(ARCHIVE, review=review)
    _, sources, tasks = bank()
    task, = [t for t in tasks if t["id"] == "RANG02"]
    row, = [r for r in read_jsonl(ARCHIVE / "calls.jsonl") if r["id"] == task["id"]]
    search, read, _ = row["calls"]
    metadata = dict(search["result"])
    metadata.pop("library_root", None)
    hit, = read["result"]["passages"]
    check(hit["locator"]["page"] == 6, "Wrong reader hit")
    groups = paired_prompts({"RANG02": task["claim"], "RANG02B": SECOND_CLAIM},
                            sources[task["source_id"]], {"reader": {"passages": [hit]},
                                                        "metadata": metadata})
    check(groups["RANG02/metadata"]["original"] == earlier["RANG02"]["search"],
          "Baseline input changed")
    return groups


def isolate_inputs(library):
    """Give both opposing Rangapuram claims the same sole source passage."""
    sid = "rangapuram2018"
    source, claims, data = library[sid]
    passage, = [p for p in data["first"]["passages"] if p["locator"]["page"] == 6]
    evidence = {"single": {"passages": [dict(passage, slot="1")]}}
    return paired_prompts(claims, source, evidence, ("separate", "select"))


def prepare_inputs(stage, review, parent):
    if stage == "format":
        return format_inputs(review)
    from claim_sources import verify as sources

    library = sources(parent / "sources-01", review=review)
    ids = list(library)
    check(ids[:2] == ["rangapuram2018", "pearl2009"], "Wrong diagnostic papers")
    if stage == "isolate":
        return isolate_inputs(library)
    keep = {"diagnostic": ids[:2], "transfer": ids[2:]}[stage]
    prompts = {}
    for key in keep:
        source, claims, evidence = library[key]
        prompts.update(paired_prompts(claims, source, evidence, ("separate", "select")))
    check(len(prompts) == 8 * len(keep), "Wrong number of pairs")
    return prompts


def schedule(prompts):
    for i, (name, group) in enumerate(prompts.items()):
        # Alternate which format goes first both across claims and within a claim.
        arms = list(group)
        if (i + i // 2) % 2:
            arms.reverse()
        for arm in arms:
            yield name, arm


def check_sizes(prompts, sizes):
    check(list(prompts) == list(sizes), "Changed group order")
    for name, group in prompts.items():
        check(group.keys() == sizes[name].keys(), "Changed format assignment")
        for arm, prompt in group.items():
            size = sizes[name][arm]
            chat = ("<|im_start|>system\n<|im_end|>\n<|im_start|>user\n" +
                    prompt + "<|im_end|>\n<|im_start|>assistant\n")
            check(size["prompt_sha256"] == text_hash(prompt) and
                  size["chatml_sha256"] == text_hash(chat) and
                  0 < size["prompt_tokens"] < CONTEXT - TOKENS - MARGIN,
                  f"Wrong prompt or token budget at {name}/{arm}")


def check_row(row, size, schema, start, deadline):
    check(all(row[k] == v for k, v in size.items()), "Wrong prompt for answer")
    usage = row["usage"]
    check(row["finish_reason"] == "stop" and start <= row["finished"] <= deadline
          and usage["prompt_tokens"] == size["prompt_tokens"]
          and 0 < usage["completion_tokens"] <= TOKENS
          and usage["total_tokens"] == sum(usage[k] for k in ("prompt_tokens", "completion_tokens")),
          "Invalid or late completion")
    value = json.loads(row["answer"])
    check(isinstance(value, dict) and list(value) == schema["required"], "Wrong answer fields")
    for k, spec in schema["properties"].items():
        field = value[k]
        if spec == STRINGS:
            valid = isinstance(field, list) and all(isinstance(v, str) for v in field)
        else:
            valid = isinstance(field, str) and ("enum" not in spec or field in spec["enum"])
        check(valid, "Invalid field " + k)


def prepare(work, stage):
    check(time.time() < CUTOFF, "Campaign closed")
    prompts = prepare_inputs(stage, True, work.parent)
    work.mkdir(parents=True, exist_ok=False)
    save(work / "prompts.json", prompts)
    save(work / "study.json", dict(stage=stage, formats={a: FORMATS[a] for g in prompts.values()
                                 for a in g}, prompts_sha256=digest(work / "prompts.json"),
                                 prepared_utc=utc(time.time()), command=sys.argv))
    print("Prepared", len(list(schedule(prompts))), "prompts in", work)


def inputs(work, review=False):
    study = read_json(work / "study.json")
    prompts = read_json(work / "prompts.json")
    reference = prepare_inputs(study["stage"], review, work.parent)
    check(digest(work / "prompts.json") == study["prompts_sha256"] and prompts == reference
          and list(schedule(prompts)) == list(schedule(reference))
          and study["formats"] == {a: FORMATS[a] for g in reference.values() for a in g},
          "Prepared inputs or formats changed")
    return study, prompts


def worker(work):
    from llama_cpp import Llama

    manifest = read_json(work / "manifest.json")
    study, prompts = inputs(work)
    for filename, expected in WEIGHTS.items():
        check(digest(MODEL_DIR / filename) == expected, "Weight mismatch " + filename)
    with closing(Llama(model_path=str(MODEL_DIR / (MODEL + ".gguf")), chat_format="chatml",
                       n_ctx=CONTEXT, n_gpu_layers=0, n_threads=THREADS,
                       n_threads_batch=THREADS, seed=0, verbose=False)) as model:
        sizes = measure(model, prompts)
        save(work / "sizes.json", sizes)
        check_sizes(prompts, sizes)
        print("Preflight", len(list(schedule(prompts))), "prompts. Largest",
              max(s["prompt_tokens"] for group in sizes.values() for s in group.values()), flush=True)
        with (work / "answers.jsonl").open("x") as out:
            for name, arm in schedule(prompts):
                check(time.time() < manifest["deadline"], "Deadline reached")
                model.reset()
                start = time.monotonic()
                fmt = study["formats"][arm]
                result = model.create_chat_completion(messages=messages(prompts[name][arm]),
                                                      response_format=fmt, **DECODING)
                choice = result["choices"][0]
                row = dict(id=name, arm=arm, **sizes[name][arm], usage=result["usage"],
                           seconds=time.monotonic()-start, finished=time.time(),
                           finish_reason=choice["finish_reason"], answer=choice["message"]["content"])
                out.write(compact(row) + "\n")
                out.flush()
                print(name, arm, row["finish_reason"], round(row["seconds"], 1), flush=True)
                check_row(row, sizes[name][arm], fmt["schema"], manifest["start"], manifest["deadline"])


def launch(work):
    check(all(os.environ.get(k) == v for k, v in ENV.items()), f"Use {ENV}")
    check(importlib.metadata.version("llama-cpp-python") == "0.3.16", "Wrong runtime")
    study, _ = inputs(work)
    start = time.time()
    deadline = min(start + CAP[study["stage"]], CUTOFF)
    check(deadline > start, "Campaign closed")
    path = work / "manifest.json"
    check(not any((work / f).exists() for f in ("manifest.json", "answers.jsonl", "sizes.json")),
          "Preserve the prior attempt")
    record = dict(status="running", command=[sys.executable, *sys.argv], cwd=str(Path.cwd()),
                  output=str(work), plan=PLAN, result=RESULT, git=git(ROOT, "rev-parse", "HEAD"),
                  start=start, started_utc=utc(start), deadline=deadline, deadline_utc=utc(deadline),
                  stage=study["stage"], environment=ENV, python=sys.version, platform=platform.platform(),
                  cpu=cpu_model_name(), gpu="intentionally hidden", model_dir=str(MODEL_DIR),
                  weights=WEIGHTS, llama_cpp="0.3.16", decoding=DECODING, chat_format="chatml",
                  context=CONTEXT, reserve=MARGIN, threads=THREADS,
                  inputs_sha256=digest(work / "study.json"), prompts_sha256=study["prompts_sha256"],
                  runner_files={n: digest(HERE / n) for n in ("claim_pairs.py", "claim_sources.py", "ra_source_use.py",
                                "ra_chain.py", "ra_sources.py", "run_model.py", "collect_tool_outputs.py")},
                  worker=[sys.executable, __file__, "_worker", str(work)])
    save(path, record)
    try:
        subprocess.run(record["worker"], check=True, timeout=deadline-time.time())
        check(time.time() <= deadline, "Late completion")
        record["status"] = "complete"
    except BaseException as exc:
        record.update(status="partial", error=repr(exc))
        raise
    finally:
        end = time.time()
        record.update(elapsed_seconds=end-start, finished_utc=utc(end))
        for name in ("sizes", "answers"):
            artifact = work / ("sizes.json" if name == "sizes" else "answers.jsonl")
            if artifact.exists():
                record[name + "_sha256"] = digest(artifact)
        save(path, record)


def verify(work):
    study, prompts = inputs(work, review=True)
    m = read_json(work / "manifest.json")
    check(m["status"] == "complete" and m["stage"] == study["stage"] and
          m["deadline"] == min(CUTOFF, m["start"] + CAP[m["stage"]]) and
          0 < m["elapsed_seconds"] <= m["deadline"] - m["start"], "Not a complete on-time run")
    check(m["environment"] == ENV and m["weights"] == WEIGHTS and m["llama_cpp"] == "0.3.16"
          and m["decoding"] == DECODING and m["threads"] == THREADS and m["context"] == CONTEXT
          and m["reserve"] == MARGIN and m["chat_format"] == "chatml", "Runtime drift")
    check(m["inputs_sha256"] == digest(work / "study.json")
          and m["prompts_sha256"] == study["prompts_sha256"]
          and m["sizes_sha256"] == digest(work / "sizes.json")
          and m["answers_sha256"] == digest(work / "answers.jsonl"), "Artifact changed")
    sizes, rows = read_json(work / "sizes.json"), read_jsonl(work / "answers.jsonl")
    check_sizes(prompts, sizes)
    check([(r["id"], r["arm"]) for r in rows] == list(schedule(prompts)), "Unmatched answers")
    for r in rows:
        check_row(r, sizes[r["id"]][r["arm"]], study["formats"][r["arm"]]["schema"],
                  m["start"], m["deadline"])
    print("Verified", len(rows), "answers in", len(prompts), "groups.", m["answers_sha256"])
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    for name in ("prepare", "generate", "verify", "_worker"):
        cmd = commands.add_parser(name)
        if name == "prepare":
            cmd.add_argument("stage", choices=CAP)
        cmd.add_argument("work", type=Path)
    args = parser.parse_args()
    work = require_under_runs(args.work, "work")
    if args.action == "prepare":
        prepare(work, args.stage)
    elif args.action == "_worker":
        check(all(os.environ.get(k) == v for k, v in ENV.items()), "Wrong worker environment")
        worker(work)
    elif args.action == "generate":
        launch(work)
    else:
        verify(work)


if __name__ == "__main__":
    main()
