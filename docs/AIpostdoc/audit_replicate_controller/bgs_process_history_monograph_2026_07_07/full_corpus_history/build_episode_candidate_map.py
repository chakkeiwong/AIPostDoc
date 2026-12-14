#!/usr/bin/env python3
"""Cluster the BGS artifact inventory into candidate history episodes."""

from __future__ import annotations

import csv
import re
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path


OUT_DIR = Path(__file__).resolve().parent
INV = OUT_DIR / "bgs_artifact_inventory.tsv"

D_RUN_RE = re.compile(r"/(bgs_[^/]*?d\d{1,4}[^/]*)/", re.I)
PLAN_D_RE = re.compile(r"(bgs_d\d{1,4}[a-z]?_[^/]+?)(?:_plan|_subplan|_result|_review|_bundle|\.md)", re.I)


@dataclass
class Episode:
    episode_id: str
    title: str
    grouping_key: str
    artifact_count: int
    likely_canonical_count: int
    canonical_candidate_count: int
    roots: str
    artifact_classes: str
    d_numbers: str
    date_hints: str
    representative_paths: str
    next_phase_priority: str


def read_rows() -> list[dict[str, str]]:
    with INV.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def episode_key(row: dict[str, str]) -> tuple[str, str]:
    path = row["path"]
    low = path.lower()

    if "docs/fullreallifecasestudy/" in low:
        parts = path.split("/")
        if len(parts) >= 3:
            return ("full_case_study_" + parts[2], f"FullRealLifeCaseStudy {parts[2]}")

    if "bgs_snapshot08_benchmark_2026_05_26" in low:
        return ("snapshot08_benchmark", "Snapshot08 benchmark and foundation-first repair")

    if "docs/aipostdoc/finalbgs/" in low:
        return ("d447_final_committee_report", "D447 final committee report and MathDevMCP audit")

    if "bgs_process_history_monograph_2026_07_07" in low:
        return ("process_history_monograph", "Process-history monograph and archaeology lane")

    match = D_RUN_RE.search(path)
    if match:
        name = match.group(1)
        return (name.lower(), name.replace("_", " "))

    match = PLAN_D_RE.search(path)
    if match:
        name = match.group(1)
        return (name.lower(), name.replace("_", " "))

    if "dynaremcp_bgs_three_mcp_real_test_master_program" in low:
        return ("early_master_program", "Early BGS three-MCP master program")
    if "dynaremcp_bgs_real_test_phase_1" in low:
        return ("early_phase1_literature_intake", "Early Phase 1 literature intake")
    if "dynaremcp_bgs_real_test_phase_10" in low:
        return ("early_phase10_final_review", "Early Phase 10 final review and monograph assembly")
    if "dynaremcp_bgs_thesis_standard_governance" in low:
        return ("early_thesis_standard_governance", "Early thesis-standard governance")
    if "dynaremcp_bgs_thesis_grade_monograph" in low:
        return ("early_thesis_grade_monograph_plan", "Early thesis-grade monograph plan")
    if "humorous_bgs" in low:
        return ("humorous_retrospective", "Humorous BGS/AI-Postdoc retrospective")

    if row["d_number"]:
        return (row["d_number"].lower(), f"{row['d_number']} ungrouped BGS artifacts")

    if "bgs" in low or "boehl" in low or "quantitative" in low or "qe_bgs" in low:
        return ("misc_bgs_named_artifacts", "Miscellaneous BGS-named artifacts")

    return ("misc_dedicated_root_support", "Miscellaneous dedicated-root support")


def priority(key: str, count: int, likely: int) -> str:
    high_keys = {
        "early_master_program",
        "early_phase10_final_review",
        "early_thesis_standard_governance",
        "early_thesis_grade_monograph_plan",
        "snapshot08_benchmark",
        "d447_final_committee_report",
        "process_history_monograph",
    }
    if key in high_keys:
        return "high"
    if likely >= 5 or count >= 250:
        return "high"
    if likely >= 1 or count >= 40:
        return "medium"
    return "low"


def choose_representatives(rows: list[dict[str, str]], limit: int = 8) -> list[str]:
    def score(row: dict[str, str]) -> tuple[int, int, str]:
        canonical = row["canonical_candidate"]
        cls = row["artifact_class"]
        path = row["path"].lower()
        s = 0
        if canonical == "likely_canonical":
            s += 100
        elif canonical == "canonical_candidate":
            s += 70
        if cls in {"result_or_close", "reader_report_or_snapshot", "plan_or_runbook", "review"}:
            s += 30
        if any(term in path for term in ["master_program", "result", "close_record", "senior_pi", "readout", "final", "verdict", "report", "review"]):
            s += 20
        return (-s, int(row["size_bytes"] or "0"), row["path"])

    return [row["path"] for row in sorted(rows, key=score)[:limit]]


def main() -> None:
    rows = read_rows()
    grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
    titles: dict[str, str] = {}
    for row in rows:
        key, title = episode_key(row)
        grouped[key].append(row)
        titles[key] = title

    episodes: list[Episode] = []
    for idx, key in enumerate(sorted(grouped), start=1):
        group = grouped[key]
        roots = Counter(row["root"] for row in group)
        classes = Counter(row["artifact_class"] for row in group)
        dnums = Counter(row["d_number"] for row in group if row["d_number"])
        dates = Counter(row["date_hint"] for row in group if row["date_hint"])
        likely = sum(1 for row in group if row["canonical_candidate"] == "likely_canonical")
        canonical = sum(1 for row in group if row["canonical_candidate"] == "canonical_candidate")
        reps = choose_representatives(group)
        episodes.append(
            Episode(
                episode_id=f"E{idx:03d}",
                title=titles[key],
                grouping_key=key,
                artifact_count=len(group),
                likely_canonical_count=likely,
                canonical_candidate_count=canonical,
                roots="; ".join(f"{k}:{v}" for k, v in roots.most_common(4)),
                artifact_classes="; ".join(f"{k}:{v}" for k, v in classes.most_common(5)),
                d_numbers="; ".join(f"{k}:{v}" for k, v in dnums.most_common(5)),
                date_hints="; ".join(f"{k}:{v}" for k, v in dates.most_common(5)),
                representative_paths=" | ".join(reps),
                next_phase_priority=priority(key, len(group), likely),
            )
        )

    out = OUT_DIR / "episode_candidate_map.tsv"
    with out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(Episode.__dataclass_fields__), delimiter="\t")
        writer.writeheader()
        for ep in episodes:
            writer.writerow(ep.__dict__)

    high = [ep for ep in episodes if ep.next_phase_priority == "high"]
    medium = [ep for ep in episodes if ep.next_phase_priority == "medium"]
    low = [ep for ep in episodes if ep.next_phase_priority == "low"]
    largest = sorted(episodes, key=lambda ep: ep.artifact_count, reverse=True)[:25]

    lines = [
        "# BGS Process-History Episode Map",
        "",
        "Date: 2026-07-07",
        "",
        "## Verdict",
        "",
        "```text",
        "PHASE2_EPISODE_CANDIDATE_MAP_GENERATED_NOT_ACCEPTED_DOSSIERS",
        "```",
        "",
        "This map is a clustering aid. It does not claim the episodes have been read or accepted.",
        "",
        "## Totals",
        "",
        f"- Candidate episodes: {len(episodes)}",
        f"- High-priority episodes: {len(high)}",
        f"- Medium-priority episodes: {len(medium)}",
        f"- Low-priority episodes: {len(low)}",
        "",
        "## Largest Episodes",
        "",
    ]
    for ep in largest:
        lines.append(f"- `{ep.episode_id}` {ep.title}: {ep.artifact_count} artifacts, priority `{ep.next_phase_priority}`")
    lines.extend(["", "## High-Priority Episode Candidates", ""])
    for ep in high:
        lines.append(f"### {ep.episode_id}: {ep.title}")
        lines.append("")
        lines.append(f"- Grouping key: `{ep.grouping_key}`")
        lines.append(f"- Artifacts: {ep.artifact_count}")
        lines.append(f"- Likely canonical: {ep.likely_canonical_count}")
        lines.append(f"- Classes: {ep.artifact_classes}")
        lines.append(f"- Representative paths: {ep.representative_paths}")
        lines.append("")
    lines.extend([
        "## Phase 3 Instruction",
        "",
        "Phase 3 should read representative paths from high-priority episodes first, then decide whether to merge, split, accept, or defer each episode before any monograph rewrite.",
        "",
        "## Nonclaims",
        "",
        "This map does not claim final historical interpretation, full reading, monograph readiness, BGS scientific truth, or product readiness.",
        "",
    ])
    (OUT_DIR / "episode_map.md").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
