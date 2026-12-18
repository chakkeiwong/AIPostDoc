"""Run cross-topic controls, score structured answers or replay frozen paper responses."""

import argparse
from collections import Counter
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import platform
import re
import sys
import time

import claim_pairs
from claim_sources import BANK, CONTEXTS
from collect_tool_outputs import HERE, ROOT, git, read_json, read_jsonl
from consistency_audit import binary_conflict, save_result
from ra_sources import check
import review_claim_pairs as papers
import review_exercises as exercises
from run_model import cpu_model_name, digest, require_under_runs

CHALLENGES = HERE / "banks/definition_challenges.json"
GRADES = papers.RESULTS / "pairs.tsv"
GRADES_HASH = "9d2ff65bd8b09df6d3bfd86f7d19d3523d96fd2400d55c31ec2252f0e71429c7"
KEY_HASH = "dd69837c31d5cffaba6b52a5c635f91af06fbf743ea16dbdfbd64bb13121ac1a"
STAGES = ("diagnostic-01", "transfer-01")
UNASSESSED = ["entailment of quoted words", "reasoning", "qualifications", "next action"]


def definition_witness(challenge, passages):
    """Rebut an explicit claim of absence only with the full defining clause."""
    quote = papers.canonical(challenge["quote"])
    check(quote, "Empty counterexample")
    for p in passages:
        if p["locator"]["page"] == challenge["page"] and quote in papers.canonical(p["text"]):
            return dict(term=challenge["term"], slot=p["slot"], page=challenge["page"],
                        quote=challenge["quote"])
    return None


def challenge_absence(answer, challenge, passages):
    """Post hoc triage only. The text pattern nominates a challenge and cannot settle its meaning."""
    for line in answer["uncertainties"]:
        words = " ".join(re.findall(r"[\w-]+", line.casefold()))
        term = challenge["term"].casefold()
        if (re.search(r"\b" + re.escape(term) + r"\b", words) and
                re.search(r"\bdoes not (?:explicitly define|provide an explicit definition)\b", words)):
            return definition_witness(challenge, passages)
    return None


def screen(row, prompt, key):
    """The old bank supplies passage sufficiency. Never use a grade to infer it."""
    observed, _ = papers.measure(row, prompt)
    task, context = row["id"].split("/")
    check(task == key["id"], "Wrong claim key")
    slot, verdict = papers.expected(key, context)
    issues = []
    if observed["decision"] != verdict:
        issues.append("decision")
    if observed["slot"] != slot:
        issues.append("citation")
    return dict(**observed, expected_slot=slot, expected_decision=verdict, flags=issues)


def score_archive(work, keys):
    measured = {}
    tasks = exercises.index(keys)
    challenges = read_json(CHALLENGES)
    for stage in STAGES:
        folder = work / stage
        rows = claim_pairs.verify(folder)
        prompts = read_json(folder / "prompts.json")
        for row in rows:
            name, arm = row["id"], row["arm"]
            check((name, arm) not in measured, "Repeated completion")
            key = tasks[name.split("/")[0]]
            prompt = prompts[name][arm]
            item = screen(row, prompt, key)
            challenge = challenges.get(key["expected_source_id"])
            if challenge:
                passages = json.loads(prompt.split("Retrieved research evidence\n", 1)[1])["passages"]
                item["definition_witness"] = challenge_absence(json.loads(row["answer"]), challenge, passages)
            measured[name, arm] = item
    required = {(task + "/" + ctx, arm) for task in tasks
                for ctx in CONTEXTS for arm in ("select", "separate")}
    check(measured.keys() == required, "Incomplete archive")
    return measured


def compare(measured, reviews):
    """Only now join the retrospective grades. A clean screen is always unresolved."""
    labels = {(r["id"], r["arm"]): r for r in reviews}
    check(len(labels) == len(reviews) and labels.keys() == measured.keys(), "Review roster changed")
    singles, paired, baseline = Counter(), Counter(), Counter()
    misses = []
    for ident, row in measured.items():
        label = labels[ident]
        check(all(row[k] == label[k] for k in ("answer_sha256", "decision", "slot", "seconds")),
              "Review describes a different answer")
        singles[label["grade"], bool(row["flags"])] += 1
        if label["grade"] == "fail" and not row["flags"]:
            misses.append(list(ident))
        name, arm = ident
        task, context = name.split("/")
        if task.endswith("B"):
            continue
        other = (task + "B/" + context, arm)
        flags = row["flags"] or measured[other]["flags"]
        conflict = binary_conflict(row["decision"], measured[other]["decision"])
        grades = (label["grade"], labels[other]["grade"])
        group = "fail" if "fail" in grades else "partial" if "partial" in grades else "complete"
        paired[group, bool(flags)] += 1
        baseline[group, conflict] += 1
    check(sum(paired.values()) * 2 == len(measured), "Incomplete pairs")

    def totals(counts, groups):
        return {g: dict(flagged=counts[g, True], unflagged=counts[g, False]) for g in groups}

    groups = ("fail", "partial", "complete")
    return dict(replies=totals(singles, papers.GRADES), pairs=totals(paired, groups),
                consistency_pairs=totals(baseline, groups), missed_failures=sorted(misses))


def replay(work):
    path = BANK / "answer_key.jsonl"
    check(digest(path) == KEY_HASH, "Changed paper key")
    rows = score_archive(work, read_jsonl(path))
    check(digest(GRADES) == GRADES_HASH, "Changed retrospective comparator")
    comparison = compare(rows, papers.read_reviews(GRADES))
    flags = Counter(flag for row in rows.values() for flag in row["flags"])
    witnesses = [[r["id"], r["arm"]] for r in rows.values() if r.get("definition_witness")]
    return dict(comparison=comparison, flags=dict(flags), unassessed_per_reply=UNASSESSED,
                exploratory_definition_challenges=witnesses,
                replies=list(rows.values()))


def manifest(work, output, started):
    files = [Path(__file__), HERE / "review_exercises.py", HERE / "review_claim_pairs.py",
             HERE / "consistency_audit.py", HERE / "claim_pairs.py", HERE / "claim_sources.py",
             CHALLENGES, exercises.RULES, exercises.INPUTS / "questions.json", exercises.INPUTS / "key.json",
             exercises.INPUTS / "program/campaign.py", BANK / "answer_key.jsonl", GRADES]
    files.extend(work / stage / name for stage in STAGES
                 for name in ("answers.jsonl", "prompts.json", "manifest.json"))
    return dict(command=[sys.executable, *sys.argv], git=git(ROOT, "rev-parse", "HEAD"),
                sha256={str(p.relative_to(ROOT)): digest(p) for p in files},
                python=sys.version, platform=platform.platform(), cpu=cpu_model_name(),
                gpu="intentionally hidden" if os.getenv("CUDA_VISIBLE_DEVICES") == "-1" else "undeclared",
                seed="N/A, deterministic checks of saved answers", output=str(output),
                plan="docs/plans/aipostdoc_review_protocols_2026-12-17.md",
                result="docs/AIpostdoc/results/aipostdoc_review_protocols_2026-12-17.md",
                started_utc=datetime.fromtimestamp(started, timezone.utc).isoformat(),
                elapsed_seconds=round(time.time() - started, 3))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path, nargs="?", help="Previously completed claim-pairs archive")
    parser.add_argument("--bank", type=Path, help="Folder with rules.json, questions.json and key.json")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--export", action="store_true", help="Print exercises without keys as JSON")
    group.add_argument("--reports", action="store_true", help="Run the checked rendered-report bank")
    group.add_argument("--report-bank", type=Path, help="Custom JSON file with report paths and ordered anchors")
    group.add_argument("--calculate", type=Path,
                       help="Compute only verdict and citations from exported tasks and rules.json")
    group.add_argument("--answers", type=Path, help="Score a complete JSON array of structured replies")
    parser.add_argument("--save", action="store_true", help="Save a fresh local archive comparison")
    args = parser.parse_args()
    if args.reports or args.report_bank:
        if args.work or args.bank or args.save:
            parser.error("Run report checks separately")
        import report_review

        print(json.dumps(report_review.run(args.report_bank or report_review.SPEC), indent=2))
        return 0
    if (args.work and (args.bank or args.export or args.answers or args.calculate)) or (args.save and not args.work):
        parser.error("Use the archive independently of exercises. --save requires the archive.")
    if args.calculate:
        from displayed_records import solve

        rules = read_json(args.bank / "rules.json" if args.bank else exercises.RULES)
        print(json.dumps(solve(read_json(args.calculate), rules), ensure_ascii=False, indent=2))
        return 0
    started = time.time()
    tasks, answers = exercises.load_cases(args.bank)
    if args.export:
        print(json.dumps(sorted(tasks.values(), key=lambda t: t["id"]), ensure_ascii=False, indent=2))
        return 0
    report = dict(controls=exercises.controls(tasks, answers))
    errors = {}
    if args.answers:
        errors = exercises.score(read_json(args.answers), answers)
        report["predictions"] = dict(total=len(tasks), failed=len(errors), issues=errors)
    if args.work:
        work = require_under_runs(args.work, "archive")
        report.update(replay(work))
        if args.save:
            folder = ROOT / "runs/aipostdoc_review_protocols_2026-12-17"
            folder.mkdir(exist_ok=True)
            path = folder / f"review-{datetime.now(timezone.utc):%Y%m%dT%H%M%S%fZ}.json"
            report["run_manifest"] = manifest(work, path, started)
            save_result(path, report)
            print("Saved", path)
        del report["replies"]
        report.pop("run_manifest", None)
    print(json.dumps(report, indent=2))
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
