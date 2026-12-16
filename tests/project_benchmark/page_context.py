"""Check how much reference text is on pages linked by a verified two-hit search."""

import argparse
from contextlib import redirect_stdout
from io import StringIO
import os
from pathlib import Path
import subprocess
import sys
import time

from claim_pairs import ARCHIVE, CUTOFF, PLAN, RESULT
from collect_tool_outputs import ROOT, git, read_json
from paper_retrieval import EARLY, ORDERS, anchor_sets, verify as verify_retrieval
from ra_chain import save, utc
from ra_sources import PIN, check, pages
from run_model import cpu_model_name, digest, require_under_runs


def follow(key, entries, picks, raw):
    """Choose pages before matching. Do not join adjacent pages or patch glyphs."""
    check(len(picks) == 2 and len(set(picks)) == 2 and all(
        type(i) is int and 1 <= i <= len(entries) for i in picks), "Bad two-hit assignment")
    hits = [entries[i-1] for i in picks]
    links = list(dict.fromkeys(hit["locator"]["page"] for hit in hits))
    check(all(1 <= p <= len(raw) and raw[p-1].strip() for p in links), "Bad physical page")
    indexed = [e for e in entries if e["locator"]["page"] in links]
    opened = [dict(text=raw[p-1], locator=dict(page=p)) for p in links]
    result = dict(pages=links, total=len(key["key_quotes"]))
    cumulative = set()
    for name, texts in (("hits", hits), ("index", indexed), ("raw", opened)):
        matches = set().union(*anchor_sets(key, texts)[0].values())
        cumulative.update(matches)
        result[name] = dict(chars=sum(len(e["text"]) for e in texts),
                            matches=sorted(matches), cumulative=sorted(cumulative))
    return result


def analyze(parent):
    with redirect_stdout(StringIO()):
        (papers, keys, _), scores = verify_retrieval(parent / "retrieval-01")
    roots = [p / "library" for p in (EARLY, ARCHIVE, parent / "sources-01")]
    result = {o: {} for o in ORDERS}
    for paper in papers.values():
        entries = paper["entries"]
        path = entries[0]["locator"]["path"]
        pdf = next(root / path for root in roots if (root / path).is_file())
        check(digest(pdf) == paper["pdf"], "Page source changed")
        raw = pages(pdf, raw=True)
        for name in paper["queries"]:
            for order in ORDERS:
                original = scores[name][order]["ra"]
                row = follow(keys[name], entries, original["picks"], raw)
                check(row["hits"]["matches"] == original["matches"], "Changed baseline")
                result[order][name] = row
    return result


def summarize(scores):
    for order, cases in scores.items():
        print(order, sum(len(c["pages"]) for c in cases.values()), "pages across", len(cases), "questions")
        for name in ("hits", "index", "raw"):
            complete = [k for k, c in cases.items() if len(c[name]["cumulative"]) == c["total"]]
            print(name, sum(len(c[name]["cumulative"]) for c in cases.values()), "cumulative anchors,",
                  sum(c[name]["chars"] for c in cases.values()), "characters in this view,",
                  len(complete), "complete sets.", "Still missing", sorted(set(cases) - set(complete)))


def run(work):
    start = time.time()
    limit = min(start+300, CUTOFF)
    check(start < limit and os.environ.get("CUDA_VISIBLE_DEVICES") == "-1", "Check clock and CPU settings")
    work.mkdir(parents=True, exist_ok=False)
    info = dict(status="running", start=start, started_utc=utc(start), deadline=limit,
                git=git(ROOT, "rev-parse", "HEAD"), plan=PLAN, result=RESULT,
                command=[sys.executable, *sys.argv], python=sys.version, cpu=cpu_model_name(),
                gpu="intentionally hidden", seed=None, source_revision=PIN,
                poppler=subprocess.check_output(["pdftotext", "-v"], stderr=subprocess.STDOUT,
                                                 text=True).splitlines()[0],
                script_sha256=digest(Path(__file__)), output=str(work),
                rankings_sha256=digest(work.parent / "retrieval-01/scores.json"))
    save(work / "manifest.json", info)
    try:
        scores = analyze(work.parent)
        save(work / "scores.json", scores)
        check(time.time() <= limit, "Page check ran late")
        info.update(status="complete", scores_sha256=digest(work / "scores.json"))
        summarize(scores)
    except BaseException as error:
        info.update(status="partial", error=repr(error))
        raise
    finally:
        end = time.time()
        info.update(finished_utc=utc(end), elapsed_seconds=end-start)
        save(work / "manifest.json", info)


def verify(work):
    m = read_json(work / "manifest.json")
    check(m["status"] == "complete" and m["source_revision"] == PIN
          and m["start"] + m["elapsed_seconds"] <= m["deadline"] <= min(m["start"]+300, CUTOFF)
          and m["rankings_sha256"] == digest(work.parent / "retrieval-01/scores.json")
          and m["scores_sha256"] == digest(work / "scores.json"), "Incomplete or changed page check")
    scores = analyze(work.parent)
    check(scores == read_json(work / "scores.json"), "Page check failed replay")
    summarize(scores)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("run", "verify"))
    parser.add_argument("work", type=Path)
    args = parser.parse_args()
    work = require_under_runs(args.work, "work")
    (run if args.action == "run" else verify)(work)
