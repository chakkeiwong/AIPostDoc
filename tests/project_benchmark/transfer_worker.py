"""Local, bounded first responses to an exported set of multiple-choice prompts."""

import importlib.metadata
import json
import os
from contextlib import closing
from datetime import datetime
from pathlib import Path
import platform
import subprocess
import sys
import time

from collect_tool_outputs import HERE, ROOT, git, read_json, read_jsonl
from ra_chain import (CONTEXT, DECODING, MARGIN, MODEL, MODEL_DIR, THREADS, WEIGHTS,
                      measure, messages, save, text_hash, utc)
from ra_sources import check, compact
from run_model import cpu_model_name, digest, require_under_runs

HOME = ROOT / "runs/aipostdoc_review_transfer_2026-12-18"
PYTHON = ROOT / "runs/reuse_2026_12_15/replay-clean-02/envs/local/bin/python"
PLAN = "docs/plans/aipostdoc_review_transfer_2026-12-18.md"
RESULT = "docs/AIpostdoc/results/aipostdoc_review_transfer_2026-12-18.md"
ENV = dict(CUDA_VISIBLE_DEVICES="-1", OMP_NUM_THREADS=str(THREADS),
           OPENBLAS_NUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1")
CUTOFF = datetime.fromisoformat("2026-12-19T05:55:25+08:00").timestamp()
TIME_CAP, CALL_CAP = 18 * 3600, 400


def response_format(fields):
    properties = {k: {"type": "string", "enum": options} for k, options in fields.items()}
    return {"type": "json_object", "schema": {"type": "object", "properties": properties,
            "required": list(fields), "additionalProperties": False}}


def validate_answer(row, task):
    fields = task["fields"]
    check(row["id"] == task["id"] and row["prompt_sha256"] == text_hash(task["prompt"]),
          "Changed question or schedule")
    value = json.loads(row["answer"])
    check(row["finish_reason"] == "stop" and isinstance(value, dict)
          and list(value) == list(fields) and all(value[k] in choices for k, choices in fields.items()),
          "Invalid first answer")
    usage = row["usage"]
    check(0 < usage["prompt_tokens"] < CONTEXT - DECODING["max_tokens"] - MARGIN
          and 0 < usage["completion_tokens"] <= DECODING["max_tokens"]
          and usage["total_tokens"] == usage["prompt_tokens"] + usage["completion_tokens"],
          "Invalid completion size")
    return value


def worker(folder):
    """Only opens the prompt export, run metadata and weights. No grading inputs."""
    check(all(os.environ.get(k) == v for k, v in ENV.items()), "CPU runtime mismatch")
    check(importlib.metadata.version("llama-cpp-python") == "0.3.16", "Different llama.cpp binding")
    info = read_json(folder / "manifest.json")
    tasks = read_json(folder / "inputs.json")
    check(digest(folder / "inputs.json") == info["inputs_sha256"], "Input mismatch")
    for name, expected in WEIGHTS.items():
        check(digest(MODEL_DIR / name) == expected, "Weight mismatch " + name)
    from llama_cpp import Llama

    with closing(Llama(model_path=str(MODEL_DIR / (MODEL + ".gguf")), chat_format="chatml",
                       n_ctx=CONTEXT, n_gpu_layers=0, n_threads=THREADS,
                       n_threads_batch=THREADS, seed=0, verbose=False)) as model:
        sizes = measure(model, {t["id"]: {"first": t["prompt"]} for t in tasks})
        save(folder / "sizes.json", sizes)
        maximum = max(v["first"]["prompt_tokens"] for v in sizes.values())
        check(len(sizes) == len(tasks) and maximum < CONTEXT - MARGIN - DECODING["max_tokens"],
              f"Duplicate tasks or prompt overflow ({maximum})")
        print("Preflight", len(tasks), "prompts. Maximum", maximum, flush=True)
        with (folder / "answers.jsonl").open("x") as out, (folder / "attempts.log").open("x") as log:
            for i, t in enumerate(tasks, 1):
                check(time.time() < info["deadline"], "Deadline reached")
                model.reset()
                start = time.monotonic()
                print(t["id"], file=log, flush=True)
                result = model.create_chat_completion(messages=messages(t["prompt"]),
                                                      response_format=response_format(t["fields"]),
                                                      **DECODING)
                choice = result["choices"][0]
                row = dict(id=t["id"], prompt_sha256=text_hash(t["prompt"]),
                           answer=choice["message"]["content"], usage=result["usage"],
                           finish_reason=choice["finish_reason"], seconds=time.monotonic()-start,
                           finished=time.time())
                out.write(compact(row) + "\n")
                out.flush()
                validate_answer(row, t)
                check(row["usage"]["prompt_tokens"] == sizes[t["id"]]["first"]["prompt_tokens"],
                      "ChatML token mismatch")
                print(i, "/", len(tasks), round(row["seconds"], 1), "seconds", flush=True)


def remaining():
    seconds, calls = TIME_CAP, CALL_CAP
    for path in HOME.glob("*/manifest.json"):
        m = read_json(path)
        if m.get("model") != MODEL:
            continue
        check(m["status"] in ("complete", "partial"), "Resolve an unfinished run first")
        seconds -= m["elapsed_seconds"]
        calls -= m["attempts"]
    return seconds, calls


def launch(folder, stage, tasks):
    folder = require_under_runs(folder, "run")
    check(folder.parent == HOME and tasks, "Use a new direct subdirectory of " + str(HOME))
    seconds, calls = remaining()
    start = time.time()
    deadline = min(CUTOFF, start + seconds)
    check(start < deadline and len(tasks) <= calls, "Campaign budget exhausted")
    check(len({t["id"] for t in tasks}) == len(tasks), "Repeated input")
    folder.mkdir(parents=True, exist_ok=False)
    save(folder / "inputs.json", tasks)
    path = folder / "manifest.json"
    cmd = [str(PYTHON), "-B", str(Path(__file__)), str(folder)]
    m = dict(stage=stage, status="running", command=[sys.executable, *sys.argv], worker=cmd,
             start=start, started_utc=utc(start), deadline=deadline, calls_available=calls,
             seconds_available=seconds, plan=PLAN, result=RESULT, output=str(folder),
             git=git(ROOT, "rev-parse", "HEAD"), environment=ENV, cpu=cpu_model_name(),
             platform=platform.platform(), gpu="intentionally hidden", model=MODEL, weights=WEIGHTS,
             python=subprocess.check_output([str(PYTHON), "-V"], text=True).strip(),
             llama_cpp="0.3.16", chat="chatml", threads=THREADS, context=CONTEXT, decoding=DECODING,
             inputs_sha256=digest(folder / "inputs.json"),
             scripts={p.name: digest(p) for p in HERE.glob("transfer*.py")})
    save(path, m)
    try:
        subprocess.run(cmd, env={**os.environ, **ENV}, timeout=deadline-time.time(), check=True)
        check(time.time() <= deadline, "Late completion")
        m["status"] = "complete"
    except BaseException as exc:
        m.update(status="partial", error=repr(exc))
        raise
    finally:
        end = time.time()
        log = folder / "attempts.log"
        m.update(elapsed_seconds=end-start, finished_utc=utc(end),
                 attempts=len(log.read_text().splitlines()) if log.exists() else 0,
                 files={p.name: digest(p) for p in (log, folder / "answers.jsonl", folder / "sizes.json")
                        if p.is_file()})
        save(path, m)


def verify(folder, stage, tasks):
    m = read_json(folder / "manifest.json")
    check(m["stage"] == stage and m["status"] == "complete" and m["attempts"] == len(tasks)
          and m["start"] + m["elapsed_seconds"] <= m["deadline"] <= CUTOFF, "Invalid run")
    check(m["environment"] == ENV and m["weights"] == WEIGHTS and m["decoding"] == DECODING
          and m["threads"] == THREADS and m["context"] == CONTEXT and m["llama_cpp"] == "0.3.16",
          "Changed runtime")
    check(digest(folder / "inputs.json") == m["inputs_sha256"]
          and read_json(folder / "inputs.json") == tasks, "Changed prompts")
    for name in ("sizes.json", "answers.jsonl", "attempts.log"):
        check(m["files"][name] == digest(folder / name), "Changed " + name)
    check((folder / "attempts.log").read_text().splitlines() == [t["id"] for t in tasks],
          "Changed call sequence")
    rows = read_jsonl(folder / "answers.jsonl")
    sizes = read_json(folder / "sizes.json")
    for row, t in zip(rows, tasks, strict=True):
        validate_answer(row, t)
        size = sizes[t["id"]]["first"]
        check(m["start"] <= row["finished"] <= m["deadline"]
              and row["prompt_sha256"] == size["prompt_sha256"]
              and row["usage"]["prompt_tokens"] == size["prompt_tokens"], "Mismatched answer")
    return rows


if __name__ == "__main__":
    worker(require_under_runs(Path(sys.argv[1]), "run"))
