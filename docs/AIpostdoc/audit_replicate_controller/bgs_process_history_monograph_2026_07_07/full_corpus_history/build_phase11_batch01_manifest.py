#!/usr/bin/env python3
"""Create Phase 11 batch 01 reading manifest from the deep queue."""

from __future__ import annotations

import csv
from collections import Counter, defaultdict
from pathlib import Path


BASE = Path(__file__).resolve().parent
QUEUE = BASE / "deep_reading_queue.tsv"
BATCH = BASE / "phase11_batch01_manifest.tsv"
STATUS = BASE / "deep_reading_status.tsv"
SURPRISE = BASE / "contradiction_and_surprise_log.tsv"
NOTES = BASE / "deep_reading_notes"

TARGET_MACROS = ["UNMAPPED", "M13", "M01", "M09", "M02", "M04", "M06", "M08"]
CLASS_TARGETS = [
    "code_or_model",
    "data_or_runtime_output",
    "candidate_or_node",
    "review",
    "document",
    "plan_or_runbook",
    "result_or_close",
    "reader_report_or_snapshot",
]


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, str]], fields: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in fields})


def main() -> None:
    rows = read_tsv(QUEUE)
    rows_by_macro_class: dict[tuple[str, str], list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        rows_by_macro_class[(row["macro_id"], row["artifact_class"])].append(row)

    chosen: list[dict[str, str]] = []
    seen: set[str] = set()
    for macro_id in TARGET_MACROS:
        for artifact_class in CLASS_TARGETS:
            candidates = rows_by_macro_class.get((macro_id, artifact_class), [])
            if not candidates:
                continue
            row = candidates[0]
            if row["path"] not in seen:
                chosen.append(row)
                seen.add(row["path"])
    # Fill to at least 48 rows with remaining target macro rows, preserving queue order.
    for row in rows:
        if len(chosen) >= 48:
            break
        if row["macro_id"] in TARGET_MACROS and row["path"] not in seen:
            chosen.append(row)
            seen.add(row["path"])

    manifest_rows = []
    for idx, row in enumerate(chosen, start=1):
        out = dict(row)
        out["batch_id"] = "phase11_batch01"
        out["batch_rank"] = str(idx)
        manifest_rows.append(out)

    fields = [
        "batch_id",
        "batch_rank",
        "macro_id",
        "macro_title",
        "queue_rank_within_macro",
        "path",
        "artifact_class",
        "canonical_candidate",
        "d_number",
        "date_hint",
        "read_reason",
        "phase11_task",
    ]
    write_tsv(BATCH, manifest_rows, fields)

    NOTES.mkdir(exist_ok=True)
    if not STATUS.exists():
        write_tsv(
            STATUS,
            [],
            [
                "batch_id",
                "batch_rank",
                "macro_id",
                "artifact_class",
                "path",
                "read_status",
                "note_path",
                "v4_impact",
                "lesson_ids",
                "summary",
            ],
        )
    if not SURPRISE.exists():
        write_tsv(
            SURPRISE,
            [],
            [
                "batch_id",
                "macro_id",
                "artifact_class",
                "path",
                "finding_type",
                "v4_impact",
                "lesson_impact",
                "evidence_summary",
            ],
        )

    class_counts = Counter(row["artifact_class"] for row in manifest_rows)
    macro_counts = Counter(row["macro_id"] for row in manifest_rows)
    summary = [
        "# Phase 11 Batch 01 Manifest Summary",
        "",
        "Date: 2026-07-07",
        "",
        f"- Rows: {len(manifest_rows)}",
        f"- Macro buckets: {len(macro_counts)}",
        f"- Artifact classes: {len(class_counts)}",
        "",
        "## Macro Counts",
        "",
    ]
    for macro, count in macro_counts.most_common():
        summary.append(f"- `{macro}`: {count}")
    summary.extend(["", "## Artifact Class Counts", ""])
    for artifact_class, count in class_counts.most_common():
        summary.append(f"- `{artifact_class}`: {count}")
    summary.append("")
    (BASE / "phase11_batch01_manifest_summary.md").write_text("\n".join(summary), encoding="utf-8")


if __name__ == "__main__":
    main()
