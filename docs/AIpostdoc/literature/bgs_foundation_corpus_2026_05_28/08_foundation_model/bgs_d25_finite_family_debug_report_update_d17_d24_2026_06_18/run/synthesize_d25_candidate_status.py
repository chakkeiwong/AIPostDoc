#!/usr/bin/env python3
"""Generate D25 candidate status board."""

from __future__ import annotations

import csv
from pathlib import Path


RUN_DIR = Path(__file__).resolve().parent
ROOT = RUN_DIR.parent
FOUNDATION = ROOT.parent

D22_BOARD = FOUNDATION / "bgs_d22_branch_evidence_synthesis_candidate_decision_gate_2026_06_18" / "run" / "candidate_decision_board.tsv"
D23_BIND = FOUNDATION / "bgs_d23_policy_binding_obc_ladder_one_branch_comparators_2026_06_18" / "run" / "binding_transition_summary.tsv"
D24_COMP = FOUNDATION / "bgs_d24_combined_corner_policy_binding_obligation_check_2026_06_18" / "run" / "d23_reference_comparison.tsv"


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def main() -> None:
    board = read_tsv(D22_BOARD)
    d23 = read_tsv(D23_BIND)
    d24 = read_tsv(D24_COMP)
    if len(board) != 8:
        raise SystemExit(f"D22 board row mismatch: {len(board)}")
    if len(d23) != 6:
        raise SystemExit(f"D23 transition row mismatch: {len(d23)}")
    if len(d24) != 12:
        raise SystemExit(f"D24 comparison row mismatch: {len(d24)}")

    selected_transition = "m130/m140 nonbinding; m145/m150 one-period binding; m175/m200 three-period binding"
    reserve_transition = "m140 nonbinding; m145 one-period binding; m175 three-period binding, matching D23 selected set"

    rows = []
    for item in board:
        candidate = item["candidate"]
        status = item["next_obc_ladder_status"]
        if status == "SELECT":
            policy_binding_status = selected_transition
        else:
            policy_binding_status = reserve_transition
        if candidate == "cand_l64a_l68a_eq8a":
            planning_status = "planning-leading, not final"
            main_runtime_message = "source-favored branch vector; policy-binding threshold pattern established"
        elif item["l64"] == "b":
            planning_status = "retained L64 stress comparator"
            main_runtime_message = "large financial/intermediary stress signature; binding counts match lead diagnostics"
        elif item["l68"] == "b":
            planning_status = "retained L68 comparator"
            main_runtime_message = "modest but visible financial/mechanism effects; binding counts match lead diagnostics"
        elif item["eq8"] == "b":
            planning_status = "retained EQ8 investment-channel comparator"
            main_runtime_message = "silent under policy/mechanism shocks, observable under direct investment shocks"
        else:
            planning_status = "retained comparator"
            main_runtime_message = "finite candidate retained"
        rows.append(
            {
                "candidate": candidate,
                "l64": item["l64"],
                "l68": item["l68"],
                "eq8": item["eq8"],
                "planning_status": planning_status,
                "d22_ladder_status": status,
                "policy_binding_status": policy_binding_status,
                "main_runtime_message": main_runtime_message,
                "current_decision": "retain in finite family",
                "nonclaim": "not branch truth; not final BGS model",
            }
        )

    with (RUN_DIR / "candidate_status_board.tsv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
