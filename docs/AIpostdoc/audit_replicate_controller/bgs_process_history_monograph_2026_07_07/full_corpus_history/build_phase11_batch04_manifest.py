#!/usr/bin/env python3
"""Build Phase 11 Batch 04 manifest from remaining unread queue rows.

Batch 04 is intentionally conservative: after three stratified batches, the
remaining unread queue is small enough to include all rows. This avoids a fake
saturation claim based on another sample.
"""

from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path


BASE = Path(__file__).resolve().parent
QUEUE = BASE / "deep_reading_queue.tsv"
STATUS = BASE / "deep_reading_status.tsv"
MANIFEST = BASE / "phase11_batch04_manifest.tsv"
SUMMARY = BASE / "phase11_batch04_manifest_summary.md"


def read_tsv(path: Path) -> list[dict[str, str]]:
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
    read_paths = {row["path"] for row in status}
    unread = [row for row in queue if row["path"] not in read_paths]

    rows: list[dict[str, str]] = []
    for idx, row in enumerate(unread, start=1):
        out = {"batch_id": "phase11_batch04", "batch_rank": str(idx), **row}
        rows.append(out)

    fields = ["batch_id", "batch_rank"] + list(queue[0].keys())
    write_tsv(MANIFEST, rows, fields)

    macro_counts = Counter(row["macro_id"] for row in rows)
    class_counts = Counter(row["artifact_class"] for row in rows)
    canonical_counts = Counter(row["canonical_candidate"] for row in rows)

    lines = [
        "# Phase 11 Batch 04 Manifest Summary",
        "",
        "Date: 2026-07-07",
        "",
        "Selection rationale: include all remaining unread Phase 11 queue rows",
        "after Batch 01--03, so Phase 11 can close with an explicit saturation",
        "or residual-blocker decision rather than another sample.",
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
    lines.extend(["", "## Canonical Candidate Counts", ""])
    for key, val in canonical_counts.most_common():
        lines.append(f"- `{key}`: {val}")
    lines.append("")
    SUMMARY.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
