#!/usr/bin/env python3
"""Build Phase 16 Batch 04 manifest from remaining high-value rows."""

from __future__ import annotations

import csv
from collections import Counter, defaultdict
from pathlib import Path


BASE = Path(__file__).resolve().parent
QUEUE = BASE / "v6_second_wave_reading_queue.tsv"
STATUS = BASE / "v6_second_wave_reading_status.tsv"
MANIFEST = BASE / "phase16_batch04_manifest.tsv"
SUMMARY = BASE / "phase16_batch04_manifest_summary.md"


TARGETS = {
    "M01": 16,
    "M02": 14,
    "M13": 16,
    "M09": 12,
    "M08": 10,
    "M04": 10,
    "UNMAPPED": 6,
    "M06": 4,
    "M03": 3,
    "M18": 1,
}


def read_tsv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, str]], fields: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def sort_key(row: dict[str, str]) -> tuple[int, int, int, str]:
    class_priority = {
        "data_or_runtime_output": 0,
        "candidate_or_node": 1,
        "code_or_model": 2,
        "ledger_or_inventory": 3,
        "document": 4,
        "result_or_close": 5,
        "review": 6,
        "plan_or_runbook": 7,
    }.get(row["artifact_class"], 8)
    return (class_priority, -int(row["selection_score"]), int(row["queue_rank_within_macro"]), row["path"])


def main() -> None:
    queue = read_tsv(QUEUE)
    status = read_tsv(STATUS)
    done = {row["path"] for row in status}

    by_macro: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in queue:
        if row["path"] in done:
            continue
        if row["macro_id"] in TARGETS:
            by_macro[row["macro_id"]].append(row)

    selected: list[dict[str, str]] = []
    for macro_id, target in TARGETS.items():
        for row in sorted(by_macro.get(macro_id, []), key=sort_key)[:target]:
            selected.append({"batch_id": "phase16_batch04", "batch_rank": str(len(selected) + 1), **row})

    fields = ["batch_id", "batch_rank"] + list(queue[0].keys())
    write_tsv(MANIFEST, selected, fields)

    macro_counts = Counter(row["macro_id"] for row in selected)
    class_counts = Counter(row["artifact_class"] for row in selected)
    lines = [
        "# Phase 16 Batch 04 Manifest Summary",
        "",
        "Date: 2026-07-07",
        "",
        "Selection rationale: fourth V6 second-wave direct-reading tranche.",
        "This batch prioritizes remaining high-value non-plan artifacts first,",
        "then fills with high-score CBL, Appendix I-L, foundation/source,",
        "posterior, OBC, Dynare/forensic, and final-report connectors.",
        "",
        "Skeptical audit: PASS WITH GUARD. The remaining queue still contains",
        "many high-scoring plans, but Batch 04 prefers data, candidates, code,",
        "ledgers, and documents before plans. Plan rows may count only as",
        "decision/target-class evidence, not as runtime evidence.",
        "",
        f"- Rows: {len(selected)}",
        f"- Macro buckets: {len(macro_counts)}",
        f"- Artifact classes: {len(class_counts)}",
        "",
        "## Macro Counts",
        "",
    ]
    for key, value in macro_counts.most_common():
        lines.append(f"- `{key}`: {value}")
    lines.extend(["", "## Artifact Class Counts", ""])
    for key, value in class_counts.most_common():
        lines.append(f"- `{key}`: {value}")
    lines.append("")
    SUMMARY.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
