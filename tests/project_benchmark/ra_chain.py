"""Run and replay the fixed ResearchAssistant search versus source-chain screen."""

import argparse
import asyncio
from datetime import datetime, timezone
from hashlib import sha256
import importlib.metadata
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import time

from collect_tool_outputs import HERE, ROOT, git, read_json, read_jsonl
from ra_sources import check, collect, compact, validate_inputs
from run_model import cpu_model_name, digest, require_under_runs

PLAN = "docs/plans/aipostdoc_sequential_researchassistant_chain_2026-12-16.md"
RESULT = "docs/AIpostdoc/results/aipostdoc_sequential_ra_chain_2026-12-16_result.md"
CUTOFF = datetime.fromisoformat("2026-12-17T01:20:00+08:00").timestamp()
CAP = {"pilot": 600, "full": 7200}
MODEL_DIR = ROOT / "runs/aipostdoc_real_project_benchmark_2026-12-16/7b-prep-01/model"
MODEL = "qwen2.5-7b-instruct-q4_k_m"
WEIGHTS = {
    MODEL + ".gguf": "1875fb29e8c91c86615c00e92d8b4114e56bc24359adb5a8db8b36452fae4a49",
    MODEL + "-00001-of-00002.gguf": "dfce12e3862a5283ccfb88221b48480e58745165de856439950d0f22590580db",
    MODEL + "-00002-of-00002.gguf": "539cf93f78e887edea1c04e2d7d8cdaca9d01dae9c9025bcb8accbe29df3d72a",
}
CONTEXT, TOKENS, MARGIN, THREADS = 4096, 512, 128, 6
DECODING = dict(temperature=0, top_k=1, top_p=1.0, seed=0, max_tokens=TOKENS)
STRING = {"type": "string"}
STRINGS = {"type": "array", "items": STRING}
FIELDS = dict(decision=STRING, evidence_refs=STRINGS, uncertainties=STRINGS, next_check=STRING)
FORMAT = {"type": "json_object", "schema": {
    "type": "object", "properties": FIELDS, "required": list(FIELDS), "additionalProperties": False}}


def utc(timestamp):
    return datetime.fromtimestamp(timestamp, timezone.utc).isoformat()


def save(path, info):
    path.write_text(json.dumps(info, indent=2, ensure_ascii=False) + "\n")


def text_hash(value):
    return sha256(value.encode()).hexdigest()


def check_answer(row):
    value = json.loads(row["answer"])
    check(row["finish_reason"] == "stop" and isinstance(value, dict) and value.keys() == FIELDS.keys()
          and all(isinstance(value[k], str) for k in ("decision", "next_check"))
          and all(isinstance(value[k], list) and all(isinstance(s, str) for s in value[k])
                  for k in ("evidence_refs", "uncertainties")), "Incomplete or invalid answer")
    check(row["usage"]["prompt_tokens"] == row["prompt_tokens"]
          and 0 < row["usage"]["completion_tokens"] <= TOKENS, "Unexpected token usage")


def order(sizes, phase):
    ids = list(sizes)
    if phase == "pilot":
        ordered = sorted(ids, key=lambda k: sizes[k]["chain"]["prompt_tokens"])
        ids = [ordered[0], ordered[-1]]
    for i, name in enumerate(ids):
        for arm in (("chain", "search") if i % 2 else ("search", "chain")):
            yield name, arm


def check_sizes(sizes, prompts):
    check(list(sizes) == list(prompts), "Wrong task list")
    for name, pair in prompts.items():
        check(set(sizes[name]) == {"search", "chain"} and
              pair["chain"].startswith(pair["search"] + "\n"), f"Unmatched {name}")
        for arm, prompt in pair.items():
            size = sizes[name][arm]
            check(size["prompt_sha256"] == text_hash(prompt), "Changed prompt")
            check(0 < size["prompt_tokens"] < CONTEXT - TOKENS - MARGIN,
                  f"Context exceeded at {name} {arm} ({size['prompt_tokens']} tokens)")


def inspect_run(path, inputs, prompts, phase, allow_partial=False):
    record = read_json(path / "manifest.json")
    check(record["phase"] == phase and record["inputs_sha256"] == digest(inputs / "inputs.json"),
          "Incompatible input snapshot or stage")
    check(record["status"] == "complete" or allow_partial and record["status"] == "partial",
          "Missing completed prerequisite")
    check(record["weights"] == WEIGHTS and record["decoding"] == DECODING and
          record["context"] == CONTEXT and record["threads"] == THREADS and
          record["environment"]["CUDA_VISIBLE_DEVICES"] == "-1", "Runtime drift")
    check(digest(path / "sizes.json") == record["sizes_sha256"], "Changed size report")
    sizes = read_json(path / "sizes.json")
    check_sizes(sizes, prompts)
    if phase == "preflight":
        return sizes, []
    check(record["deadline"] <= min(CUTOFF, record["start"] + CAP[phase]), "Deadline drift")
    answers = path / "answers.jsonl"
    check(record["answers_sha256"] == digest(answers), "Changed answer file")
    rows = read_jsonl(answers)
    schedule = list(order(sizes, phase))
    check([(r["id"], r["condition"]) for r in rows] == schedule[:len(rows)]
          and (record["status"] == "partial" or len(rows) == len(schedule)), "Wrong assignment")
    valid = []
    for i, row in enumerate(rows):
        size = sizes[row["id"]][row["condition"]]
        check(all(row[k] == v for k, v in size.items()) and row["finished"] <= record["deadline"],
              "Answer does not match prompt or deadline")
        try:
            check_answer(row)
        except ValueError:
            if i == len(rows)-1 and record["status"] == "partial":
                break
            raise
        valid.append(row)
    return sizes, valid


def messages(prompt):
    return [{"role": "user", "content": prompt}]


def measure(model, prompts):
    from llama_cpp.llama_chat_format import format_chatml

    sizes = {}
    for name, pair in prompts.items():
        sizes[name] = {}
        for arm, prompt in pair.items():
            formatted = format_chatml(messages=messages(prompt))
            tokens = model.tokenize(formatted.prompt.encode(), add_bos=not formatted.added_special,
                                    special=True)
            sizes[name][arm] = dict(prompt_sha256=text_hash(prompt), prompt_tokens=len(tokens),
                                    chatml_sha256=text_hash(formatted.prompt))
    return sizes


def worker(inputs, work):
    info = read_json(work / "manifest.json")
    phase = info["phase"]
    prompts = validate_inputs(inputs)
    prior = None
    if phase in CAP:
        previous = Path(info["previous"])
        previous_phase = "preflight" if phase == "pilot" else "pilot"
        prior, rows = inspect_run(previous, inputs, prompts, previous_phase)
        old = read_json(previous / "manifest.json")
        check(old["runner_files"] == info["runner_files"] and old["llama_cpp"] == info["llama_cpp"],
              "Recheck changed runner or environment")
        if phase == "full":
            projection = old["elapsed_seconds"] - sum(row["seconds"] for row in rows)
            projection += 2 * len(prompts) * max(row["seconds"] for row in rows)
            print("Projected full seconds", round(projection, 1), flush=True)
            check(projection <= info["deadline"] - info["start"], "Pilot projection exceeds budget")
    for name, expected in WEIGHTS.items():
        check(digest(MODEL_DIR / name) == expected, "Weight digest mismatch " + name)
    from llama_cpp import Llama
    model = Llama(model_path=str(MODEL_DIR / (MODEL + ".gguf")), chat_format="chatml",
                  n_ctx=CONTEXT, n_gpu_layers=0, n_threads=THREADS, n_threads_batch=THREADS,
                  seed=0, verbose=False)
    sizes = measure(model, prompts)
    save(work / "sizes.json", sizes)
    print("Prompt lengths", {k: [s["prompt_tokens"] for s in v.values()]
                             for k, v in sizes.items()}, flush=True)
    check_sizes(sizes, prompts)
    check(prior is None or prior == sizes, "Preflight differs from model inputs")
    if phase == "preflight":
        return
    with (work / "answers.jsonl").open("x") as out:
        for name, arm in order(sizes, phase):
            check(time.time() < info["deadline"], "Deadline reached")
            model.reset()
            start = time.monotonic()
            response = model.create_chat_completion(messages=messages(prompts[name][arm]),
                                                    response_format=FORMAT, **DECODING)
            choice = response["choices"][0]
            row = dict(id=name, condition=arm, **sizes[name][arm], usage=response["usage"],
                       seconds=time.monotonic()-start, finished=time.time(),
                       finish_reason=choice["finish_reason"], answer=choice["message"]["content"])
            out.write(compact(row) + "\n")
            out.flush()
            print(name, arm, choice["finish_reason"], round(row["seconds"], 1), flush=True)
            check_answer(row)


def run(phase, inputs, work, previous):
    start = time.time()
    work.mkdir(parents=True, exist_ok=False)
    info = dict(phase=phase, status="running", start=start, started_utc=utc(start),
                command=[sys.executable, *sys.argv], cwd=str(Path.cwd()), python=sys.version,
                platform=platform.platform(), cpu=cpu_model_name(), gpu="intentionally hidden",
                environment={k: os.getenv(k) for k in ("CUDA_VISIBLE_DEVICES", "OMP_NUM_THREADS",
                             "OPENBLAS_NUM_THREADS", "PYTHONDONTWRITEBYTECODE")},
                commit=git(ROOT, "rev-parse", "HEAD"), plan=PLAN, result=RESULT,
                inputs=str(inputs), output=str(work), previous=str(previous) if previous else None,
                runner_files={k: digest(HERE / k) for k in
                              ("ra_chain.py", "ra_sources.py", "collect_tool_outputs.py", "run_model.py")})
    path = work / "manifest.json"
    save(path, info)
    try:
        if phase == "collect":
            asyncio.run(collect(work))
        else:
            deadline = min(CUTOFF, start + CAP.get(phase, 600))
            info.update(inputs_sha256=digest(inputs / "inputs.json"), deadline=deadline,
                        deadline_utc=utc(deadline), model_dir=str(MODEL_DIR), weights=WEIGHTS,
                        llama_cpp=importlib.metadata.version("llama-cpp-python"), chat_format="chatml",
                        context=CONTEXT, threads=THREADS, reserve=MARGIN, decoding=DECODING,
                        worker=[sys.executable, __file__, "_worker", str(inputs), str(work)])
            save(path, info)
            remaining = deadline - time.time()
            check(remaining > 0, "Campaign closed")
            # The parent enforces the deadline even during native inference.
            subprocess.run(info["worker"], check=True, timeout=remaining)
        info.update(status="complete", inputs_sha256=digest(inputs / "inputs.json"))
    except BaseException as error:
        info.update(status="partial", error=repr(error))
        raise
    finally:
        end = time.time()
        info.update(finished_utc=utc(end), elapsed_seconds=end-start)
        for name in ("sizes.json", "answers.jsonl", "calls.jsonl"):
            if (work / name).exists():
                info[Path(name).stem + "_sha256"] = digest(work / name)
        save(path, info)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=["collect", "preflight", "pilot", "full", "verify", "_worker"])
    parser.add_argument("inputs", type=Path)
    parser.add_argument("output", nargs="?", type=Path)
    parser.add_argument("--previous", type=Path)
    args = parser.parse_args()
    inputs = require_under_runs(args.inputs, "inputs")
    if args.phase == "verify":
        prompts = validate_inputs(inputs, review=True)
        work = require_under_runs(args.output, "output")
        phase = read_json(work / "manifest.json")["phase"]
        _, rows = inspect_run(work, inputs, prompts, phase, allow_partial=True)
        print("Verified", len(rows), "valid answers and", len(rows)//2, "intact pairs")
        return
    check(os.environ.get("CUDA_VISIBLE_DEVICES") == "-1", "Set CUDA_VISIBLE_DEVICES=-1")
    if args.phase == "collect":
        run("collect", inputs, inputs, None)
        return
    check(args.output is not None, "Specify a new output directory")
    work = require_under_runs(args.output, "output")
    if args.phase == "_worker":
        worker(inputs, work)
        return
    if args.phase in CAP:
        check(args.previous is not None, "Specify the previous stage with --previous")
    run(args.phase, inputs, work, args.previous)


if __name__ == "__main__":
    main()
