#!/usr/bin/env python3
"""Build Phase 16 Batch 03 manifest from unread V6 queue rows."""

from __future__ import annotations

import csv
from collections import Counter, defaultdict
from pathlib import Path


BASE = Path(__file__).resolve().parent
QUEUE = BASE / "v6_second_wave_reading_queue.tsv"
STATUS = BASE / "v6_second_wave_reading_status.tsv"
MANIFEST = BASE / "phase16_batch03_manifest.tsv"
SUMMARY = BASE / "phase16_batch03_manifest_summary.md"


TARGETS = {
    "M11": 12,
    "M14": 12,
    "M17": 12,
    "M20": 3,
    "M04": 12,
    "M08": 12,
    "M13": 10,
    "M01": 8,
    "M02": 8,
    "M09": 8,
    "M03": 4,
    "M05": 4,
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


def sort_key(row: dict[str, str]) -> tuple[int, int, str, str]:
    # Keep the queue's score, but prefer non-plan artifacts inside each macro
    # when available because Phase 16 is scene mining, not plan counting.
    plan_penalty = 1 if row["artifact_class"] == "plan_or_runbook" else 0
    return (plan_penalty, -int(row["selection_score"]), row["artifact_class"], row["path"])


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
        rows = sorted(by_macro.get(macro_id, []), key=sort_key)
        for row in rows[:target]:
            selected.append({"batch_id": "phase16_batch03", "batch_rank": str(len(selected) + 1), **row})

    fields = ["batch_id", "batch_rank"] + list(queue[0].keys())
    write_tsv(MANIFEST, selected, fields)

    macro_counts = Counter(row["macro_id"] for row in selected)
    class_counts = Counter(row["artifact_class"] for row in selected)
    canonical_counts = Counter(row["canonical_candidate"] for row in selected)
    lines = [
        "# Phase 16 Batch 03 Manifest Summary",
        "",
        "Date: 2026-07-07",
        "",
        "Selection rationale: third V6 second-wave direct-reading tranche. This",
        "batch prioritizes under-read published-result, synthetic-validation,",
        "Trial 1 review, and pydsge setup lanes, while keeping OBC, Dynare,",
        "foundation, CBL, Appendix I-L, posterior, and final-audit connectors.",
        "",
        "Skeptical audit: PASS WITH GUARD. The batch is partly plan-heavy because",
        "the remaining queue for M11/M14/M17 consists mainly of plans and review",
        "records. The guard is that each selected row must be read for concrete",
        "scene content or target-class lessons; no plan row may count as runtime",
        "or scientific evidence by itself.",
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
    lines.extend(["", "## Canonical Counts", ""])
    for key, value in canonical_counts.most_common():
        lines.append(f"- `{key}`: {value}")
    lines.append("")
    SUMMARY.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
