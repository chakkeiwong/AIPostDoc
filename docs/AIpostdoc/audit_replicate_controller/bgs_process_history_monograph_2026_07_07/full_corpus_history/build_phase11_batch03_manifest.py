#!/usr/bin/env python3
"""Create Phase 11 batch 03 reading manifest from unread deep-queue rows."""

from __future__ import annotations

import csv
from collections import Counter, defaultdict
from pathlib import Path


BASE = Path(__file__).resolve().parent
QUEUE = BASE / "deep_reading_queue.tsv"
STATUS = BASE / "deep_reading_status.tsv"
BATCH = BASE / "phase11_batch03_manifest.tsv"
SUMMARY = BASE / "phase11_batch03_manifest_summary.md"

TARGET_MACROS = [
    "M03",  # final D447 committee report and audit
    "M17",  # Trial 1 reports/reviews/process logs
    "M20",  # pydsge/YAML runtime setup
    "M18",  # Trial 1 research dossiers/proposition packets
    "M15",  # Trial 1 candidate mods/tool lessons
    "M10",  # process-history repair lane
    "M05",  # early governance still has unread anchor plans
    "M11",  # published replay remaining rows
    "M14",  # synthetic recovery remaining rows
    "M04",  # same-surface bridge remaining rows
    "M02",  # appendix remaining rows
    "M08",  # OBC remaining rows
]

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
        writer.writerows({field: row.get(field, "") for field in fields} for row in rows)


def main() -> None:
    queue_rows = read_tsv(QUEUE)
    status_rows = read_tsv(STATUS) if STATUS.exists() else []
    already_read = {row["path"] for row in status_rows if row.get("path")}

    rows_by_macro_class: dict[tuple[str, str], list[dict[str, str]]] = defaultdict(list)
    for row in queue_rows:
        if row["path"] in already_read:
            continue
        rows_by_macro_class[(row["macro_id"], row["artifact_class"])].append(row)

    chosen: list[dict[str, str]] = []
    seen: set[str] = set()

    # Breadth pass: one unread row per macro/class pair where available.
    for macro_id in TARGET_MACROS:
        for artifact_class in CLASS_TARGETS:
            candidates = rows_by_macro_class.get((macro_id, artifact_class), [])
            if not candidates:
                continue
            row = candidates[0]
            if row["path"] not in seen:
                chosen.append(row)
                seen.add(row["path"])

    # Depth pass: fill high-priority under-read macros first, preserving queue order.
    for row in queue_rows:
        if len(chosen) >= 72:
            break
        if row["path"] in already_read or row["path"] in seen:
            continue
        if row["macro_id"] in TARGET_MACROS:
            chosen.append(row)
            seen.add(row["path"])

    manifest_rows = []
    for idx, row in enumerate(chosen, start=1):
        out = dict(row)
        out["batch_id"] = "phase11_batch03"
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

    macro_counts = Counter(row["macro_id"] for row in manifest_rows)
    class_counts = Counter(row["artifact_class"] for row in manifest_rows)
    lines = [
        "# Phase 11 Batch 03 Manifest Summary",
        "",
        "Date: 2026-07-07",
        "",
        "Selection rationale: target unread high-risk strata that Batch 01 and",
        "Batch 02 did not directly cover enough for a saturation argument,",
        "especially final D447 audit, Trial 1 process/dossier/code support,",
        "process-history repair, and pydsge/YAML runtime setup.",
        "",
        f"- Rows: {len(manifest_rows)}",
        f"- Macro buckets: {len(macro_counts)}",
        f"- Artifact classes: {len(class_counts)}",
        "",
        "## Macro Counts",
        "",
    ]
    for macro_id, count in macro_counts.most_common():
        lines.append(f"- `{macro_id}`: {count}")
    lines.extend(["", "## Artifact Class Counts", ""])
    for artifact_class, count in class_counts.most_common():
        lines.append(f"- `{artifact_class}`: {count}")
    lines.append("")
    SUMMARY.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
