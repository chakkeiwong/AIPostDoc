#!/usr/bin/env python3
"""Build the D22 branch evidence and candidate decision board."""

from __future__ import annotations

import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FOUNDATION = ROOT.parent

OUT = ROOT / "run"

D19 = FOUNDATION / "bgs_d19_all_eight_occbin_interaction_ladder_l64_hotspot_2026_06_18" / "run" / "path_signature_summary.tsv"
D20 = FOUNDATION / "bgs_d20_eq8_targeted_investment_shock_discriminator_2026_06_18" / "run" / "eq8_pair_delta_summary.tsv"
D21_PATHS = FOUNDATION / "bgs_d21_targeted_lambdak_qe_cbl_mechanism_diagnostic_2026_06_18" / "run" / "path_signature_summary.tsv"
D21_BRANCH = FOUNDATION / "bgs_d21_targeted_lambdak_qe_cbl_mechanism_diagnostic_2026_06_18" / "run" / "branch_delta_summary.tsv"

CANDIDATES = [
    ("cand_l64a_l68a_eq8a", "planning-leading", "source-favored L64-A / L68-A / EQ8-A"),
    ("cand_l64a_l68a_eq8b", "EQ8 comparator", "EQ8-B SW/Pfeifer no-factor comparator"),
    ("cand_l64a_l68b_eq8a", "L68 comparator", "L68-B YAML-total asset-base comparator"),
    ("cand_l64a_l68b_eq8b", "combined comparator", "L68-B plus EQ8-B comparator"),
    ("cand_l64b_l68a_eq8a", "L64 stress comparator", "printed-source L64-B stress branch"),
    ("cand_l64b_l68a_eq8b", "combined comparator", "L64-B plus EQ8-B comparator"),
    ("cand_l64b_l68b_eq8a", "combined comparator", "L64-B plus L68-B comparator"),
    ("cand_l64b_l68b_eq8b", "all-comparator survivor", "L64-B / L68-B / EQ8-B stress corner"),
]


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def f(row: dict[str, str], key: str) -> float:
    value = row.get(key, "NA")
    if value in {"", "NA"}:
        return 0.0
    return float(value)


def branch_tuple(candidate: str) -> tuple[str, str, str]:
    parts = candidate.split("_")
    return (
        parts[1].removeprefix("l64"),
        parts[2].removeprefix("l68"),
        parts[3].removeprefix("eq8"),
    )


def max_abs(rows: list[dict[str, str]], key: str) -> float:
    if not rows:
        return 0.0
    return max(abs(f(row, key)) for row in rows)


def fmt(value: float) -> str:
    return f"{value:.12g}"


def main() -> None:
    for path in [D19, D20, D21_PATHS, D21_BRANCH]:
        if not path.exists():
            raise SystemExit(f"missing required input: {path}")

    d19 = read_tsv(D19)
    d20 = read_tsv(D20)
    d21_paths = read_tsv(D21_PATHS)
    d21_branch = read_tsv(D21_BRANCH)

    if len(d19) != 16:
        raise SystemExit(f"D19 path table row mismatch: {len(d19)}")
    if len(d20) != 8:
        raise SystemExit(f"D20 EQ8 pair table row mismatch: {len(d20)}")
    if len(d21_paths) != 64:
        raise SystemExit(f"D21 path table row mismatch: {len(d21_paths)}")
    if any(row.get("effective_dynare_exit") != "0" for row in d21_paths):
        raise SystemExit("D21 contains nonzero effective Dynare exit")

    branch_rows = []
    d19_l64_delta = []
    for shock in sorted({row["shock_label"] for row in d19}):
        a_rows = [row for row in d19 if row["shock_label"] == shock and row["l64"] == "a"]
        b_rows = [row for row in d19 if row["shock_label"] == shock and row["l64"] == "b"]
        d19_l64_delta.append(
            sum(f(row, "mu_per_abs_shock") for row in b_rows) / len(b_rows)
            - sum(f(row, "mu_per_abs_shock") for row in a_rows) / len(a_rows)
        )

    def d21_branch_max(branch: str, mechanism: str, key: str) -> float:
        return max_abs(
            [row for row in d21_branch if row["branch"] == branch and row["mechanism"] == mechanism],
            key,
        )

    branch_rows.extend(
        [
            {
                "branch": "L64-A",
                "source_status": "planning-leading source/code-witness branch",
                "runtime_status": "baseline side of largest D19 monetary financial hotspot",
                "main_diagnostic": "D19 L64-B minus L64-A mean mu/abs(shock) delta max",
                "diagnostic_value": fmt(max(abs(x) for x in d19_l64_delta)),
                "decision": "keep as planning-leading branch",
                "nonclaim": "not branch truth",
            },
            {
                "branch": "L64-B",
                "source_status": "printed-source stress branch",
                "runtime_status": "large financial/intermediary stress signature",
                "main_diagnostic": "D21 max L64 financial delta across mechanism shocks",
                "diagnostic_value": fmt(max(d21_branch_max("l64", m, "financial_max_delta") for m in ["lambda_k", "qe_bond", "qe_capital", "cbl"])),
                "decision": "retain as mandatory stress comparator for next OBC ladder",
                "nonclaim": "runtime hotspot is not proof of correctness",
            },
            {
                "branch": "L64-C",
                "source_status": "C.75 identity/timing source boundary",
                "runtime_status": "not executable as a finite candidate",
                "main_diagnostic": "no precise authored equation",
                "diagnostic_value": "NA",
                "decision": "retain as source-boundary blocker, not .mod candidate",
                "nonclaim": "not pruned",
            },
            {
                "branch": "L68-A",
                "source_status": "source-favored bank-held asset-base branch",
                "runtime_status": "baseline side of D21 L68 mechanism deltas",
                "main_diagnostic": "D21 max L68 financial delta across mechanism shocks",
                "diagnostic_value": fmt(max(d21_branch_max("l68", m, "financial_max_delta") for m in ["lambda_k", "qe_bond", "qe_capital", "cbl"])),
                "decision": "keep as planning-leading branch",
                "nonclaim": "not branch truth",
            },
            {
                "branch": "L68-B",
                "source_status": "YAML-total asset-base comparator",
                "runtime_status": "material QE-bond/QE-capital financial comparator",
                "main_diagnostic": "D21 max L68 mu_p1 delta across mechanism shocks",
                "diagnostic_value": fmt(max(d21_branch_max("l68", m, "mu_p1_delta") for m in ["lambda_k", "qe_bond", "qe_capital", "cbl"])),
                "decision": "retain as mandatory stress comparator for next OBC ladder",
                "nonclaim": "not promoted over source-favored branch",
            },
            {
                "branch": "EQ8-A",
                "source_status": "BGS/YAML capital-law factor branch",
                "runtime_status": "D20-observable investment branch; D21 silent under mechanism shocks",
                "main_diagnostic": "D20 max capital/investment delta for EQ8-B minus EQ8-A",
                "diagnostic_value": fmt(max_abs(d20, "capital_investment_max_delta_b_minus_a")),
                "decision": "keep as planning-leading branch",
                "nonclaim": "not branch truth",
            },
            {
                "branch": "EQ8-B",
                "source_status": "SW/Pfeifer no-factor comparator",
                "runtime_status": "observable only under direct investment shocks in current ladders",
                "main_diagnostic": "D21 max EQ8 financial delta across mechanism shocks",
                "diagnostic_value": fmt(max(d21_branch_max("eq8", m, "financial_max_delta") for m in ["lambda_k", "qe_bond", "qe_capital", "cbl"])),
                "decision": "retain as lower-priority investment-channel comparator",
                "nonclaim": "not eliminated by D21 silence",
            },
        ]
    )

    with (OUT / "branch_evidence_scorecard.tsv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=list(branch_rows[0].keys()))
        writer.writeheader()
        writer.writerows(branch_rows)

    candidate_rows = []
    selected_for_next = {
        "cand_l64a_l68a_eq8a": ("SELECT", "planning-leading source-favored candidate"),
        "cand_l64b_l68a_eq8a": ("SELECT", "isolates mandatory L64-B stress branch"),
        "cand_l64a_l68b_eq8a": ("SELECT", "isolates mandatory L68-B comparator branch"),
        "cand_l64a_l68a_eq8b": ("SELECT", "isolates EQ8-B investment-channel comparator"),
        "cand_l64b_l68b_eq8a": ("RESERVE", "combined L64/L68 stress if isolated stress rows disagree"),
        "cand_l64a_l68b_eq8b": ("RESERVE", "combined L68/EQ8 comparator if policy ladder suggests EQ8 interaction"),
        "cand_l64b_l68a_eq8b": ("RESERVE", "combined L64/EQ8 comparator if policy ladder suggests EQ8 interaction"),
        "cand_l64b_l68b_eq8b": ("RESERVE", "all-comparator stress corner"),
    }
    for candidate, role, evidence_role in CANDIDATES:
        l64, l68, eq8 = branch_tuple(candidate)
        decision, reason = selected_for_next[candidate]
        candidate_rows.append(
            {
                "candidate": candidate,
                "l64": l64,
                "l68": l68,
                "eq8": eq8,
                "current_role": role,
                "evidence_role": evidence_role,
                "next_obc_ladder_status": decision,
                "reason": reason,
                "nonclaim": "not pruned; not final model",
            }
        )

    with (OUT / "candidate_decision_board.tsv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=list(candidate_rows[0].keys()))
        writer.writeheader()
        writer.writerows(candidate_rows)

    with (OUT / "next_ladder_candidate_selection.tsv").open("w", encoding="utf-8", newline="") as handle:
        fields = ["next_ladder_stage", "candidate", "status", "reason"]
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields)
        writer.writeheader()
        for row in candidate_rows:
            writer.writerow(
                {
                    "next_ladder_stage": "D23_POLICY_BINDING_OBC_LADDER",
                    "candidate": row["candidate"],
                    "status": row["next_obc_ladder_status"],
                    "reason": row["reason"],
                }
            )


if __name__ == "__main__":
    main()
