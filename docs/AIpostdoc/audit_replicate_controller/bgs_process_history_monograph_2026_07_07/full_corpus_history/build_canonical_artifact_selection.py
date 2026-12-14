#!/usr/bin/env python3
"""Select first-pass canonical artifacts for BGS process-history macro episodes."""

from __future__ import annotations

import csv
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path


OUT_DIR = Path(__file__).resolve().parent
INV = OUT_DIR / "bgs_artifact_inventory.tsv"
MACRO = OUT_DIR / "macro_episode_map.tsv"


@dataclass
class Selection:
    macro_id: str
    macro_title: str
    selection_rank: int
    path: str
    artifact_class: str
    canonical_candidate: str
    selection_reason: str
    read_priority: str


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def infer_macro(path: str, macro_rows: list[dict[str, str]]) -> tuple[str, str]:
    # Use representative episode title matching via a simplified copy of macro assignment.
    low = path.lower()
    for row in macro_rows:
        reps = row["representative_paths"].split(" | ") if row["representative_paths"] else []
        if path in reps:
            return row["macro_id"], row["title"]
    if "fullreallifecasestudy/00_sources" in low:
        return macro_id(macro_rows, "Trial 1 source and durable evidence fixture")
    if "fullreallifecasestudy/02_phase_plans" in low:
        return macro_id(macro_rows, "Trial 1 phase plans and governance")
    if "fullreallifecasestudy/03_research_dossiers" in low or "fullreallifecasestudy/04_proposition_packets" in low:
        return macro_id(macro_rows, "Trial 1 research dossiers and proposition packets")
    if "fullreallifecasestudy/05_candidate_mods" in low or "fullreallifecasestudy/06_tool_design_lessons" in low:
        return macro_id(macro_rows, "Trial 1 candidate mods and tool lessons")
    if "fullreallifecasestudy/" in low:
        return macro_id(macro_rows, "Trial 1 reports, reviews, and process logs")
    if "snapshot08" in low:
        return macro_id(macro_rows, "Snapshot08 foundation-first benchmark")
    if "finalbgs" in low or "d447" in low:
        return macro_id(macro_rows, "D447 final committee report and final audit")
    if "process_history" in low:
        return macro_id(macro_rows, "Process-history monograph repair lane")
    if "appendix" in low or "_i_l" in low:
        return macro_id(macro_rows, "Appendix I-L same-object and best-reconstruction lane")
    if "occbin" in low or "obc" in low or "mask" in low or "binding" in low:
        return macro_id(macro_rows, "OBC and lower-bound exactness/approximation lane")
    if "synthetic" in low or "known_truth" in low or "recovery" in low:
        return macro_id(macro_rows, "Synthetic-data and recovery-validation lane")
    if "posterior" in low or "sampler" in low or "mcmc" in low or "mode" in low or "ridge" in low or "prior" in low:
        return macro_id(macro_rows, "Posterior, sampler, prior, and ridge-debugging lane")
    if "pydsge" in low or "yaml" in low or "runtime" in low or "setup" in low:
        return macro_id(macro_rows, "pydsge/YAML runtime compatibility and setup lane")
    if "dynare" in low or "same_surface" in low or "same-surface" in low or "likelihood" in low:
        return macro_id(macro_rows, "Dynare bridge and same-surface likelihood lane")
    if "cbl" in low or "lambda" in low or "lamb" in low or "liquidity" in low or "qe" in low:
        return macro_id(macro_rows, "Active liquidity, QE, and CBL model-design lane")
    if "source" in low or "foundation" in low or "derivation" in low or "l64" in low or "l68" in low or "eq8" in low:
        return macro_id(macro_rows, "Source-led foundation, equation, and candidate-tree lane")
    if "figure" in low or "table" in low or "published" in low or "counterfactual" in low:
        return macro_id(macro_rows, "Published figures, tables, and counterfactual replay lane")
    if "final" in low or "committee" in low or "report" in low or "submission" in low:
        return macro_id(macro_rows, "Final report assembly and committee-submission lane")
    if "dynaremcp_bgs" in low or "humorous_bgs" in low:
        return macro_id(macro_rows, "Early governance, monograph standard, and reader-discovery lessons")
    return macro_id(macro_rows, "Miscellaneous or support episodes requiring triage")


def macro_id(rows: list[dict[str, str]], title: str) -> tuple[str, str]:
    for row in rows:
        if row["title"] == title:
            return row["macro_id"], row["title"]
    return "M??", title


def score(row: dict[str, str]) -> tuple[int, int, str]:
    path = row["path"].lower()
    cls = row["artifact_class"]
    canonical = row["canonical_candidate"]
    s = 0
    if canonical == "likely_canonical":
        s += 100
    elif canonical == "canonical_candidate":
        s += 70
    if cls == "result_or_close":
        s += 60
    elif cls == "reader_report_or_snapshot":
        s += 55
    elif cls == "plan_or_runbook":
        s += 45
    elif cls == "review":
        s += 40
    elif cls == "ledger_or_inventory":
        s += 25
    elif cls == "code_or_model":
        s += 10
    terms = {
        "senior_pi_readout": 35,
        "close_record": 35,
        "phase_result": 30,
        "result": 20,
        "final": 20,
        "master_program": 20,
        "review": 15,
        "report": 15,
        "verdict": 15,
        "summary": 10,
        "readout": 10,
    }
    for term, weight in terms.items():
        if term in path:
            s += weight
    # Penalize build byproducts unless they are all we have.
    if row["extension"] in {".aux", ".fls", ".fdb_latexmk", ".out", ".log", ".pyc"}:
        s -= 40
    return (-s, int(row["size_bytes"] or "0"), row["path"])


def reason(row: dict[str, str]) -> str:
    cls = row["artifact_class"]
    path = row["path"].lower()
    if "senior_pi_readout" in path:
        return "senior PI readout anchor"
    if "close_record" in path:
        return "phase close record anchor"
    if "phase_result" in path or path.endswith("_result.md"):
        return "phase result anchor"
    if "master_program" in path or "plan" in path:
        return "governing plan anchor"
    if "review" in path:
        return "review evidence anchor"
    if "report" in path or "monograph" in path:
        return "reader-facing report anchor"
    if cls == "ledger_or_inventory":
        return "ledger/inventory evidence anchor"
    if cls == "code_or_model":
        return "code/model witness anchor"
    return "heuristic canonical-support anchor"


def main() -> None:
    rows = read_tsv(INV)
    macros = read_tsv(MACRO)
    grouped: dict[tuple[str, str], list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        mid, title = infer_macro(row["path"], macros)
        grouped[(mid, title)].append(row)

    selections: list[Selection] = []
    for mid, title in sorted(grouped):
        group = sorted(grouped[(mid, title)], key=score)
        selected = group[:12]
        # Ensure at least one code/model witness if available for implementation lanes.
        if any(term in title.lower() for term in ["pydsge", "dynare", "code", "candidate", "source-led", "active liquidity"]):
            code_rows = [row for row in group if row["artifact_class"] == "code_or_model"]
            for row in code_rows[:2]:
                if row not in selected:
                    selected.append(row)
        for rank, row in enumerate(selected, start=1):
            selections.append(
                Selection(
                    macro_id=mid,
                    macro_title=title,
                    selection_rank=rank,
                    path=row["path"],
                    artifact_class=row["artifact_class"],
                    canonical_candidate=row["canonical_candidate"],
                    selection_reason=reason(row),
                    read_priority="batch1" if rank <= 5 else "batch2",
                )
            )

    out = OUT_DIR / "canonical_artifact_selection.tsv"
    with out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(Selection.__dataclass_fields__), delimiter="\t")
        writer.writeheader()
        for selection in selections:
            writer.writerow(selection.__dict__)

    by_macro = defaultdict(list)
    for selection in selections:
        by_macro[(selection.macro_id, selection.macro_title)].append(selection)

    class_counts = Counter(sel.artifact_class for sel in selections)
    lines = [
        "# BGS Process-History Canonical Artifact Selection Audit",
        "",
        "Date: 2026-07-07",
        "",
        "## Verdict",
        "",
        "```text",
        "PHASE3_FIRST_PASS_CANONICAL_SELECTION_GENERATED_NOT_YET_READ",
        "```",
        "",
        "This is a reading queue, not an accepted interpretation. Phase 4 must read these artifacts before writing episode dossiers.",
        "",
        "## Totals",
        "",
        f"- Selected artifacts: {len(selections)}",
        f"- Macro episodes covered: {len(by_macro)}",
        "",
        "## Selected Artifact Classes",
        "",
    ]
    for cls, count in class_counts.most_common():
        lines.append(f"- `{cls}`: {count}")
    lines.extend(["", "## Macro Coverage", ""])
    for (mid, title), sels in sorted(by_macro.items()):
        classes = Counter(sel.artifact_class for sel in sels)
        lines.append(f"### {mid}: {title}")
        lines.append("")
        lines.append(f"- Selected artifacts: {len(sels)}")
        lines.append(f"- Class mix: {'; '.join(f'{k}:{v}' for k, v in classes.most_common())}")
        if "Miscellaneous" in title:
            lines.append("- Triage flag: split or demote this lane during dossier reading.")
        lines.append("- First five paths:")
        for sel in sels[:5]:
            lines.append(f"  - `{sel.path}` ({sel.selection_reason})")
        lines.append("")
    lines.extend([
        "## Required Phase 4 Behavior",
        "",
        "- Read batch1 selected artifacts first.",
        "- Write macro-episode dossiers only after reading selected anchors.",
        "- Split, merge, or defer the miscellaneous/support lane based on actual reads.",
        "- Do not write final monograph prose from this selection table alone.",
        "",
        "## Nonclaims",
        "",
        "This selection does not claim full historical absorption, accepted episode interpretation, monograph readiness, BGS scientific truth, or product readiness.",
        "",
    ])
    (OUT_DIR / "canonical_artifact_selection_audit.md").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
