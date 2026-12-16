"""Compare surveyed rankers on complete, source-pinned papers, without generating answers."""

import argparse
import asyncio
import importlib.metadata
from itertools import combinations, zip_longest
import math
import os
from pathlib import Path
import platform
import subprocess
import sys
import time

import claim_sources
from claim_pairs import ARCHIVE, CUTOFF, PLAN, RESULT
from collect_tool_outputs import HERE, ROOT, extract_git_paths, git, read_json, read_jsonl
from ra_chain import save, utc
import ra_source_use
import ra_sources
from ra_sources import PIN, check, normalize, pages
from run_model import cpu_model_name, digest, object_sha256, require_under_runs

REUSE = HERE.parent / "reuse"
EARLY = ROOT / "runs/aipostdoc_sequential_ra_chain_2026-12-16/inputs-02"
WORKERS = {"ra": ["ra"], "bank": ["sqlite", "guard", "tfidf", "bm25"],
           "qa": ["paperqa"], "dense": ["minilm"]}
METHODS = sum(WORKERS.values(), [])
ORDERS = ("forward", "reverse")


def inputs(source_dir):
    """Keep PDF offsets and reference anchors out of workers' query inputs."""
    papers, keys, native = {}, {}, {}
    claim_sources.verify(source_dir)
    for module, folder in ((ra_sources, EARLY), (ra_source_use, ARCHIVE), (claim_sources, source_dir)):
        manifest, sources, tasks = module.bank()[:3]
        records = ra_sources.checked_calls(folder, module.BANK, manifest, sources, tasks, review=True)
        answers = read_jsonl(module.BANK / "answer_key.jsonl")
        library = folder / "library"
        index = read_json(library / "local_research/indices/research_catalog.json")
        catalogs = {r["files"]["pdf"]: r for r in index["papers"]}
        for task, record, answer in zip(tasks, records, answers, strict=True):
            name, sid = task["id"], task["source_id"]
            if module is claim_sources and name.endswith("B"):
                continue
            if module is ra_source_use and name in ("PEARL01", "RANG02"):
                continue
            source = sources[sid]
            path = source["path"]
            if sid not in papers:
                entries = catalogs[path]["passages"]
                text = pages(library / path)
                for hit in entries:
                    loc = hit["locator"]
                    check(loc["path"] == path and hit["method"] == "pdftotext"
                          and 0 < loc["page"] <= len(text) and loc["page_offset"] >= 0
                          and hit["text"].strip()
                          and text[loc["page"]-1].startswith(hit["text"], loc["page_offset"]),
                          "Index offset mismatch in " + sid)
                papers[sid] = dict(entries=entries, queries={}, pdf=source["sha256"])
            paper = papers[sid]
            check(name not in keys and paper["pdf"] == source["sha256"], "Paper changed")
            check(paper["entries"] == catalogs[path]["passages"], "Different index for repeated paper")
            paper["queries"][name] = task["passage_query"]
            keys[name] = answer
            native[name] = []
            for hit in record["calls"][1]["result"]["passages"]:
                i, = [i for i, x in enumerate(paper["entries"], 1)
                      if x["locator"] == hit["locator"] and x["text"] == hit["text"]]
                native[name].append(i)
    check(len(papers) == 12 and len(keys) == 24 and sum(len(p["entries"]) for p in papers.values()) == 4358 and
          len({q for p in papers.values() for q in p["queries"].values()}) == 24,
          "Expected 24 different questions on 12 papers")
    return papers, keys, native


def first_two(ranking, texts):
    selected, seen = [], set()
    for i in ranking:
        check(type(i) is int and 1 <= i <= len(texts), "Invalid passage ID")
        if texts[i-1] not in seen:
            selected.append(i)
            seen.add(texts[i-1])
        if len(selected) == 2:
            break
    return selected


def interleave(a, b, texts):
    return first_two((i for pair in zip_longest(a, b) for i in pair if i is not None), texts)


def by_score(ids, texts, scores):
    check(len(scores) == len(ids) and all(math.isfinite(v) for v in scores), "Invalid score")
    ordered = sorted(range(len(ids)), key=lambda j: -scores[j])
    return first_two((ids[j] for j in ordered), texts)


def worker(mode, work, cache):
    """Use only the supplied questions and passage texts. IDs are one-based within paper."""
    from retrieval import dense_encoder, lexical, paperqa

    versions = {}
    if mode == "ra":
        sys.path.insert(0, str(work / "code/src"))
        from research_assistant.query.research_tasks import _passages
        versions["research_assistant"] = PIN
    elif mode == "bank":
        import compare
        compare.check_sources(only={"guard.py"})
        sys.path.insert(0, str(compare.CACHE))
        versions.update({n: importlib.metadata.version(n) for n in ("rank-bm25", "scikit-learn")})
        versions["guard_sha256"] = digest(compare.CACHE / "guard.py")
        versions["sqlite"] = compare.sqlite3.sqlite_version
    elif mode == "qa":
        versions["paper-qa"] = importlib.metadata.version("paper-qa")
    elif mode == "dense":
        import numpy as np
        encode = dense_encoder(cache, token_limit=512)
        versions.update({n: importlib.metadata.version(n) for n in ("onnxruntime", "tokenizers")})

    outputs = {method: {o: {} for o in ORDERS} for method in WORKERS[mode]}
    truncated = {}
    for sid, paper in read_json(work / "queries.json").items():
        texts, queries = paper["texts"], paper["queries"]
        if mode == "dense":
            vectors, cut = [], []
            lines = texts + list(queries.values())
            for start in range(0, len(lines), 16):
                values, flags = encode(lines[start:start+16])
                vectors.extend(values)
                cut.extend(flags)
            check(not any(cut[len(texts):]), "Truncated query")
            truncated[sid] = [i for i, flag in enumerate(cut, 1) if flag]
            scores = np.array(vectors[len(texts):]) @ np.array(vectors[:len(texts)]).T
        for order in ORDERS:
            ids = list(range(1, len(texts)+1))
            if order == "reverse":
                ids.reverse()
            ordered = [texts[i-1] for i in ids]
            for j, (name, query) in enumerate(queries.items()):
                ranks = {}
                if mode == "ra":
                    pool = [dict(index=i, text=texts[i-1], labels=[], kind="passage", method="pdftotext",
                                 section=None) for i in ids]
                    ranks["ra"] = [h["index"] for h in _passages(dict(passages=pool), query, 2)]
                if mode == "bank":
                    a = compare.sqlite_rank(query, ordered, limit=len(ids))
                    b = compare.guard_rank(query, ordered, distinct_text=True)
                    ranks["sqlite"] = first_two((ids[i-1] for i in a), texts)
                    ranks["guard"] = [ids[i-1] for i in b]
                    for method, values in lexical([query, *ordered]).items():
                        ranks[method] = by_score(ids, texts, values)
                if mode == "qa":
                    data = asyncio.run(paperqa([query, *ordered]))
                    ranks["paperqa"] = by_score(ids, texts, data["paperqa"])
                if mode == "dense":
                    ranks["minilm"] = by_score(ids, texts, [scores[j, i-1] for i in ids])
                for method, picks in ranks.items():
                    outputs[method][order][name] = picks
    save(work / (mode + ".json"), dict(ranks=outputs, versions=versions, python=sys.version,
                                        truncated=truncated, queries_sha256=digest(work / "queries.json")))


def anchor_sets(key, entries):
    quotes = [{normalize(q), normalize(key.get("checked_pdf_text", {}).get(str(i), q))}
              for i, q in enumerate(key["key_quotes"])]
    hits = {}
    for i, entry in enumerate(entries, 1):
        if entry["locator"]["page"] in key["source_pages"]:
            text = normalize(entry["text"])
            found = {k for k, words in enumerate(quotes) if any(w in text for w in words)}
            if found:
                hits[i] = found
    available = set().union(*hits.values())
    ceiling = max([0, *(len(h) for h in hits.values()),
                   *(len(hits[a] | hits[b]) for a, b in combinations(hits, 2)
                     if entries[a-1]["text"] != entries[b-1]["text"])])
    return hits, len(available), ceiling


def analyze(papers, keys, native, ranks):
    check(set(ranks) == set(METHODS), "Missing ranker")
    for orders in ranks.values():
        check(set(orders) == set(ORDERS) and all(q.keys() == keys.keys() for q in orders.values()),
              "Missing case or order")
    report = {}
    for sid, paper in papers.items():
        entries = paper["entries"]
        texts = [p["text"] for p in entries]
        for name in paper["queries"]:
            hits, available, ceiling = anchor_sets(keys[name], entries)
            record = dict(paper=sid, total=len(keys[name]["key_quotes"]), available=available,
                          ceiling=ceiling, anchors={str(i): sorted(v) for i, v in hits.items()})
            for order in ORDERS:
                results = {m: ranks[m][order][name] for m in METHODS}
                check(all(first_two(r, texts) == r for r in results.values()), "Repeated or extra hit")
                ra = results["ra"]
                if order == "forward":
                    check(native[name] and ra[:len(native[name])] == native[name],
                          "Native ranking drift " + name)
                for m in METHODS[1:]:
                    results["ra+" + m] = interleave(ra, results[m], texts)
                    results[m + "+ra"] = interleave(results[m], ra, texts)
                record[order] = {}
                for method, picks in results.items():
                    matches = sorted(set().union(*(hits.get(i, set()) for i in picks)))
                    check(len(matches) <= ceiling, "Exceeded literal ceiling")
                    record[order][method] = dict(picks=picks, matches=matches)
            report[name] = record
    return report


def query_inputs(papers):
    return {sid: dict(queries=paper["queries"], texts=[e["text"] for e in paper["entries"]])
            for sid, paper in papers.items()}


def scores(work, data):
    papers, keys, native = data
    check(read_json(work / "queries.json") == query_inputs(papers), "Changed queries or text")
    ranks = {}
    for mode, methods in WORKERS.items():
        data = read_json(work / (mode + ".json"))
        check(data["queries_sha256"] == digest(work / "queries.json")
              and set(data["ranks"]) == set(methods), "Worker input or method drift")
        ranks.update(data["ranks"])
    return analyze(papers, keys, native, ranks)


def verify(work):
    m = read_json(work / "manifest.json")
    check(m["status"] == "complete" and m["source_revision"] == PIN
          and m["start"] + m["elapsed_seconds"] <= m["deadline"] <= min(m["start"]+1800, CUTOFF)
          and m["environment"]["CUDA_VISIBLE_DEVICES"] == "-1", "Incomplete or late retrieval")
    for name in ("queries", *WORKERS, "scores"):
        check(m["files"][name] == digest(work / (name + ".json")), "Changed " + name)
    data = inputs(work.parent / "sources-01")
    check(object_sha256(data) == m["inputs_sha256"], "Changed evidence")
    report = scores(work, data)
    check(report == read_json(work / "scores.json"), "Changed scores")
    print("Literal count, available, attainable in two slots",
          [sum(r[k] for r in report.values()) for k in ("total", "available", "ceiling")])
    for method in next(iter(report.values()))["forward"]:
        print(method, *(dict(anchors=sum(len(r[o][method]["matches"]) for r in report.values()),
                              complete=sum(len(r[o][method]["matches"]) == r["total"]
                                           for r in report.values())) for o in ORDERS))
    return data, report


def run(work, cache, ra):
    from master import MODEL_ASSETS

    start = time.time()
    deadline = min(start+1800, CUTOFF)
    check(deadline > start, "Campaign closed")
    work.mkdir(parents=True, exist_ok=False)
    env = dict(CUDA_VISIBLE_DEVICES="-1", OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1",
               MKL_NUM_THREADS="1", TOKENIZERS_PARALLELISM="false", PYTHONDONTWRITEBYTECODE="1",
               AIPOSTDOC_REUSE_CACHE=str(cache / "pinned_bank"), TIKTOKEN_CACHE_DIR=str(cache / "cache/tiktoken"),
               HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1", LITELLM_LOCAL_MODEL_COST_MAP="True",
               HOME=str(work), OTEL_SDK_DISABLED="true")
    m = dict(status="running", command=[sys.executable, *sys.argv], git=git(ROOT, "rev-parse", "HEAD"),
             plan=PLAN, result=RESULT, environment=env, start=start, started_utc=utc(start), deadline=deadline,
             platform=platform.platform(), cpu=cpu_model_name(), gpu="intentionally hidden", seed=None,
             source_revision=PIN, output=str(work), steps=[], files={},
             scripts={str(p.relative_to(ROOT)): digest(p) for p in (
                 Path(__file__), REUSE / "compare.py", REUSE / "program/retrieval.py", HERE / "ra_sources.py")})
    path = work / "manifest.json"
    save(path, m)
    try:
        data = inputs(work.parent / "sources-01")
        save(work / "queries.json", query_inputs(data[0]))
        m["inputs_sha256"] = object_sha256(data)
        m["assets"] = {k: v for k, v in MODEL_ASSETS.items() if k.startswith("minilm_")}
        for asset in m["assets"].values():
            check(digest(cache / asset["path"]) == asset["sha256"], "MiniLM drift")
        extract_git_paths(ROOT.parent / "ResearchAssistant", PIN, ["src/research_assistant"], work / "code")
        for mode in WORKERS:
            exe = ra if mode == "ra" else cache / "envs" / mode / "bin/python"
            cmd = list(map(str, (exe, "-B", __file__, "_worker", work, "--cache", cache, "--mode", mode)))
            step = dict(command=cmd, mode=mode)
            m["steps"].append(step)
            save(path, m)
            tick = time.monotonic()
            try:
                subprocess.run(cmd, check=True, env={**os.environ, **env}, timeout=deadline-time.time(), cwd=ROOT)
            finally:
                step["seconds"] = time.monotonic()-tick
            print("Finished", mode, round(step["seconds"], 2), flush=True)
        save(work / "scores.json", scores(work, data))
        m["files"] = {n: digest(work / (n + ".json")) for n in ("queries", *WORKERS, "scores")}
        check(time.time() <= deadline, "Exceeded cutoff")
        m.update(status="complete")
    except BaseException as exc:
        m.update(status="partial", error=repr(exc))
        raise
    finally:
        end = time.time()
        m.update(elapsed_seconds=end-start, finished_utc=utc(end))
        save(path, m)


if __name__ == "__main__":
    sys.path[:0] = [str(REUSE), str(REUSE / "program")]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("run", "verify", "_worker"))
    parser.add_argument("work", type=Path)
    parser.add_argument("--cache", type=Path)
    parser.add_argument("--ra", type=Path)
    parser.add_argument("--mode", choices=WORKERS)
    args = parser.parse_args()
    work = require_under_runs(args.work, "work")
    if args.action == "verify":
        verify(work)
    elif args.action == "run":
        run(work, args.cache.resolve(), args.ra.absolute())
    else:
        check(os.environ.get("CUDA_VISIBLE_DEVICES") == "-1", "Hide GPU devices")
        worker(args.mode, work, args.cache)
