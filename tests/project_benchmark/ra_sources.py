"""Collect real FastMCP results from Git-pinned PDFs. No hosted calls."""

import asyncio
from collections import Counter
from functools import lru_cache
import importlib.metadata
import json
from pathlib import Path
import re
import subprocess
import sys
import time
import unicodedata

from collect_tool_outputs import (HERE, ROOT, extract_git_paths, git, git_tree_hash,
                                  read_json, read_jsonl)
from run_model import digest, object_sha256

BANK = HERE / "banks/ra_sequential_2026-12-16"
SEARCH, READ, CLAIM = "ra_search_papers", "ra_read_passages", "ra_check_claim"
STAGES = (SEARCH, READ, CLAIM)
PIN = "d9f53a12ee4394b629f64d9886789d97742cbb49"


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def compact(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def bank():
    manifest = read_json(BANK / "source_manifest.json")
    tasks = read_jsonl(BANK / "tasks.jsonl")
    sources = {s["source_id"]: s for s in manifest["sources"]}
    check(manifest["commit"] == PIN and len(sources) == len(manifest["sources"]) == 5,
          "Unexpected source snapshot")
    check(len({t["id"] for t in tasks}) == len(tasks) == 15 and
          Counter(t["source_id"] for t in tasks) == {s: 3 for s in sources},
          "Expected three unique tasks per paper")
    for task in tasks:
        check(task["claim"].casefold() in task["prompt"].casefold(), task["id"] + " claim drift")
    return manifest, sources, tasks


@lru_cache(maxsize=16)
def pages(pdf, raw=False):
    args = ["pdftotext", *(["-raw"] if raw else []), str(pdf), "-"]
    return subprocess.check_output(args, text=True).split("\f")


def normalize(value):
    text = re.sub(r"-\n(?=[a-z])", "", value)
    return "".join(unicodedata.normalize("NFKC", text).split()).casefold()


def citation(source):
    # Some arXiv records append a journal DOI. A DOI can itself contain ';'.
    identifier = source["citation_identifier"].casefold()
    if identifier.startswith("arxiv:"):
        identifier = identifier.partition("; doi:")[0]
    return identifier.removeprefix("doi:")


def check_keys(library, sources, tasks, directory=BANK):
    """Run only during collection or offline review. No evaluator text in prompts."""
    keys = read_jsonl(directory / "answer_key.jsonl")
    check([k["id"] for k in keys] == [t["id"] for t in tasks], "Key assignment")
    anchors = {}
    for task, key in zip(tasks, keys):
        source = sources[task["source_id"]]
        check(key["expected_source_id"] == task["source_id"] and
              key["citation_identifier"].removeprefix("doi:").casefold() == citation(source)
              and set(key["source_pages"]) <= set(source["answer_pages"]) and key["key_quotes"],
              f"Wrong edition or page set for {task['id']}")
        raw = pages(library / source["path"], True)
        found = []
        for i, quote in enumerate(key["key_quotes"]):
            # Only for glyphs verified visually on the original scan.
            reading = key.get("checked_pdf_text", {}).get(str(i), quote)
            page = next((p for p in key["source_pages"] if 0 < p <= len(raw)
                         and normalize(reading) in normalize(raw[p-1])), None)
            check(page, f"Unresolved quote {task['id']} {i}")
            found.append({"page": page, "visual_transcription": reading != quote})
        anchors[task["id"]] = found
    return anchors


def request(task, stage, paper=None):
    if stage == SEARCH:
        args = {"query": task["search_query"], "limit": 1}
    elif stage == READ:
        args = {"paper": paper, "query": task["passage_query"], "limit": task.get("passage_limit", 1)}
    else:
        args = {"paper": paper, "claim": task["claim"], "limit": 1}
    return {"name": stage, "arguments": args}


def passages(value):
    if isinstance(value, dict):
        if "locator" in value and "text" in value:
            yield value
        for v in value.values():
            yield from passages(v)
    elif isinstance(value, list):
        for v in value:
            yield from passages(v)


def validate_result(result, source, stage, library):
    if stage == SEARCH:
        check(result["status"] == "matches" and len(result["papers"]) == 1,
              "Expected exactly one paper from search")
        card = result["papers"][0]
    else:
        card = result["paper"]
    path = source["path"]
    expected = citation(source)
    check(card["files"]["pdf"] == path and card["paper_id"] == "file:" + path
          and card["title"] == source["title"] and not card["edition_conflict"]
          and card["citation"]["identifier"].casefold() == expected,
          f"Wrong paper or edition for {stage}: {card['title']} {card['citation']}")
    for p in passages(result):
        loc = p["locator"]
        check(loc["path"] == path and p["citation"]["identifier"].casefold() == expected
              and p["method"] in {"pdftotext", "pdftotext_raw"}, "Passage provenance")
        text = pages(library / path, p["method"] == "pdftotext_raw")
        page, start = loc["page"], loc["page_offset"]
        check(0 < page <= len(text) and start >= 0 and p["text"].strip()
              and text[page-1].startswith(p["text"], start),
              f"Passage offset mismatch in {stage} on page {page}")
    return card["paper_id"]


def render(task, calls, ids):
    prefix = task["prompt"] + "\n\nRetrieved research evidence"
    prompts = {}
    for stage, call in zip(STAGES, calls, strict=True):
        result = dict(call["result"])
        result.pop("library_root", None)
        prefix += "\n" + compact(result)
        if stage != READ:
            check(not any(i.casefold() in prefix.casefold() for i in ids)
                  and not any(x in prefix for x in ('/home/', '"library_root"', '"task_id"',
                      '"key_quotes"', '"must_include"', '"expected_source_id"', '"answer_key"')),
                  "Task label, root or evaluator field exposed")
            prompts["search" if stage == SEARCH else "chain"] = prefix
    return prompts


def validate_inputs(work, *, review=False):
    manifest, sources, tasks = bank()
    records = checked_calls(work, BANK, manifest, sources, tasks, review=review)
    ids = [t["id"] for t in tasks]
    return {t["id"]: render(t, r["calls"], ids) for t, r in zip(tasks, records, strict=True)}


def checked_calls(work, directory, manifest, sources, tasks, *, review=False):
    library = work / "library"
    pins = read_json(work / "inputs.json")
    files = {"source_manifest.json": digest(directory / "source_manifest.json"),
             "tasks.jsonl": digest(directory / "tasks.jsonl"), "calls.jsonl": digest(work / "calls.jsonl")}
    for name, actual in files.items():
        check(pins[name] == actual, "Changed " + name)
    check(pins["commit"] == PIN, "Wrong ResearchAssistant revision")
    for path, expected in manifest["library_files"].items():
        check(digest(library / path) == expected, "Changed library configuration")
    for source in sources.values():
        check(digest(library / source["path"]) == source["sha256"], "Changed PDF")
    if review:
        check(pins["answer_key.jsonl"] == digest(directory / "answer_key.jsonl")
              and pins["anchors"] == check_keys(library, sources, tasks, directory), "Changed key")
    records = read_jsonl(work / "calls.jsonl")
    for task, row in zip(tasks, records, strict=True):
        name = task["id"]
        check(row["id"] == name, "Missing, duplicate or reordered task")
        source = sources[task["source_id"]]
        paper = None
        for stage, call in zip(STAGES, row["calls"], strict=True):
            result = call["result"]
            req = request(task, stage, paper)
            check(req == call["request"] and object_sha256(req) == call["request_sha256"]
                  and object_sha256(result) == call["result_sha256"], f"Changed {stage} for {name}")
            key = "claim" if stage == CLAIM else "query"
            check(result[key] == req["arguments"][key], f"Wrong {stage} payload for {name}")
            paper = validate_result(result, source, stage, library)
    return records


async def collect(work):
    manifest, sources, tasks = bank()
    await collect_calls(work, BANK, manifest, sources, tasks)
    validate_inputs(work, review=True)


async def collect_calls(work, directory, manifest, sources, tasks):
    repo = (ROOT / manifest["repository"]).resolve()
    library = work / "library"
    paths = ["src/research_assistant", *manifest["library_files"],
             *(s["path"] for s in sources.values())]
    extract_git_paths(repo, PIN, paths, library)
    for path, expected in manifest["library_files"].items():
        check(digest(library / path) == expected, "Configuration mismatch " + path)
    for source in sources.values():
        check(digest(library / source["path"]) == source["sha256"], "Wrong PDF snapshot")
    anchors = check_keys(library, sources, tasks, directory)
    sys.path.insert(0, str(library / "src"))
    from research_assistant.adapters.mcp_server import build_server
    from research_assistant.query.research_catalog import load_catalog

    def verify_imports():
        for name, module in list(sys.modules.items()):
            if name == "research_assistant" or name.startswith("research_assistant."):
                filename = getattr(module, "__file__", None)
                locations = [filename] if filename else list(getattr(module, "__path__", []))
                check(locations and all(Path(p).resolve().is_relative_to(library / "src")
                                        for p in locations),
                      "Unpinned import " + name)

    verify_imports()
    catalog = load_catalog(library, rebuild=True)
    check(len(catalog["papers"]) == len(sources), "Unexpected library")
    server = build_server(root=library, profile="research")
    with (work / "calls.jsonl").open("x") as output:
        for task in tasks:
            paper = None
            calls = []
            for stage in STAGES:
                req = request(task, stage, paper)
                start = time.monotonic()
                _, result = await server.call_tool(stage, req["arguments"])
                calls.append(dict(request=req, request_sha256=object_sha256(req), result=result,
                                  result_sha256=object_sha256(result), seconds=time.monotonic()-start))
                try:
                    paper = validate_result(result, sources[task["source_id"]], stage, library)
                except Exception:
                    (work / "rejected.json").write_text(compact({"id": task["id"], "calls": calls}))
                    raise
            print(task["id"], [[p["locator"]["page"] for p in passages(c["result"])]
                               for c in calls], flush=True)
            output.write(compact({"id": task["id"], "calls": calls}) + "\n")
            output.flush()
    verify_imports()
    pins = {name: digest(directory / name) for name in ("tasks.jsonl", "source_manifest.json", "answer_key.jsonl")}
    pins.update({"commit": PIN, "tree_sha256": git_tree_hash(repo, PIN, paths[0]),
                 "repository": str(repo), "worktree_dirty": bool(git(repo, "status", "--porcelain")),
                 "catalog_version": catalog["version"], "calls.jsonl": digest(work / "calls.jsonl"),
                 "mcp": importlib.metadata.version("mcp"), "anchors": anchors,
                 "pdftotext": subprocess.run(["pdftotext", "-v"], capture_output=True,
                                            text=True, check=True).stderr.splitlines()[0]})
    (work / "inputs.json").write_text(json.dumps(pins, indent=2) + "\n")
