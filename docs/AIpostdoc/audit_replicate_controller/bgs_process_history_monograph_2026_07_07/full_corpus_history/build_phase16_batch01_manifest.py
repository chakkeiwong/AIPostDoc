#!/usr/bin/env python3
"""Build Phase 16 Batch 01 manifest from the V6 second-wave queue."""

from __future__ import annotations

import csv
from collections import Counter, defaultdict
from pathlib import Path


BASE = Path(__file__).resolve().parent
QUEUE = BASE / "v6_second_wave_reading_queue.tsv"
STATUS = BASE / "v6_second_wave_reading_status.tsv"
MANIFEST = BASE / "phase16_batch01_manifest.tsv"
SUMMARY = BASE / "phase16_batch01_manifest_summary.md"


TARGETS = {
    "M13": 18,
    "M01": 18,
    "M09": 18,
    "M02": 18,
    "M04": 10,
    "M08": 8,
    "UNMAPPED": 10,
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

    rows: list[dict[str, str]] = []
    for macro_id, target in TARGETS.items():
        macro_rows = by_macro.get(macro_id, [])
        macro_rows.sort(
            key=lambda r: (
                r["artifact_class"] == "plan_or_runbook",
                -int(r["selection_score"]),
                r["artifact_class"],
                r["path"],
            )
        )
        selected = macro_rows[:target]
        for rank, row in enumerate(selected, start=1):
            rows.append({"batch_id": "phase16_batch01", "batch_rank": str(len(rows) + 1), **row})

    fields = ["batch_id", "batch_rank"] + list(queue[0].keys())
    write_tsv(MANIFEST, rows, fields)

    macro_counts = Counter(row["macro_id"] for row in rows)
    class_counts = Counter(row["artifact_class"] for row in rows)
    mode_counts = Counter(row["planned_read_mode"] for row in rows)
    lines = [
        "# Phase 16 Batch 01 Manifest Summary",
        "",
        "Date: 2026-07-07",
        "",
        "Selection rationale: first second-wave direct-reading tranche,",
        "prioritizing non-plan artifacts inside the largest under-covered",
        "macro buckets.",
        "",
        f"- Rows: {len(rows)}",
        f"- Macro buckets: {len(macro_counts)}",
        f"- Artifact classes: {len(class_counts)}",
        "",
        "## Macro Counts",
        "",
    ]
    for key, val in macro_counts.most_common():
        lines.append(f"- `{key}`: {val}")
    lines.extend(["", "## Artifact Class Counts", ""])
    for key, val in class_counts.most_common():
        lines.append(f"- `{key}`: {val}")
    lines.extend(["", "## Planned Read Modes", ""])
    for key, val in mode_counts.most_common():
        lines.append(f"- `{key}`: {val}")
    lines.append("")
    SUMMARY.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
