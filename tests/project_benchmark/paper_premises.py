"""Reopen ResearchAssistant hits for a two-paper comparison. No inference or PDF export."""

import argparse
import os
from pathlib import Path
import subprocess
import sys
import time

from collect_tool_outputs import ROOT, git, read_json
from expand_pages import CODE, RANKER, expand, select
from ra_chain import save, utc
from ra_sources import PIN, check, normalize, pages
from reasoning import PLAN, RESULT
from reasoning_cases import BANK
from reasoning_synthesis import verify_papers
from run_model import cpu_model_name, digest, require_under_runs

LIBRARIES = dict(ar=ROOT / "runs/aipostdoc_sequential_ra_chain_2026-12-16/inputs-02/library",
                 state=ROOT / "runs/aipostdoc_source_use_2026-12-17/inputs-01/library")
QUERIES = {
    "broad": ["When a target is missing, what happens to the next recurrent input and the likelihood?"],
    "split": ["How does the recurrent network use previous observations as inputs?",
              "How are missing target values treated in the likelihood?"],
}
FOLLOW = {"fragment": "filtering algorithm", "heading": "Likelihood computation"}
# Keyed by paper as well as page. Technical interpretation still needs the rendered page.
SUPPORT = {
    "ar": {"update": (4, ["consumes the observation at the last time step"]),
           "gap": (10, ["from the conditional predictive distribution",
                        "excluding the likelihood term corresponding to the missing observation"]),
           "limit": (10, ["We omitted experimental results in this setting"])},
    "state": {"update": (4, ["mapping Ψ from covariates to state space model parameters"]),
              "gap": (6, ["target values are not used as inputs directly",
                           "dropping the corresponding likelihood terms"]),
              "filter": (12, ["of these filtered distributions are found using Kalman"])},
}
RANKER_HASH = "f0a1a34688a706ebcd98db71727365fbaed295d5f46f1cdf879627be3cf7d10b"


def covered(name, texts):
    """Require each phrase on the correct physical page. Never concatenate partial strings."""
    return [key for key, (page, phrases) in SUPPORT[name].items()
            if all(any(normalize(q) in normalize(text) for i, text in texts if i == page)
                   for q in phrases)]


def search(entries, queries, order, count, rank):
    # In the split case, a repeated first hit still uses both slots.
    picks = [i for query in queries for i in select(entries, query, order, count, rank)[0][:2//len(queries)]]
    check(len(picks) == 2, "Insufficient hits")
    return picks


def locations(lookup, name):
    meta = read_json(BANK / "papers.json")["sources"][name]
    manifest = read_json(BANK.parent / meta["bank"] / "source_manifest.json")
    source, = [s for s in manifest["sources"] if s["source_id"] == meta["id"]]
    paper = lookup["papers"][name]
    check(paper["source"] == name and paper["edition"]["source"] == source["source_id"]
          and paper["edition"]["edition"] == source["sha256"] and paper["edition"]["commit"] == PIN
          and paper["checked"] == list(SUPPORT[name]), "Source mismatch")
    return paper


def score(lookup):
    """Recompute visits and missing locations from the compact paper-specific hit records."""
    check(lookup["queries"] == QUERIES and set(lookup["papers"]) == set(SUPPORT), "Changed study")
    papers = {name: locations(lookup, name) for name in SUPPORT}
    result = {}
    for order in ("forward", "reverse"):
        for group in QUERIES:
            row = {}
            for name, keys in SUPPORT.items():
                paper = papers[name]
                hits = paper["hits"][order][group]
                count = paper["pages"]
                check(len(hits) == 2 and all(1 <= h["index"] <= paper["passages"] and
                      1 <= h["page"] <= count for h in hits), "Invalid hit")
                links = list(dict.fromkeys(h["page"] for h in hits))
                methods = expand(links, [], count)
                for mode in ("hits", "linked", "near1", "near2", "article"):
                    visited = list(range(1, count+1)) if mode == "article" else methods.get(mode, links)
                    matches = [k for k, (page, _) in keys.items() if page in visited]
                    if mode == "hits":
                        matches = paper["matches"][order][group]
                        check(set(matches) <= set(k for k, (p, _) in keys.items() if p in visited),
                              "Wrong paper or page")
                    item = row.setdefault(mode, dict(pages=0, missing=[], core_missing=[]))
                    item["pages"] += len(visited)
                    for key in keys:
                        if key not in matches:
                            label = name + "/" + key
                            item["missing"].append(label)
                            if key in ("update", "gap"):
                                item["core_missing"].append(label)
            result[order+"/"+group] = row
        if "follow" in lookup:
            check(lookup["follow"] == FOLLOW, "Changed follow-up")
            state = papers["state"]
            initial = {h["page"] for h in state["hits"][order]["split"]}
            baseline = result[order+"/split"]["linked"]
            for query in FOLLOW:
                hits = state["hits"][order][query]
                check(len(hits) == 2 and all(1 <= h["index"] <= state["passages"] for h in hits),
                      "Invalid follow-up")
                choices = expand(list(dict.fromkeys(h["page"] for h in hits)), [], state["pages"])
                row = {}
                for label in ("linked", "near1"):
                    visits = set(choices[label]) - initial
                    found = {"state/"+k for k, (p, _) in SUPPORT["state"].items() if p in visits}
                    row[label] = dict(pages=baseline["pages"]+len(visits),
                                      missing=[k for k in baseline["missing"] if k not in found])
                result[order+"/"+query] = row
    return result


def lookup(follow=False):
    check(digest(RANKER) == RANKER_HASH, "Different ranker")
    sys.path.insert(0, str(CODE))
    from research_assistant.query.research_tasks import _passages

    check(Path(_passages.__code__.co_filename).resolve() == RANKER.resolve(), "Unpinned ranker")
    sources = verify_papers(LIBRARIES)
    papers = {}
    for name, path in LIBRARIES.items():
        data = read_json(BANK / "papers.json")["sources"][name]
        manifest = read_json(BANK.parent / data["bank"] / "source_manifest.json")
        source, = [x for x in manifest["sources"] if x["source_id"] == data["id"]]
        pdf = path / source["path"]
        index = path / "local_research/indices/research_catalog.json"
        paper, = [x for x in read_json(index)["papers"] if x["files"]["pdf"] == source["path"]]
        entries = paper["passages"]
        plain, raw = pages(pdf), pages(pdf, raw=True)
        count = len(raw) - int(not raw[-1].strip())
        for entry in entries:
            loc = entry["locator"]
            check(entry["method"] == "pdftotext" and loc["path"] == source["path"]
                  and 1 <= loc["page"] <= count and loc["page_offset"] >= 0
                  and plain[loc["page"]-1].startswith(entry["text"], loc["page_offset"]),
                  "Changed source offset")
        hits, matches = {}, {}
        for order in ("forward", "reverse"):
            hits[order], matches[order] = {}, {}
            for group, queries in QUERIES.items():
                ids = search(entries, queries, order, count, _passages)
                hits[order][group] = [dict(index=i, page=entries[i-1]["locator"]["page"]) for i in ids]
                matches[order][group] = covered(name, [(h["page"], entries[h["index"]-1]["text"])
                                                       for h in hits[order][group]])
            if follow and name == "state":
                check("filtering algorithm" in raw[5].casefold(), "Changed visible fragment")
                for group, query in FOLLOW.items():
                    ids = search(entries, [query], order, count, _passages)
                    hits[order][group] = [dict(index=i, page=entries[i-1]["locator"]["page"]) for i in ids]
        checked = covered(name, list(enumerate(raw, 1)))
        check(checked == list(SUPPORT[name]), "Missing reference in full paper")
        papers[name] = dict(source=name, edition=sources[name], catalogue=digest(index),
                            passages=len(entries), pages=count, hits=hits, matches=matches, checked=checked)
    return dict(queries=QUERIES, papers=papers, **({"follow": FOLLOW} if follow else {}))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("--run", action="store_true")
    parser.add_argument("--follow", action="store_true")
    args = parser.parse_args()
    work = require_under_runs(args.work, "page lookup")
    path, output = work / "study.json", work / "lookup.json"
    check(os.environ.get("CUDA_VISIBLE_DEVICES") == "-1", "CPU only")
    start = time.time()
    if args.run:
        work.mkdir(exist_ok=False)
        m = dict(status="running", git=git(ROOT, "rev-parse", "HEAD"), command=[sys.executable, *sys.argv],
                 started_utc=utc(start), python=sys.version, cpu=cpu_model_name(), gpu="intentionally hidden",
                 seed=None, source=PIN, output=str(output), plan=PLAN, result=RESULT,
                 poppler=subprocess.check_output(["pdftotext", "-v"], stderr=subprocess.STDOUT,
                                                  text=True).splitlines()[0],
                 ranker=digest(RANKER), script=digest(Path(__file__)))
        save(path, m)
        try:
            data = lookup(args.follow)
            summary = score(data)
            check(time.time()-start <= 300, "Late lookup")
            save(output, dict(data, summary=summary))
            m.update(status="complete", sha256=digest(output))
        except BaseException as exc:
            m.update(status="failed", error=repr(exc))
            raise
        finally:
            m["elapsed_seconds"] = time.time()-start
            save(path, m)
    else:
        m = read_json(path)
        check(m["status"] == "complete" and digest(output) == m["sha256"], "Invalid run")
        data = lookup(args.follow)
        summary = score(data)
        check(read_json(output) == dict(data, summary=summary), "Changed results")
    for group, methods in summary.items():
        print(group, [(k, v["pages"], v["missing"]) for k, v in methods.items()])


if __name__ == "__main__":
    main()
