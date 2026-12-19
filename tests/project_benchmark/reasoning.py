"""Run bounded reasoning contrasts or replay the saved first answers without inference."""

import argparse
from collections import Counter
from datetime import datetime
import json
import os
import subprocess
import sys

from collect_tool_outputs import HERE, ROOT, read_json
from ra_chain import save
from ra_sources import check
from reasoning_cases import BANK, initial, checked_cases, review
import reasoning_format
import reasoning_facts
from reasoning_synthesis import paper_reviews, report_cases, verify_papers
from reasoning_controls import coverage, restored, single_records, match_lengths
from review_exercises import failures
from run_model import digest
import transfer
import transfer_worker as worker

NAME = "aipostdoc_reasoning_2026-12-18"
HOME = ROOT / "runs" / NAME
PLAN = f"docs/plans/{NAME}.md"
RESULT = f"docs/AIpostdoc/results/{NAME}.md"
CUTOFF = datetime.fromisoformat("2026-12-19T07:23:35+08:00").timestamp()
CAP, LIMIT = 600, 36000
STAGES = ("pilot", "port", "extract", "single", "coverage", "restore",
          "papers", "papers-focused", "report", "observatory", "observatory-single",
          *reasoning_format.FORMATS, *reasoning_facts.STAGES)


def design(stage, prior=None, padding=None):
    if stage == "restore":
        check(prior and padding, "Restoration requires actual prior answers and neutral lengths")
        return restored(prior, padding)
    if stage in reasoning_facts.STAGES:
        return reasoning_facts.design(stage)
    if stage in reasoning_format.FORMATS:
        return list(reasoning_format.formats(stage, checked_cases(read_json(BANK / "port.json"))))
    if stage in ("papers", "papers-focused"):
        return paper_reviews(stage == "papers-focused")
    if stage == "report":
        return list(report_cases())
    if stage.startswith("observatory"):
        topic = read_json(BANK / "observatory.json")
        if stage == "observatory-single":
            return single_records(topic)
        return [(review(c, c["hint"] if arm == "B" else ""), c, arm)
                for i, c in enumerate(checked_cases(topic)) for arm in ("AB" if i % 2 == 0 else "BA")]
    if stage == "single":
        return single_records(read_json(BANK / "port.json"))
    if stage == "coverage":
        return coverage()
    return initial(stage)


def prior_answers():
    rows = []
    for name in ("pilot", "port"):
        folders = [p.parent for p in HOME.glob(name+"-*/manifest.json")
                   if read_json(p)["status"] == "complete" and read_json(p)["stage"] == name]
        check(len(folders) == 1, "Require one complete "+name+" stage")
        rows.extend(worker.verify(folders[0], name, [t for t, _, _ in initial(name)]))
    return rows


def grade(schedule, rows):
    details = []
    for (task, case, arm), row in zip(schedule, rows, strict=True):
        selection = (reasoning_format.selection(task, row) if "system" in task
                     else worker.validate_answer(row, task))
        if selection is None:
            errors = ["format", "decision"]
        elif arm in ("short", "short-system", "open", "propagation", "roles", "facts"):
            errors = [k for k in task["fields"] if selection[k] != case["expected"][k]]
        elif arm == "single":
            errors = [] if selection == case["expected"] else ["record"]
        elif arm == "E":
            answer = {int(k[1:]): v for k, v in selection.items()}
            errors = [f"r{i}" for i, v in case["labels"].items() if answer[i] != v]
        else:
            answer = transfer.decode(case["task"], selection)
            errors = failures(answer, case["expected"])
        details.append(dict(id=row["id"], arm=arm, case=case["task"]["id"],
                            topic=case["topic"], state=case["state"], errors=errors))
    return details


def configure():
    # The original worker files are pinned in the report study. Set this CLI
    # process's launch parameters only. Its subprocess reads the new manifest.
    worker.HOME, worker.PLAN, worker.RESULT = HOME, PLAN, RESULT
    worker.TIME_CAP, worker.CALL_CAP, worker.CUTOFF = LIMIT, CAP, CUTOFF


def provenance():
    files = [*HERE.glob("reasoning*.py"), *BANK.glob("*.*"), HERE / "transfer.py",
             HERE / "transfer_worker.py", HERE / "displayed_records.py",
             HERE / "review_exercises.py", HERE / "ra_chain.py", ROOT / PLAN]
    return {str(p.relative_to(ROOT)): digest(p) for p in files}


def run(stage, folder, generate):
    prior = padding = None
    if stage == "restore":
        prior = prior_answers()
        if generate:
            cmd = [str(worker.PYTHON), "-B", __file__, "_pad"]
            padding = json.loads(subprocess.check_output(cmd, env={**os.environ, **worker.ENV}))
        else:
            padding = read_json(folder / "padding.json")
    schedule = design(stage, prior, padding)
    tasks = [item[0] for item in schedule]
    path = folder / "manifest.json"
    engine = reasoning_format if stage in reasoning_format.FORMATS else worker
    if generate:
        check(not any(read_json(p)["stage"] == stage and read_json(p)["status"] == "complete"
                      for p in HOME.glob("*/manifest.json")), "Stage already complete")
        source = provenance()
        if stage in ("papers", "papers-focused", "papers-short", "paper-facts"):
            source["papers"] = verify_papers({
                "ar": ROOT / "runs/aipostdoc_sequential_ra_chain_2026-12-16/inputs-02/library",
                "state": ROOT / "runs/aipostdoc_source_use_2026-12-17/inputs-01/library"})
        try:
            engine.launch(folder, stage, tasks)
            if padding:
                save(folder / "padding.json", padding)
        finally:
            if path.is_file() and not read_json(path).get("sources"):
                save(path, dict(read_json(path), sources=source))
    rows = engine.verify(folder, stage, tasks)
    if stage == "restore":
        sizes = [r["usage"]["prompt_tokens"] for r in rows]
        check(sizes[::2] == sizes[1::2], "Unmatched restoration lengths")
    details = grade(schedule, rows)
    if generate:
        save(folder / "scores.json", details)
    check(read_json(folder / "scores.json") == details, "Changed scores")
    for arm in sorted(set(r["arm"] for r in details)):
        part = [r for r in details if r["arm"] == arm]
        print(stage, arm, "complete", sum(not r["errors"] for r in part), "/", len(part),
              dict(Counter(e for r in part for e in r["errors"])))
    if generate:
        print("Remaining model seconds and calls", worker.remaining())


def main():
    if sys.argv[1:] == ["_pad"]:
        configure()
        print(json.dumps(match_lengths(prior_answers())))
        return
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=STAGES)
    parser.add_argument("--attempt", type=int, default=1)
    parser.add_argument("--generate", action="store_true", help="Launch new CPU inference within this dated study")
    args = parser.parse_args()
    check(args.attempt >= 1, "Invalid attempt")
    configure()
    folder = HOME / f"{args.stage}-{args.attempt:02d}"
    check(not (args.generate and folder.exists()), "Existing directory")
    run(args.stage, folder, args.generate)


if __name__ == "__main__":
    main()
