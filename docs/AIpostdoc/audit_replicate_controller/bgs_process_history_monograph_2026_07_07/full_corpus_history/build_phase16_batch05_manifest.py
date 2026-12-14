#!/usr/bin/env python3
"""Build Phase 16 Batch 05 manifest from all remaining V6 queue rows."""

from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path


BASE = Path(__file__).resolve().parent
QUEUE = BASE / "v6_second_wave_reading_queue.tsv"
STATUS = BASE / "v6_second_wave_reading_status.tsv"
MANIFEST = BASE / "phase16_batch05_manifest.tsv"
SUMMARY = BASE / "phase16_batch05_manifest_summary.md"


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
        "code_or_model": 0,
        "document": 1,
        "ledger_or_inventory": 2,
        "candidate_or_node": 3,
        "data_or_runtime_output": 4,
        "result_or_close": 5,
        "review": 6,
        "plan_or_runbook": 7,
    }.get(row["artifact_class"], 8)
    return (class_priority, -int(row["selection_score"]), int(row["queue_rank_within_macro"]), row["path"])


def main() -> None:
    queue = read_tsv(QUEUE)
    status = read_tsv(STATUS)
    done = {row["path"] for row in status}
    remaining = [row for row in queue if row["path"] not in done]
    selected = [
        {"batch_id": "phase16_batch05", "batch_rank": str(idx), **row}
        for idx, row in enumerate(sorted(remaining, key=sort_key), start=1)
    ]

    fields = ["batch_id", "batch_rank"] + list(queue[0].keys())
    write_tsv(MANIFEST, selected, fields)

    macro_counts = Counter(row["macro_id"] for row in selected)
    class_counts = Counter(row["artifact_class"] for row in selected)
    lines = [
        "# Phase 16 Batch 05 Manifest Summary",
        "",
        "Date: 2026-07-07",
        "",
        "Selection rationale: final V6 second-wave direct-reading tranche.",
        "Batch 05 selects every remaining unread row from the 486-row queue.",
        "It prioritizes non-plan artifacts first for reading order, but it does",
        "not discard plan rows because Phase 16 should close only after every",
        "queued row has an explicit status.",
        "",
        "Skeptical audit: PASS WITH LIMITS. The remaining queue is plan-heavy,",
        "so many rows can only provide decision, target-class, control, or",
        "historical-process evidence. They cannot count as runtime, scientific,",
        "posterior, or equation-proof evidence unless the row itself contains",
        "that technical witness.",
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
    print("phase16_batch05 rows", len(selected))
    print("phase16_batch05 macros", dict(macro_counts))
    print("phase16_batch05 classes", dict(class_counts))


if __name__ == "__main__":
    main()
