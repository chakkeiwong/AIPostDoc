#!/usr/bin/env python3
"""Build a path/metadata inventory for the BGS process-history corpus."""

from __future__ import annotations

import csv
import os
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path


REPO = Path(__file__).resolve().parents[5]
OUT_DIR = Path(__file__).resolve().parent

DEDICATED_ROOTS = [
    Path("docs/FullRealLifeCaseStudy"),
    Path("docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"),
    Path("docs/AIpostdoc/finalBGS"),
    Path("docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26"),
    Path("docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07"),
]

FILTERED_ROOTS = [
    Path("docs/plans"),
    Path("docs/reviews"),
]

BGS_RE = re.compile(r"(bgs|boehl|quantitative[ _-]?easing|qe_bgs)", re.I)
DATE_RE = re.compile(r"(20\d{2})[-_](\d{2})[-_](\d{2})")
DNUM_RE = re.compile(r"(?:^|[_/-])d(\d{1,4})(?:[a-z])?(?:[_/-]|$)", re.I)
PHASE_RE = re.compile(r"(phase[_-]?\d+[a-z]?|ms\d+|snapshot[_-]?\d+|trial\d+)", re.I)


@dataclass(frozen=True)
class Row:
    path: str
    root: str
    size_bytes: int
    extension: str
    date_hint: str
    d_number: str
    phase_hint: str
    artifact_class: str
    canonical_candidate: str


def date_hint(path: str) -> str:
    match = DATE_RE.search(path)
    if not match:
        return ""
    return "-".join(match.groups())


def d_number(path: str) -> str:
    match = DNUM_RE.search(path)
    if not match:
        return ""
    return f"D{int(match.group(1)):03d}"


def phase_hint(path: str) -> str:
    match = PHASE_RE.search(path)
    return match.group(1).lower().replace("-", "_") if match else ""


def artifact_class(path: str, suffix: str) -> str:
    low = path.lower()
    name = Path(path).name.lower()
    if "plan" in low or "subplan" in low or "runbook" in low:
        return "plan_or_runbook"
    if "review" in low or "claude" in low or "codex" in low:
        return "review"
    if "result" in low or "close_record" in low or "readout" in low or "verdict" in low:
        return "result_or_close"
    if "ledger" in low or "manifest" in low or "inventory" in low or "matrix" in low:
        return "ledger_or_inventory"
    if "node" in low or "hypothesis" in low or "candidate" in low:
        return "candidate_or_node"
    if suffix in {".mod", ".yaml", ".yml", ".m", ".py", ".do", ".ipynb"}:
        return "code_or_model"
    if suffix in {".csv", ".tsv", ".json", ".jsonl", ".mat", ".npz", ".npy", ".pkl", ".pickle"}:
        return "data_or_runtime_output"
    if suffix in {".tex", ".pdf", ".txt"} and ("report" in low or "monograph" in low or "snapshot" in low):
        return "reader_report_or_snapshot"
    if suffix in {".png", ".jpg", ".jpeg", ".svg", ".pdf"} and ("figure" in low or "graph" in low or "plot" in low):
        return "figure_or_image"
    if suffix in {".md", ".tex", ".pdf", ".txt"}:
        return "document"
    if name.startswith("."):
        return "hidden_or_build_sidecar"
    return "other"


def canonical_candidate(path: str, cls: str) -> str:
    low = path.lower()
    strong_terms = [
        "master_program",
        "result",
        "close_record",
        "senior_pi_readout",
        "final",
        "verdict",
        "summary",
        "report",
        "readout",
        "review_bundle",
        "phase_result",
        "reset_memo",
    ]
    if any(term in low for term in strong_terms):
        return "likely_canonical"
    if cls in {"plan_or_runbook", "result_or_close", "reader_report_or_snapshot"}:
        return "canonical_candidate"
    if cls in {"code_or_model", "data_or_runtime_output"} and "local_inputs" in low:
        return "supporting_witness"
    return "derivative_or_support"


def iter_files() -> list[tuple[Path, str]]:
    items: list[tuple[Path, str]] = []
    for root in DEDICATED_ROOTS:
        abs_root = REPO / root
        if not abs_root.exists():
            continue
        for path in abs_root.rglob("*"):
            if path.is_file():
                items.append((path, str(root)))
    for root in FILTERED_ROOTS:
        abs_root = REPO / root
        if not abs_root.exists():
            continue
        for path in abs_root.rglob("*"):
            if path.is_file():
                rel = path.relative_to(REPO).as_posix()
                if BGS_RE.search(rel):
                    items.append((path, str(root)))
    dedup = {}
    for path, root in items:
        dedup[path.resolve()] = root
    return sorted(((path, root) for path, root in dedup.items()), key=lambda item: item[0].as_posix())


def build_rows() -> list[Row]:
    rows: list[Row] = []
    for path, root in iter_files():
        rel = path.relative_to(REPO).as_posix()
        suffix = path.suffix.lower()
        cls = artifact_class(rel, suffix)
        stat = path.stat()
        rows.append(
            Row(
                path=rel,
                root=root,
                size_bytes=stat.st_size,
                extension=suffix or "[none]",
                date_hint=date_hint(rel),
                d_number=d_number(rel),
                phase_hint=phase_hint(rel),
                artifact_class=cls,
                canonical_candidate=canonical_candidate(rel, cls),
            )
        )
    return rows


def write_inventory(rows: list[Row]) -> None:
    out = OUT_DIR / "bgs_artifact_inventory.tsv"
    with out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(Row.__dataclass_fields__), delimiter="\t")
        writer.writeheader()
        for row in rows:
            writer.writerow(row.__dict__)


def top_counts(counter: Counter[str], limit: int = 30) -> str:
    lines = []
    for key, value in counter.most_common(limit):
        label = key if key else "[missing]"
        lines.append(f"- `{label}`: {value}")
    return "\n".join(lines)


def write_summary(rows: list[Row]) -> None:
    root_counts = Counter(row.root for row in rows)
    class_counts = Counter(row.artifact_class for row in rows)
    ext_counts = Counter(row.extension for row in rows)
    date_counts = Counter(row.date_hint for row in rows)
    d_counts = Counter(row.d_number for row in rows)
    canonical_counts = Counter(row.canonical_candidate for row in rows)
    total_bytes = sum(row.size_bytes for row in rows)

    summary = f"""# BGS Artifact Inventory Summary

Date: 2026-07-07

## Verdict

```text
PHASE0_1_INVENTORY_GENERATED_NOT_READ_OR_SYNTHESIZED
```

This file summarizes a mechanical path/metadata inventory. It does not claim
the artifacts have been read, understood, or synthesized.

## Totals

- Inventory rows: {len(rows)}
- Total bytes: {total_bytes}
- Dedicated roots included wholesale: {len(DEDICATED_ROOTS)}
- Filtered roots included by BGS/Boehl/QE path match: {len(FILTERED_ROOTS)}

## Counts By Root

{top_counts(root_counts, 20)}

## Counts By Artifact Class

{top_counts(class_counts, 20)}

## Counts By Canonical-Candidate Heuristic

{top_counts(canonical_counts, 20)}

## Counts By Extension

{top_counts(ext_counts, 30)}

## Counts By Date Hint

{top_counts(date_counts, 30)}

## Counts By D-Number Hint

{top_counts(d_counts, 40)}

## Next Step

Use this inventory to build an episode candidate map. Do not write final
monograph prose until episode dossiers are accepted.
"""
    (OUT_DIR / "bgs_artifact_inventory_summary.md").write_text(summary, encoding="utf-8")


def main() -> None:
    rows = build_rows()
    write_inventory(rows)
    write_summary(rows)


if __name__ == "__main__":
    main()
