"""Replay two native ResearchAssistant reader settings. No model completions."""

import argparse
import asyncio
from contextlib import closing
import importlib.metadata
import json
import os
from pathlib import Path
import subprocess
import sys
import time

from collect_tool_outputs import ROOT, extract_git_paths, git, read_json, read_jsonl
from ra_chain import (CONTEXT, MARGIN, MODEL, MODEL_DIR, PLAN, RESULT, TOKENS, WEIGHTS,
                      inspect_run, measure, save, utc)
from ra_sources import (BANK, PIN, READ, bank, check, compact, normalize, passages, render,
                        validate_inputs, validate_result)
from run_model import cpu_model_name, digest, require_under_runs

OPTIONS = {"three": {"limit": 3}, "neighbors": {"context": True}}


def coverage(calls, key):
    """Count each reference phrase at most once, only in source text."""
    quotes = [normalize(key.get("checked_pdf_text", {}).get(str(i), q))
              for i, q in enumerate(key["key_quotes"])]
    first, seen, repeated = {}, set(), 0
    for call in calls:
        for passage in passages(call["result"]):
            loc = passage["locator"]
            identity = (loc["path"], loc["page"], loc["page_offset"], passage["text"])
            if identity in seen:
                repeated += 1
                continue
            seen.add(identity)
            text = normalize(passage["text"])
            for i, quote in enumerate(quotes):
                if quote in text:
                    first.setdefault(i, call["request"]["name"])
    return dict(first=first, unique=len(seen), repeats=repeated)


def compare_hit(before, after):
    check(after["query"] == before["query"] and after["passages"], "Missing reader hit")
    hit = dict(after["passages"][0])
    hit.pop("context", None)
    check(hit == before["passages"][0], "Changed first hit")


def tokenize():
    from llama_cpp import Llama

    name = MODEL + ".gguf"
    check(digest(MODEL_DIR / name) == WEIGHTS[name], "Wrong vocabulary source")
    with closing(Llama(model_path=str(MODEL_DIR / name), vocab_only=True, n_gpu_layers=0,
                       n_ctx=CONTEXT, n_threads=1, n_threads_batch=1, verbose=False)) as model:
        print(compact(dict(sizes=measure(model, json.load(sys.stdin)), model=WEIGHTS[name],
                           llama_cpp=importlib.metadata.version("llama-cpp-python"))))


async def replay(args, output, info):
    inputs = require_under_runs(args.inputs, "inputs")
    prompts = validate_inputs(inputs, review=True)
    baseline, _ = inspect_run(require_under_runs(args.preflight, "preflight"), inputs,
                              prompts, "preflight")
    info.update(inputs_sha256=digest(inputs / "inputs.json"), mcp=importlib.metadata.version("mcp"))
    manifest, sources, tasks = bank()
    library = output / "library"
    paths = ["src/research_assistant", *manifest["library_files"],
             *(s["path"] for s in sources.values())]
    extract_git_paths((ROOT / manifest["repository"]).resolve(), PIN, paths, library)
    for path in paths[1:]:
        check(digest(library / path) == digest(inputs / "library" / path), "Library drift")
    sys.path.insert(0, str(library / "src"))
    from research_assistant.adapters.mcp_server import build_server
    from research_assistant.query.research_catalog import load_catalog

    check(len(load_catalog(library, rebuild=True)["papers"]) == len(sources), "Wrong library")
    server = build_server(root=library, profile="research")
    records = read_jsonl(inputs / "calls.jsonl")
    keys = read_jsonl(BANK / "answer_key.jsonl")
    ids = list(prompts)
    review = {}
    with (output / "calls.jsonl").open("x") as out:
        for task, row, key in zip(tasks, records, keys, strict=True):
            name = task["id"]
            search, reader, claim = row["calls"]
            review[name] = {"search": coverage([search], key), "chain": coverage(row["calls"], key)}
            for option, changes in OPTIONS.items():
                arguments = {**reader["request"]["arguments"], **changes}
                start = time.monotonic()
                _, result = await server.call_tool(READ, arguments)
                call = dict(request=dict(name=READ, arguments=arguments), result=result,
                            seconds=time.monotonic() - start)
                out.write(compact(dict(id=name, option=option, **call)) + "\n")
                validate_result(result, sources[task["source_id"]], READ, library)
                compare_hit(reader["result"], result)
                calls = [search, call, claim]
                review[name][option] = coverage(calls, key)
                prompts[name][option] = render(task, calls, ids)["chain"]
    for name, module in list(sys.modules.items()):
        if name == "research_assistant" or name.startswith("research_assistant."):
            locations = [module.__file__] if module.__file__ else list(module.__path__)
            check(locations and all(Path(p).resolve().is_relative_to(library / "src")
                                    for p in locations), "Unpinned import " + name)
    command = [str(args.python), __file__, "_tokenize"]
    meta = json.loads(subprocess.check_output(command, input=compact(prompts), text=True))
    sizes = meta.pop("sizes")
    info.update(meta, tokenizer_command=command, calls_sha256=digest(output / "calls.jsonl"))
    for name, arms in review.items():
        for arm, diag in arms.items():
            size = sizes[name][arm]
            if arm in baseline[name]:
                check(size == baseline[name][arm], "Tokenizer drift")
            diag.update(size, fits=size["prompt_tokens"] < CONTEXT - TOKENS - MARGIN)
    save(output / "coverage.json", review)
    info["coverage_sha256"] = digest(output / "coverage.json")
    for arm in ("search", "chain", *OPTIONS):
        rows = [r[arm] for r in review.values()]
        print(arm, "quotes", sum(len(r["first"]) for r in rows),
              "fit", sum(r["fits"] for r in rows), "of", len(rows))


def main():
    check(os.getenv("CUDA_VISIBLE_DEVICES") == "-1", "Hide GPU devices")
    if sys.argv[1:] == ["_tokenize"]:
        return tokenize()
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("inputs", "preflight", "output"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--python", type=Path, required=True, help="Cached llama-cpp interpreter")
    args = parser.parse_args()
    output = require_under_runs(args.output, "output")
    output.mkdir(parents=True, exist_ok=False)
    start = time.time()
    info = dict(started_utc=utc(start), command=[sys.executable, *sys.argv], cwd=str(Path.cwd()),
                python=sys.version, cpu=cpu_model_name(), threads=1, gpu="intentionally hidden",
                seed="N/A, retrieval and tokenization only", plan=PLAN, result=RESULT,
                commit=git(ROOT, "rev-parse", "HEAD"), research_assistant=PIN, output=str(output),
                runner_sha256=digest(Path(__file__)), status="partial")
    try:
        asyncio.run(replay(args, output, info))
        info["status"] = "complete"
    except Exception as exc:
        info["error"] = repr(exc)
        raise
    finally:
        info.update(elapsed_seconds=time.time() - start, finished_utc=utc(time.time()))
        save(output / "manifest.json", info)


if __name__ == "__main__":
    main()
