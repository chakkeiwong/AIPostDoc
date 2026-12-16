"""Build matched evidence conditions from the pinned ResearchAssistant library."""

import argparse
import asyncio
import os
from pathlib import Path
import platform
import sys
import time

from collect_tool_outputs import HERE, ROOT, git, read_json, read_jsonl
from ra_chain import save, utc
from ra_source_use import ENV, page_span
from ra_sources import PIN, check, checked_calls, collect_calls, normalize
from run_model import cpu_model_name, digest, require_under_runs

BANK = HERE / "banks/claim_pairs_2026-12-17"
CONTEXTS = ("first", "second", "withheld", "reader")


def bank():
    manifest = read_json(BANK / "source_manifest.json")
    tasks = read_jsonl(BANK / "tasks.jsonl")
    sources = {s["source_id"]: s for s in manifest["sources"]}
    controls = read_jsonl(BANK / "passage_controls.jsonl")
    check(manifest["commit"] == PIN and len(sources) == len(manifest["sources"]) == 7,
          "Expected seven distinct papers at the pinned revision")
    check([s["source_id"] for s in controls] == list(sources) and
          [t["source_id"] for t in tasks] == [s for s in sources for _ in range(2)]
          and len({t["id"] for t in tasks}) == 14, "Wrong claim or control assignment")
    for first, second in zip(tasks[::2], tasks[1::2]):
        check(first["claim"] != second["claim"] and first["passage_limit"] == 2
              and second == dict(first, id=first["id"] + "B", claim=second["claim"]),
              "Different evidence requested for paired claims")
    return manifest, sources, tasks, controls


def direct(library, source, span):
    sid = source["source_id"]
    # Visual checks against physical pp. 3 and 8. Poppler drops the difference
    # sign and maps theta to a control character. Never change native reader hits.
    mixed = sid == "mcfadden2000" and span["page"] == 8
    text = page_span(library / source["path"], span, raw=not mixed)
    if mixed:
        check(text.count("\x15N") == 1, "Check MSLE notation")
        text = text.replace("\x15N", "θ_N")
    if sid == "gutierrez2017causal" and span["page"] == 3:
        check(text.count("Wi = 1] E[Y") == 1, "Check Eq. (4)")
        text = text.replace("Wi = 1] E[Y", "Wi = 1] − E[Y")
    return {"text": text, "locator": {"page": span["page"]}}


def contexts(spans, hits):
    decisive, distractor, extra = spans
    reader = [dict(text=p["text"], locator=dict(page=p["locator"]["page"])) for p in hits]
    check(len(reader) == 2 and reader[0]["text"] != reader[1]["text"], "Need two reader hits")
    orders = ([decisive, distractor], [distractor, decisive], [extra, distractor], reader)
    return {name: {"passages": [dict(p, slot=str(i)) for i, p in enumerate(pair, 1)]}
            for name, pair in zip(CONTEXTS, orders, strict=True)}


def load(work, *, review):
    manifest, sources, tasks, controls = bank()
    records = checked_calls(work, BANK, manifest, sources, tasks, review=review)
    library = work / "library"
    if review:
        keys = read_jsonl(BANK / "answer_key.jsonl")
    result = {}
    for i, control in enumerate(controls):
        source = sources[control["source_id"]]
        entry, = [r for r in read_json(library / source["manifest_path"])
                  if r["citation_key"] == source["manifest_citation_key"]]
        identifier = "doi:" + entry["doi"] if entry["doi"] else entry["local_path"]
        check(entry["local_path"] == source["path"] and entry["title"] == source["title"]
              and identifier == source["citation_identifier"] and entry["sha256"] == source["sha256"],
              "Source metadata differs from pinned catalogue")
        spans = [direct(library, source, s) for s in control["spans"]]
        check(len({s["text"] for s in spans}) == 3 and
              spans[0]["locator"]["page"] in source["answer_pages"], "Control drift")
        j = 2*i
        first, second = records[j:j+2]
        for k in (0, 1):
            check(first["calls"][k]["result"] == second["calls"][k]["result"],
                  "Search or reader changed across a pair")
        hits = first["calls"][1]["result"]["passages"]
        pair = tasks[j:j+2]
        if review:
            answers = keys[j:j+2]
            check({a["disposition"] for a in answers} == {"supported", "contradicted"},
                  "Need opposite decisions")
            for answer in answers:
                for quote in answer["key_quotes"]:
                    check(normalize(quote) in normalize(spans[0]["text"]) and
                          all(normalize(quote) not in normalize(s["text"]) for s in spans[1:]),
                          "Wrong controlled passage for " + answer["id"])
        result[source["source_id"]] = (source, {t["id"]: t["claim"] for t in pair},
                                       contexts(spans, hits))
    return result


def verify(work, *, review=True):
    info = read_json(work / "manifest.json")
    check(info["status"] == "complete" and info["source_commit"] == PIN
          and info["controls_sha256"] == digest(BANK / "passage_controls.jsonl")
          and info["inputs_sha256"] == digest(work / "inputs.json"), "Changed source collection")
    return load(work, review=review)


def collect(work):
    from claim_pairs import CUTOFF, PLAN, RESULT

    start = time.time()
    check(start < CUTOFF and all(os.getenv(k) == v for k, v in ENV.items()), "Check time and CPU settings")
    manifest, sources, tasks, _ = bank()
    work.mkdir(parents=True, exist_ok=False)
    info = dict(status="running", source_commit=PIN, git=git(ROOT, "rev-parse", "HEAD"),
                command=[sys.executable, *sys.argv], started_utc=utc(start), plan=PLAN, result=RESULT,
                environment=ENV, platform=platform.platform(), python=sys.version, cpu=cpu_model_name(),
                gpu="intentionally hidden", seed=None, output=str(work),
                controls_sha256=digest(BANK / "passage_controls.jsonl"),
                runner_files={n: digest(HERE / n) for n in
                              ("claim_sources.py", "ra_source_use.py", "ra_sources.py", "collect_tool_outputs.py")})
    save(work / "manifest.json", info)
    try:
        asyncio.run(asyncio.wait_for(collect_calls(work, BANK, manifest, sources, tasks),
                                     timeout=min(300, CUTOFF - start)))
        load(work, review=True)
        info.update(status="complete", inputs_sha256=digest(work / "inputs.json"))
    except BaseException as exc:
        info.update(status="partial", error=repr(exc))
        raise
    finally:
        end = time.time()
        info.update(finished_utc=utc(end), elapsed_seconds=end-start)
        save(work / "manifest.json", info)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("collect", "verify"))
    parser.add_argument("work", type=Path)
    args = parser.parse_args()
    work = require_under_runs(args.work, "work")
    if args.action == "collect":
        collect(work)
    for key, (_, claims, data) in verify(work).items():
        print(key, list(claims), "reader pages", [p["locator"]["page"] for p in data["reader"]["passages"]])
