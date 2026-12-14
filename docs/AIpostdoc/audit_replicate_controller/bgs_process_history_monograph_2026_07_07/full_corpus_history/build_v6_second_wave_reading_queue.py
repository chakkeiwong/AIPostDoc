#!/usr/bin/env python3
"""Build a second-wave reading queue for V6 process-history expansion.

The queue excludes Phase 11 read paths and targets under-covered high-value
strata identified by the Phase 10 audit. It is a reading queue, not a proof of
total corpus absorption.
"""

from __future__ import annotations

import csv
from collections import Counter, defaultdict
from pathlib import Path


BASE = Path(__file__).resolve().parent
INVENTORY = BASE / "bgs_artifact_inventory.tsv"
PHASE11_STATUS = BASE / "deep_reading_status.tsv"
QUEUE = BASE / "v6_second_wave_reading_queue.tsv"
SUMMARY = BASE / "v6_second_wave_queue_summary.md"


MACRO_DEFS = [
    ("M13", "Source-led foundation, equation, and candidate-tree lane", 80),
    ("M01", "Active liquidity, QE, and CBL model-design lane", 70),
    ("M09", "Posterior, sampler, prior, and ridge-debugging lane", 70),
    ("M02", "Appendix I-L same-object and best-reconstruction lane", 65),
    ("M04", "Dynare bridge and same-surface likelihood lane", 45),
    ("M08", "OBC and lower-bound exactness/approximation lane", 35),
    ("M06", "Final report assembly and committee-submission lane", 25),
    ("UNMAPPED", "Unmapped or early support corpus", 30),
    ("M03", "D447 final committee report and final audit", 12),
    ("M05", "Early governance, monograph standard, and reader discovery", 12),
    ("M11", "Published figures, tables, and counterfactual replay", 12),
    ("M14", "Synthetic data recovery and validation", 12),
    ("M15", "Trial 1 candidate mods and tool lessons", 10),
    ("M17", "Trial 1 reports, reviews, and process logs", 12),
    ("M18", "Trial 1 research dossiers and proposition packets", 8),
    ("M20", "pydsge/YAML runtime compatibility and setup", 12),
]


CLASS_QUOTAS = {
    "M13": {
        "document": 22,
        "plan_or_runbook": 18,
        "ledger_or_inventory": 10,
        "code_or_model": 8,
        "candidate_or_node": 8,
        "reader_report_or_snapshot": 4,
        "data_or_runtime_output": 3,
        "review": 3,
    },
    "M01": {
        "candidate_or_node": 18,
        "result_or_close": 14,
        "code_or_model": 12,
        "data_or_runtime_output": 8,
        "document": 8,
        "ledger_or_inventory": 6,
        "plan_or_runbook": 4,
    },
    "M09": {
        "candidate_or_node": 16,
        "result_or_close": 14,
        "data_or_runtime_output": 12,
        "code_or_model": 10,
        "document": 8,
        "ledger_or_inventory": 6,
        "plan_or_runbook": 4,
    },
    "M02": {
        "candidate_or_node": 18,
        "result_or_close": 14,
        "data_or_runtime_output": 10,
        "ledger_or_inventory": 8,
        "code_or_model": 7,
        "plan_or_runbook": 5,
        "document": 3,
    },
    "M04": {
        "code_or_model": 18,
        "plan_or_runbook": 10,
        "result_or_close": 5,
        "data_or_runtime_output": 5,
        "document": 3,
        "ledger_or_inventory": 2,
    },
    "M08": {
        "document": 8,
        "candidate_or_node": 6,
        "code_or_model": 6,
        "plan_or_runbook": 8,
        "result_or_close": 4,
        "data_or_runtime_output": 3,
    },
    "UNMAPPED": {
        "review": 10,
        "plan_or_runbook": 8,
        "candidate_or_node": 6,
        "document": 4,
        "result_or_close": 2,
    },
}


TECH_EXTENSIONS = {".mat", ".npz", ".h5", ".nbc", ".nbi", ".pyc", ".png", ".pdf"}


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, str]], fields: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def infer_macro(path: str, artifact_class: str, d_number: str) -> tuple[str, str]:
    p = path.lower()
    if "fulllifecasestudy" in p or "fullreallifecasestudy" in p:
        return "UNMAPPED", "Unmapped or early support corpus"
    if "finalbgs" in p or "d447" in p or "d446" in p:
        return "M03", "D447 final committee report and final audit"
    if any(x in p for x in ["appendix_i", "appendix_j", "appendix_k", "appendix_l", "appendix_ijk", "appendix_i_l"]):
        return "M02", "Appendix I-L same-object and best-reconstruction lane"
    if any(x in p for x in ["lamb_cbl", "lambda_cbl", "cbl", "liquidity", "qe"]):
        return "M01", "Active liquidity, QE, and CBL model-design lane"
    if any(x in p for x in ["posterior", "sampler", "mcmc", "ridge", "prior", "hessian", "mode"]):
        return "M09", "Posterior, sampler, prior, and ridge-debugging lane"
    if any(x in p for x in ["dynare", "same_surface", "matching", "likelihood", "parity"]):
        return "M04", "Dynare bridge and same-surface likelihood lane"
    if any(x in p for x in ["obc", "occbin", "lower_bound", "mask", "binding"]):
        return "M08", "OBC and lower-bound exactness/approximation lane"
    if any(x in p for x in ["final_report", "committee", "submission", "readout"]):
        return "M06", "Final report assembly and committee-submission lane"
    if any(x in p for x in ["monograph", "reader", "governance", "stopguard", "mcts"]):
        return "M05", "Early governance, monograph standard, and reader discovery"
    if any(x in p for x in ["figure", "table", "counterfactual", "published"]):
        return "M11", "Published figures, tables, and counterfactual replay"
    if "synthetic" in p or "synth" in p:
        return "M14", "Synthetic data recovery and validation"
    if any(x in p for x in ["trial1", "trial_1", "candidate_mod", "tool_lessons"]):
        return "M15", "Trial 1 candidate mods and tool lessons"
    if any(x in p for x in ["report", "review", "process_log"]):
        return "M17", "Trial 1 reports, reviews, and process logs"
    if any(x in p for x in ["research_dossier", "proposition", "packet"]):
        return "M18", "Trial 1 research dossiers and proposition packets"
    if any(x in p for x in ["pydsge", "yaml", "setup", "compatibility", "shim"]):
        return "M20", "pydsge/YAML runtime compatibility and setup"
    if any(x in p for x in ["foundation", "source", "equation", "derivation", "candidate_tree", "finite_family"]):
        return "M13", "Source-led foundation, equation, and candidate-tree lane"
    if artifact_class in {"code_or_model", "candidate_or_node", "document"}:
        return "M13", "Source-led foundation, equation, and candidate-tree lane"
    return "UNMAPPED", "Unmapped or early support corpus"


def score_row(row: dict[str, str]) -> tuple[int, str]:
    path = row["path"]
    artifact_class = row["artifact_class"]
    canonical = row["canonical_candidate"]
    ext = row["extension"]
    size = int(row["size_bytes"] or "0")
    score = 0
    if canonical == "canonical_candidate":
        score += 100
    elif canonical == "likely_canonical":
        score += 80
    elif canonical == "supporting_witness":
        score += 45
    else:
        score += 10
    score += {
        "document": 45,
        "result_or_close": 42,
        "candidate_or_node": 40,
        "review": 36,
        "plan_or_runbook": 32,
        "code_or_model": 30,
        "ledger_or_inventory": 24,
        "reader_report_or_snapshot": 44,
        "data_or_runtime_output": 18,
    }.get(artifact_class, 8)
    if ext in {".tex", ".md", ".mod", ".yaml", ".py", ".tsv", ".csv", ".txt", ".log"}:
        score += 20
    if ext in TECH_EXTENSIONS:
        score -= 18
    if size > 2_000_000 and ext not in {".pdf"}:
        score -= 15
    lower = path.lower()
    for word in [
        "final",
        "result",
        "close",
        "audit",
        "review",
        "report",
        "candidate",
        "derivation",
        "source",
        "matching",
        "posterior",
        "appendix",
        "obc",
        "cbl",
        "dynare",
    ]:
        if word in lower:
            score += 4
    return score, "metadata_only_planned" if ext in TECH_EXTENSIONS else "direct_read_planned"


def main() -> None:
    inventory = read_tsv(INVENTORY)
    phase11 = read_tsv(PHASE11_STATUS)
    read_paths = {row["path"] for row in phase11}

    macro_targets = {macro: (title, limit) for macro, title, limit in MACRO_DEFS}
    by_macro: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in inventory:
        if row["path"] in read_paths:
            continue
        macro_id, macro_title = infer_macro(row["path"], row["artifact_class"], row["d_number"])
        if macro_id not in macro_targets:
            continue
        score, planned_mode = score_row(row)
        if (
            score < 62
            and row["canonical_candidate"] == "derivative_or_support"
            and row["artifact_class"] not in {
                "code_or_model",
                "data_or_runtime_output",
                "ledger_or_inventory",
            }
        ):
            continue
        out = {
            "macro_id": macro_id,
            "macro_title": macro_title,
            "path": row["path"],
            "artifact_class": row["artifact_class"],
            "canonical_candidate": row["canonical_candidate"],
            "extension": row["extension"],
            "size_bytes": row["size_bytes"],
            "d_number": row["d_number"],
            "date_hint": row["date_hint"],
            "selection_score": str(score),
            "planned_read_mode": planned_mode,
            "read_reason": "",
        }
        if macro_id in {"M13", "M01", "M09", "M02", "M04", "M08"}:
            out["read_reason"] = "undercovered_high_value_stratum"
        elif macro_id == "UNMAPPED":
            out["read_reason"] = "unmapped_support_or_early_history"
        else:
            out["read_reason"] = "scene_level_gap_support"
        by_macro[macro_id].append(out)

    selected: list[dict[str, str]] = []
    for macro_id, title, limit in MACRO_DEFS:
        rows = by_macro.get(macro_id, [])
        rows.sort(
            key=lambda r: (
                -int(r["selection_score"]),
                r["artifact_class"],
                r["d_number"],
                r["path"],
            )
        )
        macro_selected: list[dict[str, str]] = []
        selected_paths: set[str] = set()

        class_quotas = CLASS_QUOTAS.get(macro_id)
        if class_quotas:
            for artifact_class, class_limit in class_quotas.items():
                candidates = [row for row in rows if row["artifact_class"] == artifact_class]
                for row in candidates[:class_limit]:
                    if row["path"] in selected_paths:
                        continue
                    macro_selected.append(row)
                    selected_paths.add(row["path"])

        for row in rows:
            if len(macro_selected) >= limit:
                break
            if row["path"] in selected_paths:
                continue
            macro_selected.append(row)
            selected_paths.add(row["path"])

        macro_selected.sort(
            key=lambda r: (
                -int(r["selection_score"]),
                r["artifact_class"],
                r["d_number"],
                r["path"],
            )
        )
        for rank, row in enumerate(macro_selected, start=1):
            row = dict(row)
            row["queue_rank_within_macro"] = str(rank)
            selected.append(row)

    fields = [
        "macro_id",
        "macro_title",
        "queue_rank_within_macro",
        "path",
        "artifact_class",
        "canonical_candidate",
        "extension",
        "size_bytes",
        "d_number",
        "date_hint",
        "selection_score",
        "planned_read_mode",
        "read_reason",
    ]
    write_tsv(QUEUE, selected, fields)

    macro_counts = Counter(row["macro_id"] for row in selected)
    class_counts = Counter(row["artifact_class"] for row in selected)
    canonical_counts = Counter(row["canonical_candidate"] for row in selected)
    mode_counts = Counter(row["planned_read_mode"] for row in selected)
    d_counts = Counter(row["d_number"] or "[missing]" for row in selected)
    ext_counts = Counter(row["extension"] or "[none]" for row in selected)

    lines = [
        "# V6 Second-Wave Reading Queue Summary",
        "",
        "Date: 2026-07-07",
        "",
        "## Verdict",
        "",
        "```text",
        "PHASE15_SECOND_WAVE_QUEUE_BUILT_READY_FOR_DIRECT_READING",
        "```",
        "",
        "This queue targets high-value unread artifacts after the Phase 11",
        "256-row queue. It is not a claim of total corpus absorption.",
        "",
        f"- Queue rows: {len(selected)}",
        f"- Macro buckets: {len(macro_counts)}",
        f"- Artifact classes: {len(class_counts)}",
        f"- Previously read Phase 11 paths excluded: {len(read_paths)}",
        "",
        "## Macro Counts",
        "",
    ]
    for key, val in macro_counts.most_common():
        title = next((title for macro, title, _ in MACRO_DEFS if macro == key), key)
        lines.append(f"- `{key}` {title}: {val}")
    lines.extend(["", "## Artifact Class Counts", ""])
    for key, val in class_counts.most_common():
        lines.append(f"- `{key}`: {val}")
    lines.extend(["", "## Canonical Candidate Counts", ""])
    for key, val in canonical_counts.most_common():
        lines.append(f"- `{key}`: {val}")
    lines.extend(["", "## Planned Read Mode Counts", ""])
    for key, val in mode_counts.most_common():
        lines.append(f"- `{key}`: {val}")
    lines.extend(["", "## Top D-Number Hints", ""])
    for key, val in d_counts.most_common(20):
        lines.append(f"- `{key}`: {val}")
    lines.extend(["", "## Top Extensions", ""])
    for key, val in ext_counts.most_common(20):
        lines.append(f"- `{key}`: {val}")
    lines.extend([
        "",
        "## Nonclaims",
        "",
        "- This queue does not claim all 37,269 files were read.",
        "- This queue does not certify V6 readiness.",
        "- Technical/binary artifacts require metadata-only or parser-backed handling.",
        "- V6 prose remains blocked until Phase 16 reading and Phase 17 scene dossiers.",
        "",
    ])
    SUMMARY.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
