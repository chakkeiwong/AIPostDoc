"""Expand the original two ResearchAssistant hits without access to reference labels."""

import argparse
from contextlib import redirect_stdout
from io import StringIO
from itertools import chain, zip_longest
import json
import os
from pathlib import Path
import subprocess
import sys
import time

from collect_tool_outputs import ROOT, git, read_json
from page_context import ARCHIVE, EARLY, ORDERS, anchor_sets, verify_retrieval
from ra_chain import save, utc
from ra_sources import PIN, check, pages
from run_model import cpu_model_name, digest, require_under_runs
from transfer_worker import PLAN, RESULT

PARENT = ROOT / "runs/aipostdoc_reuse_closure_2026-12-17"
INPUTS = PARENT / "retrieval-01"
CODE = INPUTS / "code/src"
PREVIOUS = PARENT / "pages-01/scores.json"
RANKER = CODE / "research_assistant/query/research_tasks.py"


def expand(links, ranked, count):
    """Use the original hits, then compare additions at the same nominal page budget."""
    check(links and len(set(links)) == len(links)
          and all(1 <= p <= count for p in links + ranked), "Invalid page list")
    extra = list(dict.fromkeys(p for p in ranked if p not in links))
    choices = {"linked": links}
    neighbors = []
    for d in (1, 2):
        for p in links:
            for q in (p-d, p+d):
                if 1 <= q <= count and q not in links and q not in neighbors:
                    neighbors.append(q)
        n = len(neighbors)
        combined = list(dict.fromkeys(p for p in chain.from_iterable(zip_longest(neighbors, extra))
                                      if p is not None))
        choices[f"near{d}"] = links + neighbors
        choices[f"rank{d}"] = links + extra[:n]
        choices[f"mix{d}"] = links + combined[:n]
    choices["deep"] = links + extra[:8]
    return choices


def select(entries, query, order, count, rank):
    ids = list(range(1, len(entries)+1))
    if order == "reverse":
        ids.reverse()
    pool = [dict(index=i, text=entries[i-1]["text"], labels=[], kind="passage",
                 method="pdftotext", section=None) for i in ids]
    ranked = [h["index"] for h in rank(dict(passages=pool), query, len(pool))]
    page_ids = [entries[i-1]["locator"]["page"] for i in ranked]
    return ranked[:2], expand(list(dict.fromkeys(page_ids[:2])), page_ids, count)


def page_matches(key, entries, raw):
    """Keep the two text representations separate, including formula transcriptions."""
    whole = [dict(text=text, locator=dict(page=i)) for i, text in enumerate(raw, 1)]
    found = {p: set(h) for p, h in anchor_sets(key, whole)[0].items()}
    for i, matches in anchor_sets(key, entries)[0].items():
        found.setdefault(entries[i-1]["locator"]["page"], set()).update(matches)
    return found


def summarize(rows):
    result = {}
    for name in next(iter(rows.values()))["methods"]:
        trials = [row["methods"][name] for row in rows.values()]
        missing = sorted(k for k, row in rows.items() if len(row["methods"][name]["matches"]) != row["total"])
        result[name] = dict(pages=sum(len(t["pages"]) for t in trials),
                            chars=sum(t["chars"] for t in trials),
                            matched=sum(len(t["matches"]) for t in trials),
                            complete=len(rows)-len(missing), missing=missing)
    return result


def combine(trials):
    """Combine the two catalogues before scoring, paying for each physical page once."""
    forward, reverse = (trials[order] for order in ORDERS)
    check(forward.keys() == reverse.keys(), "Unmatched catalogue orders")
    combined = {}
    for question, (sid, left) in forward.items():
        other, right = reverse[question]
        check(other == sid, "Unmatched papers")
        combined[question] = (sid, {k: sorted(set(left[k]) | set(right[k]))
                                    for k in ("linked", "near1", "near2")})
    return combined


def analyze(both=False):
    check(digest(RANKER) == "f0a1a34688a706ebcd98db71727365fbaed295d5f46f1cdf879627be3cf7d10b",
          "Different ResearchAssistant ranker")
    sys.path.insert(0, str(CODE))
    from research_assistant.query.research_tasks import _passages
    with redirect_stdout(StringIO()):
        (papers, keys, _), scores = verify_retrieval(INPUTS)
    previous = read_json(PREVIOUS)
    check(digest(PREVIOUS) == read_json(PREVIOUS.parent / "manifest.json")["scores_sha256"],
          "Changed prior results")
    trials, texts = {o: {} for o in ORDERS}, {}
    for sid, paper in papers.items():
        entries = paper["entries"]
        name = entries[0]["locator"]["path"]
        pdf = next(p / "library" / name for p in (EARLY, ARCHIVE, PARENT / "sources-01")
                   if (p / "library" / name).exists())
        check(digest(pdf) == paper["pdf"], "Different PDF")
        raw = pages(pdf, raw=True)
        count = len(raw) - int(not raw[-1].strip())
        texts[sid] = raw[:count]
        for question, query in paper["queries"].items():
            for order in ORDERS:
                picks, choices = select(entries, query, order, count, _passages)
                check(picks == scores[question][order]["ra"]["picks"], "Original two hits changed")
                trials[order][question] = (sid, choices)
    if both:
        trials["both"] = combine(trials)
    output = {}
    for order, queries in trials.items():
        rows = {}
        for question, (sid, choices) in queries.items():
            raw, key = texts[sid], keys[question]
            anchors = page_matches(key, papers[sid]["entries"], raw)
            methods = {}
            for label, selected in choices.items():
                matched = set().union(*(anchors.get(i, set()) for i in selected))
                methods[label] = dict(pages=selected, matches=sorted(matched),
                                      chars=sum(len(raw[i-1]) for i in selected))
            if order in ORDERS:
                earlier = previous[order][question]
                check(methods["linked"] == dict(pages=earlier["pages"], matches=earlier["raw"]["cumulative"],
                                                 chars=earlier["raw"]["chars"]), "Baseline mismatch")
            rows[question] = dict(paper=sid, total=len(key["key_quotes"]), methods=methods,
                                  audit_only={str(p): sorted(h) for p, h in sorted(anchors.items())})
        summary = summarize(rows)
        check(len(rows) == 24 and sum(r["total"] for r in rows.values()) == 47
              and (order == "both" or summary["linked"]["complete"] == 18), "Wrong question set")
        output[order] = dict(rows=rows, summary=summary)
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--run", action="store_true")
    args = parser.parse_args()
    folder = require_under_runs(args.folder, "page expansion")
    path, scores = folder / "manifest.json", folder / "scores.json"
    check(os.environ.get("CUDA_VISIBLE_DEVICES") == "-1", "Hide GPU devices")
    start = time.time()
    if args.run:
        folder.mkdir(parents=True, exist_ok=False)
        m = dict(status="running", git=git(ROOT, "rev-parse", "HEAD"), command=[sys.executable, *sys.argv],
                 started_utc=utc(start), python=sys.version, cpu=cpu_model_name(), gpu="intentionally hidden",
                 poppler=subprocess.check_output(["pdftotext", "-v"], stderr=subprocess.STDOUT,
                                                  text=True).splitlines()[0],
                 source=PIN, seed=None, output=str(scores), plan=PLAN, result=RESULT,
                 script=digest(Path(__file__)), baseline=digest(PREVIOUS), ranker=digest(RANKER),
                 combine_orders=True)
        save(path, m)
        try:
            result = analyze(both=True)
            save(scores, result)
            m.update(status="complete", scores_sha256=digest(scores))
        except BaseException as exc:
            m.update(status="partial", error=repr(exc))
            raise
        finally:
            m["elapsed_seconds"] = time.time()-start
            save(path, m)
    else:
        m = read_json(path)
        check(m["status"] == "complete" and m["scores_sha256"] == digest(scores)
              and m["baseline"] == digest(PREVIOUS), "Wrong page archive")
        result = analyze(both=m.get("combine_orders", False))
        check(result == read_json(scores), "Page decisions differ")
    print(json.dumps({o: data["summary"] for o, data in result.items()}, indent=2))


if __name__ == "__main__":
    main()
