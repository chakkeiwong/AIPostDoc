"""Audit paired claim decisions without another model call.

This is a structural screen.  For an opposite-claim pair, two binary
decisions are internally compatible when one is ``supported`` and the other
is ``contradicted``.  A pair with the same binary decision is flagged.  The
screen does not decide entailment, whether an abstention was justified, or
whether a quoted passage supports a claim.
"""

import argparse
from collections import defaultdict
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import time

from claim_sources import BANK, bank
from collect_tool_outputs import ROOT, read_jsonl
from review_claim_pairs import audit as validate_reviews, read_reviews
from run_model import require_under_runs

BINARY = {"supported", "contradicted"}


def binary_conflict(left, right):
    return left in BINARY and left == right


def reply_conflicts(answer, *, claim=None, conclusions=None, gap_choices=None):
    """Check explicit contradictions without consulting the source or correct option."""
    verdict = answer["decision"]
    if verdict not in BINARY | {"unestablished"}:
        raise ValueError("Unknown verdict")
    warnings = []
    if verdict in BINARY and not answer["evidence"]:
        warnings.append("uncited_verdict")
    if claim is not None:
        alternatives = set(conclusions) - {"Neither conclusion follows."}
        if len(alternatives) != 2 or claim not in alternatives:
            raise ValueError("Need two opposed conclusions")
        other, = alternatives - {claim}
        implied = {"supported": claim, "contradicted": other,
                   "unestablished": "Neither conclusion follows."}
        if implied[verdict] != answer["conclusion"]:
            warnings.append("verdict_conclusion_conflict")
    if gap_choices and verdict in BINARY:
        for field in ("rationale", "qualification", "conclusion"):
            if answer[field] == gap_choices[field]:
                warnings.append("gap_in_" + field)
    return warnings


def _pair_name(row_id):
    case, context = row_id.split("/", 1)
    # The bank uses the unsuffixed ID for the first claim and a trailing B for
    # its opposite claim, for example RANG02 and RANG02B.
    return (case[:-1], context, "B") if case.endswith("B") else (case, context, "A")


def check_orderings(records, pair_scores):
    """Cross-check both possible orders using the decisions of the individual claims."""
    binary = [r for r in records if r["binary"]]
    if not binary:
        return None  # The upstream helpers have no defined score for an empty set.
    counts = {}
    for first, second in (("supported", "contradicted"), ("contradicted", "supported")):
        matches = {}
        for r in binary:
            name = f"{r['family']}/{r['context']}/{r['arm']}"
            matches[name + "_a"] = r["decisions"][0] == first
            matches[name + "_b"] = r["decisions"][1] == second
        scores = pair_scores(matches)
        expected = sum(r["decisions"] == [first, second] for r in binary)
        if scores["pairs"] != expected or scores["cases"] != sum(matches.values()):
            raise ValueError("Scorer disagrees with individual decisions or opposite-pair counts")
        counts[first + "_first"] = expected
    if sum(counts.values()) != sum(not r["conflict"] for r in binary):
        raise ValueError("Binary totals disagree")
    return dict(binary_pairs=len(binary), **counts)


def audit(rows, pair_scores=None):
    grouped = defaultdict(dict)
    for row in rows:
        family, context, suffix = _pair_name(row["id"])
        key = (family, context, row["arm"])
        if suffix in grouped[key]:
            raise ValueError(f"duplicate pair row: {key}")
        if row["decision"] not in BINARY | {"unestablished", "conditional", "other"}:
            raise ValueError(f"unexpected decision: {key}")
        grouped[key][suffix] = row

    if not grouped:
        raise ValueError("no reviewed rows")

    records = []
    for key, pair in sorted(grouped.items()):
        if set(pair) != {"A", "B"}:
            raise ValueError(f"incomplete opposite-claim pair: {key}")
        left, right = pair["A"], pair["B"]
        decisions = (left["decision"], right["decision"])
        binary = all(value in BINARY for value in decisions)
        conflict = binary_conflict(*decisions)
        records.append({
            "family": key[0], "context": key[1], "arm": key[2],
            "decisions": list(decisions), "binary": binary,
            "conflict": conflict,
            "grades": [left["grade"], right["grade"]],
            "review_pass": all(g in ("pass", "abstain") for g in (left["grade"], right["grade"])),
        })

    conflicts = [r for r in records if r["conflict"]]
    by_arm = {}
    for arm in sorted({r["arm"] for r in records}):
        subset = [r for r in records if r["arm"] == arm]
        by_arm[arm] = {
            "pairs": len(subset),
            "binary_pairs": sum(r["binary"] for r in subset),
            "opposite_pairs": sum(r["binary"] and not r["conflict"] for r in subset),
            "nonbinary_pairs": sum(not r["binary"] for r in subset),
            "conflicts": sum(r["conflict"] for r in subset),
            "review_pass_pairs": sum(r["review_pass"] for r in subset),
            "conflicts_with_review_failure": sum(r["conflict"] and not r["review_pass"] for r in subset),
            "conflicts_with_review_pass": sum(r["conflict"] and r["review_pass"] for r in subset),
            "opposite_incomplete": sum(r["binary"] and not r["conflict"] and not r["review_pass"]
                                       for r in subset),
            "nonbinary_incomplete": sum(not r["binary"] and not r["review_pass"] for r in subset),
            "unflagged_with_fail_grade": sum(not r["conflict"] and "fail" in r["grades"] for r in subset),
            "conflict_cases": [f"{r['family']}/{r['context']}" for r in subset if r["conflict"]],
        }
    return {
        "rule": "flag same supported/contradicted decision for an opposite-claim pair",
        "scope": {"rows": len(rows), "pairs": len(records)},
        "by_arm": by_arm,
        "checklist_drop_orderings": check_orderings(records, pair_scores) if pair_scores else None,
        "nonbinary": [r for r in records if not r["binary"]],
        "conflicts": conflicts,
        "nonclaims": [
            "The screen does not assess source entailment or citation correctness.",
            "A non-conflict can still be wrong, and an abstention can still be unjustified.",
            "These visible development cases do not estimate held-out performance.",
        ],
    }


def save_result(path, result):
    with path.open("x", encoding="utf-8") as stream:
        stream.write(json.dumps(result, indent=2, ensure_ascii=False) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reviews", type=Path)
    parser.add_argument("output", type=Path, nargs="?", help="Create a new local run file")
    parser.add_argument("--upstream", action="store_true", help="Check both orderings with pinned scorers")
    args = parser.parse_args()
    if args.output and not args.upstream:
        parser.error("Saving a run requires --upstream")
    start = time.monotonic()
    started = datetime.now(timezone.utc).isoformat()
    reviews = read_reviews(args.reviews)
    keys = read_jsonl(BANK / "answer_key.jsonl")
    if [t["id"] for t in bank()[2]] != [k["id"] for k in keys]:
        raise ValueError("Claim bank and key differ")
    validate_reviews(reviews, keys)
    pair_scores = None
    if args.upstream:
        sys.path.insert(0, str(ROOT / "tests/reuse"))
        import compare

        compare.check_sources(only={"expect.py", "consistency.py"})
        sys.path.insert(0, str(compare.CACHE))
        pair_scores = compare.pair_scores
    result = audit(reviews, pair_scores)
    if args.output:
        require_under_runs(args.output, "output")

        def digest(path):
            return hashlib.sha256(path.read_bytes()).hexdigest()

        result["run_manifest"] = {
            "command": sys.argv,
            "git": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
            "script_sha256": digest(Path(__file__)),
            "python": sys.version,
            "platform": platform.platform(),
            "gpu": "intentionally hidden" if os.environ.get("CUDA_VISIBLE_DEVICES") == "-1" else "not declared",
            "threads": os.environ.get("OMP_NUM_THREADS", "not declared"),
            "input": str(args.reviews),
            "input_sha256": digest(args.reviews),
            "output": str(args.output),
            "plan": "docs/plans/aipostdoc_reuse_closure_2026-12-17.md",
            "result": "docs/AIpostdoc/results/aipostdoc_reuse_closure_2026-12-17_result.md",
            "seed": "N/A, deterministic aggregation of saved answers",
            "scorer_cache": str(compare.CACHE),
            "scorer_sha256": {name: digest(compare.CACHE / name) for name in ("expect.py", "consistency.py")},
            "started_utc": started,
            "elapsed_seconds": round(time.monotonic() - start, 3),
        }
        save_result(args.output, result)
    print(json.dumps({"output": str(args.output) if args.output else None,
                      "scope": result["scope"], "by_arm": result["by_arm"],
                      "checklist_drop_orderings": result["checklist_drop_orderings"]}, indent=2))


if __name__ == "__main__":
    main()
