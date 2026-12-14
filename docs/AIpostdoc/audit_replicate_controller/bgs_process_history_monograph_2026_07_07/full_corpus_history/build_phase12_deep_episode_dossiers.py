#!/usr/bin/env python3
"""Build Phase 12 deep episode delta dossiers from Phase 11 reading logs."""

from __future__ import annotations

import csv
from collections import Counter, defaultdict
from pathlib import Path


BASE = Path(__file__).resolve().parent
STATUS = BASE / "deep_reading_status.tsv"
SURPRISE = BASE / "contradiction_and_surprise_log.tsv"
OUTDIR = BASE / "deep_episode_dossiers"
INDEX = BASE / "deep_episode_dossier_delta_index.md"


MACRO_TITLES = {
    "M01": "Active Liquidity, QE, And CBL Model Design",
    "M02": "Appendix I-L Same-Object And Best Reconstruction",
    "M03": "D447 Final Committee Report And Final Audit",
    "M04": "Dynare Bridge And Same-Surface Likelihood",
    "M05": "Early Governance, Monograph Standard, And Reader Discovery",
    "M06": "Final Report Assembly And Committee Submission",
    "M07": "Miscellaneous Support Triage",
    "M08": "OBC Lower-Bound Exactness And Approximation",
    "M09": "Posterior, Sampler, Prior, And Ridge Debugging",
    "M10": "Process-History Monograph Repair",
    "M11": "Published Figures, Tables, And Counterfactual Replay",
    "M12": "Snapshot08 Foundation-First Benchmark",
    "M13": "Source-Led Foundation And Candidate Tree",
    "M14": "Synthetic Data Recovery And Validation",
    "M15": "Trial 1 Candidate Mods And Tool Lessons",
    "M16": "Trial 1 Phase Plans And Governance",
    "M17": "Trial 1 Reports, Reviews, And Process Logs",
    "M18": "Trial 1 Research Dossiers And Proposition Packets",
    "M19": "Trial 1 Source And Durable Evidence Fixtures",
    "M20": "pydsge/YAML Runtime Compatibility And Setup",
    "UNMAPPED": "Unmapped Early Support Corpus",
}


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def safe_name(macro_id: str) -> str:
    title = MACRO_TITLES.get(macro_id, macro_id).lower()
    cleaned = "".join(ch if ch.isalnum() else "_" for ch in title)
    while "__" in cleaned:
        cleaned = cleaned.replace("__", "_")
    return f"{macro_id}_{cleaned.strip('_')}.md"


def bullet_rows(rows: list[dict[str, str]], field: str, limit: int = 12) -> list[str]:
    out = []
    for row in rows[:limit]:
        out.append(f"- `{row['path']}`: {row[field]}")
    if len(rows) > limit:
        out.append(f"- ... {len(rows) - limit} additional rows recorded in `deep_reading_status.tsv`.")
    return out


def build_dossier(macro_id: str, rows: list[dict[str, str]], surprises: list[dict[str, str]]) -> str:
    title = MACRO_TITLES.get(macro_id, macro_id)
    status_counts = Counter(row["read_status"] for row in rows)
    class_counts = Counter(row["artifact_class"] for row in rows)
    lesson_counts = Counter(
        lesson
        for row in rows
        for lesson in row["lesson_ids"].split(",")
        if lesson
    )
    phase11_batches = Counter(row["batch_id"] for row in rows)
    changed = [row for row in rows if row["read_status"] in {"deepens_v4", "contradicts_v4"}]
    support = [row for row in rows if row["read_status"] == "support_only"]
    confirm = [row for row in rows if row["read_status"] == "confirms_v4"]

    lines = [
        f"# Phase 12 Deep Episode Delta Dossier: {macro_id} {title}",
        "",
        "Date: 2026-07-07",
        "",
        "## Evidence Scope",
        "",
        f"- Phase 11 rows: {len(rows)}",
        f"- Phase 11 batches: {', '.join(f'{k}={v}' for k, v in sorted(phase11_batches.items()))}",
        f"- Read-status counts: {', '.join(f'{k}={v}' for k, v in sorted(status_counts.items()))}",
        f"- Artifact-class counts: {', '.join(f'{k}={v}' for k, v in sorted(class_counts.items()))}",
        f"- Lesson IDs touched: {', '.join(f'{k}={v}' for k, v in sorted(lesson_counts.items())) or 'none'}",
        f"- Contradiction/surprise rows: {len(surprises)}",
        "",
        "This dossier is a Phase 12 delta layer. It does not replace the Phase 4",
        "episode dossier and does not authorize final monograph prose by itself.",
        "",
        "## What Phase 11 Adds Or Changes",
        "",
    ]

    if changed:
        lines.extend(bullet_rows(changed, "summary", limit=10))
    else:
        lines.append("- No story-changing row was recorded for this macro; Phase 11 evidence is support-only or confirming.")

    lines.extend(["", "## Contradictions, Surprises, Or Corrections", ""])
    if surprises:
        for row in surprises:
            lines.append(
                f"- `{row['finding_type']}` from `{row['path']}`: {row['evidence_summary']}"
            )
    else:
        lines.append("- No separate contradiction/surprise row was recorded for this macro.")

    lines.extend(["", "## What Merely Confirms Or Supports The Existing Story", ""])
    if confirm:
        lines.extend(bullet_rows(confirm, "summary", limit=5))
    if support:
        lines.extend(bullet_rows(support, "summary", limit=8))
    if not confirm and not support:
        lines.append("- No support-only or confirm-only rows were recorded.")

    lines.extend(["", "## Monograph Implications", ""])
    if macro_id in {"M17", "M15", "M18", "UNMAPPED"}:
        lines.append(
            "The future monograph should give the early Trial-1 machinery more credit while explaining why it still failed the senior-PI standard."
        )
    elif macro_id == "M20":
        lines.append(
            "The future monograph should treat pydsge recovery as environment and source-code archaeology before it becomes scientific replication evidence."
        )
    elif macro_id in {"M03", "M06", "M13"}:
        lines.append(
            "The future monograph should preserve the restricted-surface and lead-candidate boundaries instead of narrating the final package as solved BGS."
        )
    elif macro_id == "M01":
        lines.append(
            "The future monograph should explain active CBL/liquidity as a structural candidate-family problem, not a scalar prior or covariance bug."
        )
    elif macro_id == "M09":
        lines.append(
            "The future monograph should separate author-path sampler/table evidence from structural posterior convergence."
        )
    elif macro_id == "M10":
        lines.append(
            "The future monograph should cite the full-corpus plan as the anti-fake-work repair, while admitting the 37k-file limit."
        )
    else:
        lines.append(
            "The future monograph should incorporate the Phase 11 evidence only where it clarifies the episode's claim boundary, mechanism, or reader-facing lesson."
        )

    lines.extend(["", "## Nonclaims", ""])
    lines.extend(
        [
            "- This delta dossier does not claim total corpus reading.",
            "- This delta dossier does not claim final BGS truth or final full-BGS replication.",
            "- Support-only rows are not promoted into story-changing evidence.",
            "- Runtime, data, code, and review artifacts retain their original claim boundaries.",
        ]
    )

    return "\n".join(lines) + "\n"


def main() -> None:
    rows = read_tsv(STATUS)
    surprises = read_tsv(SURPRISE)
    phase11_rows = [row for row in rows if row["batch_id"].startswith("phase11_batch")]
    by_macro: dict[str, list[dict[str, str]]] = defaultdict(list)
    by_macro_surprises: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in phase11_rows:
        by_macro[row["macro_id"]].append(row)
    for row in surprises:
        if row["batch_id"].startswith("phase11_batch"):
            by_macro_surprises[row["macro_id"]].append(row)

    OUTDIR.mkdir(parents=True, exist_ok=True)
    index_rows = []
    for macro_id in sorted(by_macro):
        path = OUTDIR / safe_name(macro_id)
        dossier = build_dossier(macro_id, by_macro[macro_id], by_macro_surprises.get(macro_id, []))
        path.write_text(dossier, encoding="utf-8")
        index_rows.append(
            {
                "macro": macro_id,
                "title": MACRO_TITLES.get(macro_id, macro_id),
                "rows": str(len(by_macro[macro_id])),
                "surprises": str(len(by_macro_surprises.get(macro_id, []))),
                "path": path.relative_to(BASE).as_posix(),
            }
        )

    total_rows = sum(int(row["rows"]) for row in index_rows)
    total_surprises = sum(int(row["surprises"]) for row in index_rows)
    lines = [
        "# Phase 12 Deep Episode Dossier Delta Index",
        "",
        "Date: 2026-07-07",
        "",
        "## Status",
        "",
        "```text",
        "PHASE12_DEEP_EPISODE_DELTA_DOSSIERS_BUILT_FROM_PHASE11_QUEUE",
        "```",
        "",
        f"Total Phase 11 rows represented: {total_rows}",
        f"Total contradiction/surprise rows represented: {total_surprises}",
        "",
        "These delta dossiers are a bridge from Phase 11 reading notes to Phase 13",
        "lesson saturation. They are not the final process-history monograph.",
        "",
        "## Delta Dossiers",
        "",
        "| Macro | Title | Rows | Surprise Rows | Dossier |",
        "| --- | --- | ---: | ---: | --- |",
    ]
    for row in index_rows:
        lines.append(
            f"| {row['macro']} | {row['title']} | {row['rows']} | {row['surprises']} | `{row['path']}` |"
        )
    lines.extend(
        [
            "",
            "## Nonclaims",
            "",
            "- This index does not claim all 37k inventory files were read.",
            "- This index does not claim final monograph readiness.",
            "- This index does not certify BGS scientific truth or product readiness.",
        ]
    )
    INDEX.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
