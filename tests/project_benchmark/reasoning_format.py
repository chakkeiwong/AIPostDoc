"""Change the system instruction and response contract without altering the frozen worker."""

from contextlib import closing
import importlib.metadata
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import time

from collect_tool_outputs import ROOT, git, read_json, read_jsonl
from ra_chain import save, text_hash, utc
from ra_sources import check, compact
from run_model import cpu_model_name, digest, require_under_runs
import transfer_worker as base

SYSTEM = "You are Qwen, created by Alibaba Cloud. You are a helpful assistant."
FORMATS = ("system", "short", "short-system", "open")


def messages(task):
    return [{"role": "system", "content": task["system"]}, {"role": "user", "content": task["prompt"]}]


def serialized(task):
    return ("<|im_start|>system\n" + task["system"] + "<|im_end|>\n<|im_start|>user\n" +
            task["prompt"] + "<|im_end|>\n<|im_start|>assistant\n")


def formats(stage, cases):
    from reasoning_cases import review
    from review_exercises import OPPOSITE

    check(stage in FORMATS, "Unknown response format")
    for c in cases:
        if stage == "open" and c["phrasing"]:
            continue
        item = review(c)
        if stage != "system":
            task = c["task"]
            item["prompt"] = "\n".join([
                "Use only these records. Judge the claim as supported, contradicted or unestablished.",
                "All records concern the same day. Official notices have equal standing unless "
                "priority is stated. If they conflict, leave the issue open.",
                "Claim: " + task["claim"], "Records:",
                *(f"{i}. {text}" for i, text in enumerate(task["passages"], 1)),
                'Return one JSON object with a single field "decision".'])
            item["fields"] = {"decision": list(OPPOSITE)}
        item["system"] = SYSTEM if stage.endswith("system") else ""
        item["constrained"] = stage != "open"
        item["id"] = text_hash(serialized(item))
        yield item, c, stage


def selection(task, row):
    check(row["id"] == task["id"] and row["prompt_sha256"] == text_hash(task["prompt"])
          and row["chatml_sha256"] == text_hash(serialized(task)), "Different message")
    if task["constrained"]:
        return base.validate_answer(row, task)
    check(row["finish_reason"] in ("stop", "length"), "Unexpected stop")
    usage = row["usage"]
    check(0 < usage["prompt_tokens"] < base.CONTEXT - base.DECODING["max_tokens"] - base.MARGIN
          and 0 < usage["completion_tokens"] <= base.DECODING["max_tokens"]
          and usage["total_tokens"] == usage["prompt_tokens"] + usage["completion_tokens"],
          "Invalid completion size")
    try:
        pairs = json.loads(row["answer"], object_pairs_hook=tuple)
    except (TypeError, ValueError):
        return None
    if (row["finish_reason"] == "stop" and isinstance(pairs, tuple) and len(pairs) == 1
            and pairs[0][0] == "decision" and pairs[0][1] in task["fields"]["decision"]):
        return dict(pairs)
    return None


def worker(folder):
    check(all(os.environ.get(k) == v for k, v in base.ENV.items()), "CPU settings changed")
    check(importlib.metadata.version("llama-cpp-python") == "0.3.16", "Version mismatch")
    info = read_json(folder / "manifest.json")
    tasks = read_json(folder / "inputs.json")
    check(info["inputs_sha256"] == digest(folder / "inputs.json"), "Changed schedule")
    for name, expected in base.WEIGHTS.items():
        check(digest(base.MODEL_DIR / name) == expected, "Changed model file")
    from llama_cpp import Llama
    from llama_cpp.llama_chat_format import format_chatml
    with closing(Llama(model_path=str(base.MODEL_DIR / (base.MODEL+".gguf")), chat_format="chatml",
                       n_ctx=base.CONTEXT, n_gpu_layers=0, n_threads=base.THREADS,
                       n_threads_batch=base.THREADS, seed=0, verbose=False)) as model:
        check(SYSTEM in model.metadata["tokenizer.chat_template"], "Unexpected system text")
        sizes = {}
        for item in tasks:
            formatted = format_chatml(messages=messages(item))
            check(formatted.prompt == serialized(item), "Unmatched ChatML")
            ids = model.tokenize(formatted.prompt.encode(), add_bos=not formatted.added_special, special=True)
            check(len(ids) < base.CONTEXT - base.MARGIN - base.DECODING["max_tokens"], "Prompt overflow")
            sizes[item["id"]] = dict(first=dict(prompt_tokens=len(ids),
                                               chatml_sha256=text_hash(formatted.prompt),
                                               prompt_sha256=text_hash(item["prompt"])))
        save(folder / "sizes.json", sizes)
        with (folder / "answers.jsonl").open("x") as out, (folder / "attempts.log").open("x") as log:
            for i, t in enumerate(tasks, 1):
                check(time.time() < info["deadline"], "Deadline reached")
                model.reset()
                fmt = base.response_format(t["fields"]) if t["constrained"] else None
                start = time.monotonic()
                print(t["id"], file=log, flush=True)
                result = model.create_chat_completion(messages=messages(t), response_format=fmt, **base.DECODING)
                choice = result["choices"][0]
                row = dict(id=t["id"], prompt_sha256=text_hash(t["prompt"]),
                           chatml_sha256=text_hash(serialized(t)), answer=choice["message"]["content"],
                           finish_reason=choice["finish_reason"], usage=result["usage"],
                           seconds=time.monotonic()-start, finished=time.time())
                print(compact(row), file=out, flush=True)
                selection(t, row)
                check(row["usage"]["prompt_tokens"] == sizes[t["id"]]["first"]["prompt_tokens"],
                      "Different prompt lengths")
                print(i, "/", len(tasks), round(row["seconds"], 1), "seconds", flush=True)


def launch(folder, stage, tasks):
    folder = require_under_runs(folder, "format comparison")
    check(folder.parent == base.HOME and stage in FORMATS and tasks, "Invalid stage")
    seconds, calls = base.remaining()
    start = time.time()
    deadline = min(base.CUTOFF, start+seconds)
    check(start < deadline and len(tasks) <= calls, "Budget exhausted")
    check(len({t["id"] for t in tasks}) == len(tasks), "Duplicate task")
    folder.mkdir(parents=True, exist_ok=False)
    save(folder / "inputs.json", tasks)
    path = folder / "manifest.json"
    cmd = [str(base.PYTHON), "-B", str(Path(__file__)), str(folder)]
    info = dict(stage=stage, status="running", command=[sys.executable, *sys.argv], worker=cmd,
                start=start, started_utc=utc(start), deadline=deadline, calls_available=calls,
                seconds_available=seconds, plan=base.PLAN, result=base.RESULT, output=str(folder),
                git=git(ROOT, "rev-parse", "HEAD"), environment=base.ENV, cpu=cpu_model_name(),
                platform=platform.platform(), gpu="intentionally hidden", model=base.MODEL,
                weights=base.WEIGHTS, python=subprocess.check_output([str(base.PYTHON), "-V"], text=True).strip(),
                llama_cpp="0.3.16", chat="chatml", threads=base.THREADS, context=base.CONTEXT,
                decoding=base.DECODING, inputs_sha256=digest(folder / "inputs.json"))
    save(path, info)
    try:
        subprocess.run(cmd, env={**os.environ, **base.ENV}, timeout=deadline-time.time(), check=True)
        check(time.time() <= deadline, "Late completion")
        info["status"] = "complete"
    except BaseException as exc:
        info.update(status="partial", error=repr(exc))
        raise
    finally:
        end = time.time()
        log = folder / "attempts.log"
        info.update(elapsed_seconds=end-start, finished_utc=utc(end),
                    attempts=len(log.read_text().splitlines()) if log.exists() else 0,
                    files={p.name: digest(p) for p in (log, folder/"answers.jsonl", folder/"sizes.json")
                           if p.is_file()})
        save(path, info)


def verify(folder, stage, tasks):
    if stage != "open":
        rows = base.verify(folder, stage, tasks)
    else:
        info = read_json(folder / "manifest.json")
        check(info["stage"] == stage and info["status"] == "complete"
              and info["attempts"] == len(tasks)
              and info["start"] + info["elapsed_seconds"] <= info["deadline"] <= base.CUTOFF,
              "Invalid open run")
        check(info["environment"] == base.ENV and info["weights"] == base.WEIGHTS
              and info["decoding"] == base.DECODING and info["threads"] == base.THREADS
              and info["context"] == base.CONTEXT and info["llama_cpp"] == "0.3.16", "Runtime changed")
        check(digest(folder / "inputs.json") == info["inputs_sha256"]
              and read_json(folder / "inputs.json") == tasks, "Changed prompts")
        for name in ("sizes.json", "answers.jsonl", "attempts.log"):
            check(info["files"][name] == digest(folder / name), "Changed "+name)
        check((folder / "attempts.log").read_text().splitlines() == [t["id"] for t in tasks],
              "Changed call sequence")
        rows = read_jsonl(folder / "answers.jsonl")
        check(all(info["start"] <= row["finished"] <= info["deadline"] for row in rows),
              "Late response")
    sizes = read_json(folder / "sizes.json")
    for item, row in zip(tasks, rows, strict=True):
        selection(item, row)
        expected = sizes[item["id"]]["first"]
        check(row["chatml_sha256"] == expected["chatml_sha256"]
              and row["usage"]["prompt_tokens"] == expected["prompt_tokens"], "Different input")
    return rows


if __name__ == "__main__":
    worker(require_under_runs(Path(sys.argv[1]), "run"))
