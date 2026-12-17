"""Audit paired claim decisions without another model call.

This is a structural screen.  For an opposite-claim pair, two binary
decisions are internally compatible when one is ``supported`` and the other
is ``contradicted``.  A pair with the same binary decision is flagged.  The
screen does not decide entailment, whether an abstention was justified, or
whether a quoted passage supports a claim.
"""

import argparse
import csv
from datetime import datetime, timezone
import hashlib
import json
from collections import defaultdict
from pathlib import Path
import platform
import os
import subprocess
import sys
import time


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tests/reuse"))
import compare  # noqa: E402

# The reuse comparison loads the pinned CheckList and DROP helpers from its
# configured cache.  This path is ignored and is used only when the optional
# scorer archive is present.
if compare.CACHE.exists():
    sys.path.insert(0, str(compare.CACHE))


BINARY = {"supported", "contradicted"}
FIELDS = ("id", "arm", "slot", "decision", "grade", "reason", "seconds", "answer_sha256")


def read_reviews(path):
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream, delimiter="\t")
        if tuple(reader.fieldnames or ()) != FIELDS:
            raise ValueError("unexpected review columns")
        return list(reader)


def _pair_name(row_id):
    case, context = row_id.split("/", 1)
    # The bank uses the unsuffixed ID for the first claim and a trailing B for
    # its opposite claim, for example RANG01 and RANG01B.
    return (case[:-1], context, "B") if case.endswith("B") else (case, context, "A")


def audit(rows):
    grouped = defaultdict(dict)
    for row in rows:
        family, context, suffix = _pair_name(row["id"])
        key = (family, context, row["arm"])
        if key in grouped:
            if suffix in grouped[key]:
                raise ValueError(f"duplicate pair row: {key}")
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
        conflict = binary and decisions[0] == decisions[1]
        records.append({
            "family": key[0], "context": key[1], "arm": key[2],
            "decisions": list(decisions), "binary": binary,
            "conflict": conflict,
            "grades": [left["grade"], right["grade"]],
            "review_pass": all(g in ("pass", "abstain") for g in (left["grade"], right["grade"])),
        })

    passed = {f"{r['family']}/{r['context']}/{r['arm']}_{suffix}": not r["conflict"]
              for r in records for suffix in ("a", "b")}
    # The existing CheckList and DROP implementations must agree on this
    # paired Boolean aggregation.  The imported scorers never see the answer
    # text and cannot award a source-faithfulness grade.
    pair_score = compare.pair_scores(passed)
    conflicts = [r for r in records if r["conflict"]]
    by_arm = {}
    for arm in sorted({r["arm"] for r in records}):
        subset = [r for r in records if r["arm"] == arm]
        by_arm[arm] = {
            "pairs": len(subset),
            "binary_pairs": sum(r["binary"] for r in subset),
            "conflicts": sum(r["conflict"] for r in subset),
            "review_pass_pairs": sum(r["review_pass"] for r in subset),
            "conflicts_with_review_failure": sum(r["conflict"] and not r["review_pass"] for r in subset),
            "conflicts_with_review_pass": sum(r["conflict"] and r["review_pass"] for r in subset),
            "nonconflict_review_failures": sum(not r["conflict"] and not r["review_pass"] for r in subset),
            "conflict_cases": [f"{r['family']}/{r['context']}" for r in subset if r["conflict"]],
        }
    return {
        "rule": "flag same supported/contradicted decision for an opposite-claim pair",
        "scope": {"rows": len(rows), "pairs": len(records)},
        "by_arm": by_arm,
        "checklist_drop_pair_score": pair_score,
        "conflicts": conflicts,
        "nonclaims": [
            "The screen does not assess source entailment or citation correctness.",
            "A non-conflict can still be wrong, and an abstention can still be unjustified.",
            "These visible development cases do not estimate held-out performance.",
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reviews", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    start = time.monotonic()
    compare.check_sources()
    result = audit(read_reviews(args.reviews))
    def digest(path):
        return hashlib.sha256(path.read_bytes()).hexdigest()
    result["run_manifest"] = {
        "command": sys.argv,
        "git": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "python": sys.version,
        "platform": platform.platform(),
        "gpu": "intentionally hidden" if os.environ.get("CUDA_VISIBLE_DEVICES") == "-1" else "not declared",
        "threads": os.environ.get("OMP_NUM_THREADS", "not declared"),
        "input": str(args.reviews),
        "input_sha256": digest(args.reviews),
        "scorer_cache": str(compare.CACHE),
        "scorer_sha256": {name: digest(compare.CACHE / name) for name in ("expect.py", "consistency.py")},
        "started_utc": datetime.now(timezone.utc).isoformat(),
        "elapsed_seconds": round(time.monotonic() - start, 3),
    }
    args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"output": str(args.output), "scope": result["scope"], "by_arm": result["by_arm"]}, indent=2))


if __name__ == "__main__":
    main()
