#!/usr/bin/env python3
"""Group candidate episodes into monograph-scale macro episodes."""

from __future__ import annotations

import csv
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path


OUT_DIR = Path(__file__).resolve().parent
EPISODES = OUT_DIR / "episode_candidate_map.tsv"


@dataclass
class MacroEpisode:
    macro_id: str
    title: str
    candidate_episode_count: int
    artifact_count: int
    high_priority_count: int
    likely_canonical_count: int
    representative_episode_ids: str
    representative_paths: str
    dossier_priority: str


def read_rows() -> list[dict[str, str]]:
    with EPISODES.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def macro_title(row: dict[str, str]) -> str:
    key = row["grouping_key"].lower()
    title = row["title"].lower()

    if key.startswith("full_case_study_00"):
        return "Trial 1 source and durable evidence fixture"
    if key.startswith("full_case_study_02"):
        return "Trial 1 phase plans and governance"
    if key.startswith("full_case_study_03") or key.startswith("full_case_study_04"):
        return "Trial 1 research dossiers and proposition packets"
    if key.startswith("full_case_study_05") or key.startswith("full_case_study_06"):
        return "Trial 1 candidate mods and tool lessons"
    if key.startswith("full_case_study_07") or key.startswith("full_case_study_08") or key.startswith("full_case_study_09") or key.startswith("full_case_study_10") or key.startswith("full_case_study_11"):
        return "Trial 1 reports, reviews, and process logs"
    if "early_" in key or "humorous" in key:
        return "Early governance, monograph standard, and reader-discovery lessons"
    if "snapshot08" in key:
        return "Snapshot08 foundation-first benchmark"
    if "final_committee" in key or "d447" in key:
        return "D447 final committee report and final audit"
    if "process_history" in key:
        return "Process-history monograph repair lane"

    if any(s in title for s in ["occbin", "obc", "mask", "binding", "lower", "policy binding"]):
        return "OBC and lower-bound exactness/approximation lane"
    if any(s in title for s in ["appendix i", "appendix_j", "appendix j", "appendix_k", "appendix k", "appendix_l", "appendix l", "i_l", "appendix"]):
        return "Appendix I-L same-object and best-reconstruction lane"
    if any(s in title for s in ["synthetic", "known truth", "measurement", "covariance parity", "recovery"]):
        return "Synthetic-data and recovery-validation lane"
    if any(s in title for s in ["posterior", "sampler", "mcmc", "mode", "covariance", "ridge", "dime", "prior"]):
        return "Posterior, sampler, prior, and ridge-debugging lane"
    if any(s in title for s in ["pydsge", "yaml", "compatibility", "runtime", "import", "parse", "setup"]):
        return "pydsge/YAML runtime compatibility and setup lane"
    if any(s in title for s in ["dynare", "same surface", "bridge", "likelihood", "clean objective"]):
        return "Dynare bridge and same-surface likelihood lane"
    if any(s in title for s in ["active", "lambda", "cbl", "liquidity", "lamb", "qe root", "qe"]):
        return "Active liquidity, QE, and CBL model-design lane"
    if any(s in title for s in ["source", "baseline", "foundation", "derivation", "appendix c", "line68", "eq8", "l64", "l68"]):
        return "Source-led foundation, equation, and candidate-tree lane"
    if any(s in title for s in ["figure", "table", "published", "counterfactual", "decomposition", "graph"]):
        return "Published figures, tables, and counterfactual replay lane"
    if any(s in title for s in ["final", "committee", "report", "submission", "readout", "proper submission"]):
        return "Final report assembly and committee-submission lane"

    return "Miscellaneous or support episodes requiring triage"


def main() -> None:
    rows = read_rows()
    grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        grouped[macro_title(row)].append(row)

    macros: list[MacroEpisode] = []
    for idx, title in enumerate(sorted(grouped), start=1):
        group = grouped[title]
        artifacts = sum(int(row["artifact_count"]) for row in group)
        high = sum(1 for row in group if row["next_phase_priority"] == "high")
        likely = sum(int(row["likely_canonical_count"]) for row in group)
        reps = sorted(group, key=lambda row: (row["next_phase_priority"] != "high", -int(row["artifact_count"])))[:8]
        priority = "high" if high or artifacts >= 1000 else "medium" if artifacts >= 100 else "low"
        macros.append(
            MacroEpisode(
                macro_id=f"M{idx:02d}",
                title=title,
                candidate_episode_count=len(group),
                artifact_count=artifacts,
                high_priority_count=high,
                likely_canonical_count=likely,
                representative_episode_ids="; ".join(row["episode_id"] for row in reps),
                representative_paths=" | ".join(row["representative_paths"].split(" | ")[0] for row in reps if row["representative_paths"]),
                dossier_priority=priority,
            )
        )

    out = OUT_DIR / "macro_episode_map.tsv"
    with out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(MacroEpisode.__dataclass_fields__), delimiter="\t")
        writer.writeheader()
        for macro in macros:
            writer.writerow(macro.__dict__)

    lines = [
        "# BGS Process-History Macro Episode Map",
        "",
        "Date: 2026-07-07",
        "",
        "## Verdict",
        "",
        "```text",
        "PHASE2_MACRO_EPISODE_MAP_GENERATED_FOR_TRACTABLE_DOSSIER_READING",
        "```",
        "",
        "The first-pass candidate map has 969 rows. This macro map groups those rows into monograph-scale story lanes. It is still a clustering aid, not accepted historical interpretation.",
        "",
        "## Macro Episodes",
        "",
    ]
    for macro in sorted(macros, key=lambda item: item.artifact_count, reverse=True):
        lines.append(f"### {macro.macro_id}: {macro.title}")
        lines.append("")
        lines.append(f"- Candidate episodes: {macro.candidate_episode_count}")
        lines.append(f"- Artifacts: {macro.artifact_count}")
        lines.append(f"- High-priority candidate episodes: {macro.high_priority_count}")
        lines.append(f"- Likely canonical artifacts: {macro.likely_canonical_count}")
        lines.append(f"- Dossier priority: `{macro.dossier_priority}`")
        lines.append(f"- Representative episodes: {macro.representative_episode_ids}")
        lines.append(f"- Representative paths: {macro.representative_paths}")
        lines.append("")
    lines.extend([
        "## Phase 3 Instruction",
        "",
        "Use macro episodes as the dossier scaffold. Phase 3 should select canonical artifacts inside each macro episode before any narrative rewrite.",
        "",
        "## Nonclaims",
        "",
        "This macro map does not claim full reading, accepted episode interpretation, final monograph readiness, BGS scientific truth, or product readiness.",
        "",
    ])
    (OUT_DIR / "macro_episode_map.md").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
