"""Check four paper claims with search, additional tool calls and direct PDF excerpts."""

import argparse
import asyncio
from collections import Counter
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
from ra_chain import (CONTEXT, DECODING, FIELDS, MARGIN, MODEL, MODEL_DIR, THREADS,
                      TOKENS, WEIGHTS, check_answer, measure, messages, save, text_hash, utc)
from ra_sources import (PIN, check, checked_calls, collect_calls, compact, normalize,
                        pages, render)
from run_model import cpu_model_name, digest, require_under_runs

BANK = HERE / "banks/ra_source_use_2026-12-16"
PLAN = "docs/plans/aipostdoc_source_use_2026-12-16.md"
RESULT = "docs/AIpostdoc/results/aipostdoc_source_use_2026-12-17_result.md"
ARMS = ("search", "chain", "supplied")
CAP = {"collect": 300, "preflight": 300, "pilot": 600, "full": 7200}
PRIOR = {"preflight": "collect", "pilot": "preflight", "full": "pilot"}
ENV = {"CUDA_VISIBLE_DEVICES": "-1", "OMP_NUM_THREADS": "6",
       "OPENBLAS_NUM_THREADS": "1", "PYTHONDONTWRITEBYTECODE": "1"}
KEYS = ("evidence_refs", "decision", "uncertainties", "next_check")
FORMAT = {"type": "json_object", "schema": {
    "type": "object", "properties": {k: FIELDS[k] for k in KEYS},
    "required": list(KEYS), "additionalProperties": False}}
INSTRUCTION = """Audit the claim using only the supplied source passages. Queries, the claim itself and tool judgments are not source evidence. Each locator.page is a 1-based physical PDF page.
Return one JSON object. In evidence_refs give the exact paper title and citation identifier (DOI or PDF path), then quote the decisive words or equation verbatim with the physical PDF page. In decision state supported, contradicted, conditional or unestablished and explain why, including the controlling condition or distinction. If the passages do not settle the claim, say unestablished and name the missing evidence in uncertainties. Give a specific next source check in next_check."""


def bank():
    manifest = read_json(BANK / "source_manifest.json")
    tasks = read_jsonl(BANK / "tasks.jsonl")
    sources = {s["source_id"]: s for s in manifest["sources"]}
    check(manifest["commit"] == PIN and len(sources) == len(manifest["sources"]) == 2,
          "Unexpected source library")
    check(len(set(t["id"] for t in tasks)) == len(tasks) == 4 and
          Counter(t["source_id"] for t in tasks) == {s: 2 for s in sources},
          "Expected two distinct claims per paper")
    return manifest, sources, tasks


def excerpt(library, source, span):
    """Take a single, uniquely delimited passage from the pinned physical page."""
    number = span["page"]
    check(number in source["answer_pages"], "Unexpected control page")
    passage = page_span(library / source["path"], span)
    # Poppler reports a capital X for the displayed sum on printed page 115.
    if source["source_id"] == "pearl2009" and number == 20:
        check(passage.count("= X s P (Y") == 1, "Recheck Pearl Eq. (25) transcription")
        passage = passage.replace("= X s P (Y", "= ∑_s P (Y")
    return dict(locator=dict(page=number, path=source["path"]), text=passage)


def page_span(pdf, span, raw=True):
    """Resolve unique boundaries on a single physical page with folded whitespace."""
    book = pages(pdf, raw)
    check(0 < span["page"] <= len(book), "Invalid physical page")
    page = " ".join(book[span["page"] - 1].split())
    start, end = span["start"], span["end"]
    check(start and end and page.count(start) == page.count(end) == 1,
          "Missing or ambiguous passage boundary")
    pos = page.index(start)
    return page[pos:page.index(end, pos) + len(end)]


def make_prompts(task, source, calls, controls, ids):
    identity = {k: source[k] for k in ("title", "version", "citation_identifier")}
    head = "Claim: " + task["claim"] + "\nPaper: " + compact(identity) + "\n" + INSTRUCTION
    prompts = render({"prompt": head}, calls, ids)
    prompts["supplied"] = head + "\n\nRetrieved research evidence\n" + compact(
        {"passages": controls})
    for prompt in prompts.values():
        check(not any(k.casefold() in prompt.casefold() for k in ids) and
              not any(k in prompt for k in ('"must_not_claim"', '"must_include"', '"key_quotes"',
                     '"answer_key"', '"expected_source_id"', '"source_pages"', '"task_id"',
                     '"library_root"', '"disposition"', '/home/', '<|im_start|>', '<|im_end|>')),
              "Task, evaluator field, local root or ChatML delimiter leaked")
    check(prompts["chain"].startswith(prompts["search"] + "\n"), "Different search result")
    return prompts


def build_inputs(work, *, review=False):
    manifest, sources, tasks = bank()
    records = checked_calls(work, BANK, manifest, sources, tasks, review=review)
    specs = read_jsonl(BANK / "passage_controls.jsonl")
    ids = [t["id"] for t in tasks]
    check([row["id"] for row in specs] == ids, "Control assignment changed")
    library = work / "library"
    for source in sources.values():
        catalog = read_json(library / source["manifest_path"])
        entry, = [v for v in catalog if v["citation_key"] == source["manifest_citation_key"]]
        doi = entry["doi"]
        check(source["citation_identifier"] == ("doi:" + doi if doi else entry["local_path"])
              and entry["title"] == source["title"] and entry["local_path"] == source["path"]
              and entry["sha256"] == source["sha256"], "Wrong catalog edition or citation")
    if review:
        keys = read_jsonl(BANK / "answer_key.jsonl")
    prompts = {}
    for i, (task, row, spec) in enumerate(zip(tasks, records, specs, strict=True)):
        source = sources[task["source_id"]]
        controls = [excerpt(library, source, s) for s in spec["spans"]]
        if review:
            for quote in keys[i]["key_quotes"]:
                check(any(normalize(quote) in normalize(c["text"]) for c in controls),
                      "Control missing evidence for " + task["id"])
        prompts[task["id"]] = make_prompts(task, source, row["calls"], controls, ids)
    return prompts


def order(sizes, phase):
    names = list(sizes)
    if phase == "pilot":
        names = [max(names, key=lambda k: sizes[k]["chain"]["prompt_tokens"])]
    for i, name in enumerate(names):
        j = i % len(ARMS)
        for arm in ARMS[j:] + ARMS[:j]:
            yield name, arm


def check_sizes(sizes, prompts):
    check(list(sizes) == list(prompts), "Changed task order")
    for name, group in prompts.items():
        check(set(group) == set(sizes[name]) == set(ARMS), "Missing condition")
        for arm, prompt in group.items():
            size = sizes[name][arm]
            # Exact single-user ChatML template from llama-cpp-python 0.3.16.
            chat = ("<|im_start|>system\n<|im_end|>\n<|im_start|>user\n" +
                    prompt + "<|im_end|>\n<|im_start|>assistant\n")
            check(size["prompt_sha256"] == text_hash(prompt) and
                  size["chatml_sha256"] == text_hash(chat), "Prompt or ChatML mismatch")
            check(0 < size["prompt_tokens"] < CONTEXT - TOKENS - MARGIN,
                  f"Context exceeded at {name}/{arm}")


def check_response(row):
    check_answer(row)
    usage = row["usage"]
    check(usage["total_tokens"] == usage["prompt_tokens"] + usage["completion_tokens"],
          "Invalid token total")
    check(tuple(json.loads(row["answer"])) == KEYS, "Unexpected answer field order")


def valid_rows(rows, sizes, info):
    assignments = list(order(sizes, info["phase"]))
    partial = info["status"] == "partial"
    check([(r["id"], r["condition"]) for r in rows] == assignments[:len(rows)]
          and (partial or len(rows) == len(assignments)), "Wrong assignment or missing answer")
    valid = []
    for i, row in enumerate(rows):
        size = sizes[row["id"]][row["condition"]]
        check(all(row[k] == v for k, v in size.items()), "Answer assigned to wrong prompt")
        try:
            check(info["start"] <= row["finished"] <= info["deadline"], "Late answer")
            check_response(row)
        except ValueError:
            if partial and i == len(rows) - 1:
                break
            raise
        valid.append(row)
    return valid


def inspect(work, inputs, prompts, phase, *, partial=False):
    """Verify the full prerequisite chain. Only the final stage may be partial."""
    info = read_json(work / "manifest.json")
    check(info["phase"] == phase and (info["status"] == "complete" or
          partial and info["status"] == "partial"), "Missing completed prerequisite")
    check(info["environment"] == ENV and info["inputs_sha256"] == digest(inputs / "inputs.json")
          and info["prompts_sha256"] == digest(inputs / "prompts.json"), "Input or CPU drift")
    check(info["deadline"] == min(info["until"], info["start"] + CAP[phase]) and
          info["start"] < info["deadline"] and
          (info["status"] == "partial" or info["start"] + info["elapsed_seconds"] <= info["deadline"]),
          "Deadline mismatch")
    if phase == "collect":
        check(work == inputs and info["controls_sha256"] == digest(BANK / "passage_controls.jsonl")
              and info["calls_sha256"] == digest(inputs / "calls.jsonl")
              and read_json(inputs / "prompts.json") == prompts, "Changed collection")
        return info, None, []
    prior = require_under_runs(Path(info["previous"]), "previous")
    old, prior_sizes, _ = inspect(prior, inputs, prompts, PRIOR[phase])
    check(info["until"] == old["until"] and info["runner_files"] == old["runner_files"]
          and info["previous_sha256"] == digest(prior / "manifest.json"), "Predecessor drift")
    check(info["weights"] == WEIGHTS and info["decoding"] == DECODING and
          info["threads"] == THREADS and info["context"] == CONTEXT and
          info["reserve"] == MARGIN and info["llama_cpp"] == "0.3.16"
          and info["chat_format"] == "chatml" and info["format"] == FORMAT, "Runtime drift")
    check(info["sizes_sha256"] == digest(work / "sizes.json"), "Changed measurements")
    sizes = read_json(work / "sizes.json")
    check_sizes(sizes, prompts)
    check(prior_sizes is None or sizes == prior_sizes, "Tokenization changed")
    if phase == "preflight":
        return info, sizes, []
    answers = work / "answers.jsonl"
    check(info["answers_sha256"] == digest(answers), "Changed answers")
    return info, sizes, valid_rows(read_jsonl(answers), sizes, info)


def worker(inputs, work):
    info = read_json(work / "manifest.json")
    phase = info["phase"]
    check(info["status"] == "running" and info["inputs"] == str(inputs) and
          info["output"] == str(work) and time.time() < info["deadline"], "Inactive run")
    if phase == "collect":
        asyncio.run(collect_calls(inputs, BANK, *bank()))
        save(inputs / "prompts.json", build_inputs(inputs, review=True))
        return
    prompts = build_inputs(inputs)
    prior = Path(info["previous"])
    old, prior_sizes, rows = inspect(prior, inputs, prompts, PRIOR[phase])
    check(info["runner_files"] == old["runner_files"] and info["llama_cpp"] == "0.3.16",
          "Recheck changed code or environment")
    if phase == "full":
        setup = old["elapsed_seconds"] - sum(row["seconds"] for row in rows)
        projection = setup + len(list(order(prompts, phase))) * max(r["seconds"] for r in rows)
        print("Projected full seconds", round(projection, 1), flush=True)
        check(projection <= info["deadline"] - info["start"], "Insufficient time for full run")
    for name, expected in WEIGHTS.items():
        check(digest(MODEL_DIR / name) == expected, "Weight mismatch " + name)
    from llama_cpp import Llama
    with closing(Llama(model_path=str(MODEL_DIR / (MODEL + ".gguf")), chat_format="chatml",
                       n_ctx=CONTEXT, n_gpu_layers=0, n_threads=THREADS,
                       n_threads_batch=THREADS, seed=0, verbose=False)) as model:
        sizes = measure(model, prompts)
        save(work / "sizes.json", sizes)
        check_sizes(sizes, prompts)
        check(prior_sizes is None or sizes == prior_sizes, "Preflight drift")
        print({k: [s[a]["prompt_tokens"] for a in ARMS] for k, s in sizes.items()}, flush=True)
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
                print(name, arm, row["finish_reason"], round(row["seconds"], 1), flush=True)
                check_response(row)


def launch(phase, inputs, work, previous, until):
    start = time.time()
    if phase == "collect":
        finish = datetime.fromisoformat(until)
        check(finish.tzinfo is not None and 0 < finish.timestamp()-start <= CAP["full"],
              "Set a future, timezone-aware deadline within two hours")
        cutoff = finish.timestamp()
    else:
        cutoff = read_json(inputs / "manifest.json")["until"]
    deadline = min(cutoff, start + CAP[phase])
    check(start < deadline, "Campaign closed")
    work.mkdir(parents=True, exist_ok=False)
    info = dict(phase=phase, status="running", start=start, started_utc=utc(start),
                deadline=deadline, deadline_utc=utc(deadline), until=cutoff,
                command=[sys.executable, *sys.argv], cwd=str(Path.cwd()), python=sys.version,
                platform=platform.platform(), cpu=cpu_model_name(), gpu="intentionally hidden",
                environment={k: os.getenv(k) for k in ENV}, commit=git(ROOT, "rev-parse", "HEAD"),
                plan=PLAN, result=RESULT, inputs=str(inputs), output=str(work),
                runner_files={k: digest(HERE / k) for k in ("ra_source_use.py", "ra_chain.py",
                              "ra_sources.py", "collect_tool_outputs.py", "run_model.py")},
                worker=[sys.executable, __file__, "_worker", str(inputs), str(work)])
    path = work / "manifest.json"
    save(path, info)
    try:
        if phase == "collect":
            info.update(controls_sha256=digest(BANK / "passage_controls.jsonl"), source_commit=PIN)
        else:
            info.update(inputs_sha256=digest(inputs / "inputs.json"),
                        prompts_sha256=digest(inputs / "prompts.json"), previous=str(previous),
                        previous_sha256=digest(previous / "manifest.json"),
                        model_dir=str(MODEL_DIR), weights=WEIGHTS, chat_format="chatml",
                        llama_cpp=importlib.metadata.version("llama-cpp-python"), format=FORMAT,
                        context=CONTEXT, threads=THREADS, reserve=MARGIN, decoding=DECODING)
        save(path, info)
        remaining = deadline - time.time()
        check(remaining > 0, "Stage timed out")
        subprocess.run(info["worker"], check=True, timeout=remaining)
        check(time.time() <= deadline, "Late completion")
        if phase == "collect":
            info.update(inputs_sha256=digest(inputs / "inputs.json"),
                        prompts_sha256=digest(inputs / "prompts.json"))
        info["status"] = "complete"
    except BaseException as exc:
        info.update(status="partial", error=repr(exc))
        raise
    finally:
        end = time.time()
        info.update(finished_utc=utc(end), elapsed_seconds=end-start)
        for name in ("sizes.json", "answers.jsonl", "calls.jsonl"):
            if (work / name).exists():
                info[Path(name).stem+"_sha256"] = digest(work / name)
        save(path, info)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=[*CAP, "verify", "_worker"])
    parser.add_argument("inputs", type=Path)
    parser.add_argument("output", type=Path, nargs="?")
    parser.add_argument("--previous", type=Path)
    parser.add_argument("--until", help="Collection only, absolute ISO deadline with timezone")
    args = parser.parse_args()
    inputs = require_under_runs(args.inputs, "inputs")
    if args.phase == "collect":
        if args.output or args.previous or not args.until:
            parser.error("Use collect INPUTS --until DEADLINE")
        work = inputs
    else:
        if not args.output or args.until:
            parser.error("Specify INPUTS and OUTPUT, using the original collection deadline")
        work = require_under_runs(args.output, "output")
    if args.phase == "verify":
        prompts = build_inputs(inputs, review=True)
        phase = read_json(work / "manifest.json")["phase"]
        _, _, rows = inspect(work, inputs, prompts, phase, partial=True)
        counts = Counter(r["id"] for r in rows)
        print("Verified", len(rows), "answers and", sum(n == len(ARMS) for n in counts.values()),
              "intact triples in", phase)
        return
    check(all(os.getenv(k) == v for k, v in ENV.items()), f"Expected CPU runtime {ENV}")
    if args.phase == "_worker":
        return worker(inputs, work)
    if args.phase == "preflight" and args.previous:
        parser.error("Preflight follows the collection directory directly")
    if args.phase in ("pilot", "full") and not args.previous:
        parser.error("Specify the previous stage with --previous")
    previous = require_under_runs(args.previous, "previous") if args.previous else inputs
    launch(args.phase, inputs, work, previous, args.until)


if __name__ == "__main__":
    main()
