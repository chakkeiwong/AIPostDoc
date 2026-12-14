#!/usr/bin/env python3
"""Build survivor discrimination matrices from existing BGS evidence."""

from __future__ import annotations

import csv
from pathlib import Path


RUN_DIR = Path(__file__).resolve().parent
PACKAGE_DIR = RUN_DIR.parent
FOUNDATION_DIR = PACKAGE_DIR.parent
LADDER_DIR = FOUNDATION_DIR / "bgs_executable_candidate_convergence_ladder_2026_06_14"


BRANCH_WEIGHTS = {
    "L64": {
        "A": {
            "weight": 2,
            "status": "PLANNING_LEADING_CODE_EULER_SUPPORTED_NOT_SOURCE_CERTIFIED",
            "evidence": "official/public YAML line 64 negative branch plus Euler/timing evidence; printed C.75 conflict remains",
        },
        "B": {
            "weight": 1,
            "status": "RETAINED_PRINTED_SOURCE_STRESS_BRANCH",
            "evidence": "rendered C.75 positive branch retained; no public erratum adjudicates source conflict",
        },
    },
    "L68": {
        "A": {
            "weight": 2,
            "status": "SOURCE_STATIC_FAVORED_FOR_PLANNING",
            "evidence": "C.25/C.77 source-static evidence favors bank-held kb,bb entrant asset base",
        },
        "B": {
            "weight": 1,
            "status": "RETAINED_YAML_TOTAL_ASSET_COMPARATOR",
            "evidence": "YAML total k,b comparator retained; no YAML bug/source-generation claim",
        },
    },
    "EQ8": {
        "A": {
            "weight": 2,
            "status": "BGS_SOURCE_YAML_FAVORED_FOR_PLANNING",
            "evidence": "BGS source/YAML factor branch favored for BGS target planning",
        },
        "B": {
            "weight": 1,
            "status": "RETAINED_SW_PFEIFER_EXECUTABLE_COMPARATOR",
            "evidence": "SW/Pfeifer no-factor executable comparator retained; no SW bug claim",
        },
    },
}


DYNAMIC_SIGNATURES = {
    "cand_l64a_l68a_eq8a": ("12", "1.55e+19", "no"),
    "cand_l64a_l68a_eq8b": ("12", "1.569e+19", "no"),
    "cand_l64a_l68b_eq8a": ("12", "2.348e+19", "no"),
    "cand_l64a_l68b_eq8b": ("12", "1.834e+17", "no"),
    "cand_l64b_l68a_eq8a": ("12", "2.508e+17", "yes"),
    "cand_l64b_l68a_eq8b": ("12", "2.51e+17", "no"),
    "cand_l64b_l68b_eq8a": ("12", "4.926e+17", "no"),
    "cand_l64b_l68b_eq8b": ("12", "5.245e+17", "yes"),
}


BRANCH_STRESS = {
    "L64": {
        "A": "NRP-015 l64 probe +0.014488",
        "B": "NRP-015 l64 probe -0.014488",
    },
    "L68": {
        "A": "NRP-017 l68 probe 0",
        "B": "NRP-017 l68 probe -0.0006922",
    },
    "EQ8": {
        "A": "NRP-009 eq8 probe -0.0035012",
        "B": "NRP-009 eq8 probe -0.0017546",
    },
}


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def md_table(headers: list[str], rows: list[list[str]]) -> str:
    out = ["| " + " | ".join(headers) + " |", "| " + " | ".join("---" for _ in headers) + " |"]
    for row in rows:
        out.append("| " + " | ".join(row) + " |")
    return "\n".join(out) + "\n"


def main() -> None:
    ladder_rows = read_tsv(LADDER_DIR / "run" / "ladder_summary.tsv")

    branch_rows: list[list[str]] = []
    for family in ["L64", "L68", "EQ8"]:
        for branch in ["A", "B"]:
            item = BRANCH_WEIGHTS[family][branch]
            branch_rows.append(
                [
                    family,
                    branch,
                    str(item["weight"]),
                    item["status"],
                    item["evidence"],
                    BRANCH_STRESS[family][branch],
                ]
            )

    survivor_rows: list[list[str]] = []
    for row in ladder_rows:
        cid = row["candidate"]
        weights = [
            BRANCH_WEIGHTS["L64"][row["L64"]]["weight"],
            BRANCH_WEIGHTS["L68"][row["L68"]]["weight"],
            BRANCH_WEIGHTS["EQ8"][row["EQ8"]]["weight"],
        ]
        source_score = sum(weights)
        dynamic = DYNAMIC_SIGNATURES[cid]
        if row["L64"] == "A" and row["L68"] == "A" and row["EQ8"] == "A":
            decision = "PLANNING_LEADING_SURVIVOR_WITH_LIMITS"
        elif source_score >= 5:
            decision = "HIGH_RANK_RETAINED_SURVIVOR"
        else:
            decision = "RETAINED_COMPARATOR_SURVIVOR"
        caution = "DYNAMIC_CAUTION_INF_ROOT" if dynamic[2] == "yes" else "NO_BRANCH_SPECIFIC_DYNAMIC_VETO"
        survivor_rows.append(
            [
                cid,
                row["L64"],
                row["L68"],
                row["EQ8"],
                str(source_score),
                row["first_blocker"],
                dynamic[0],
                dynamic[1],
                dynamic[2],
                caution,
                decision,
                "; ".join(
                    [
                        BRANCH_WEIGHTS["L64"][row["L64"]]["status"],
                        BRANCH_WEIGHTS["L68"][row["L68"]]["status"],
                        BRANCH_WEIGHTS["EQ8"][row["EQ8"]]["status"],
                    ]
                ),
            ]
        )

    survivor_rows.sort(key=lambda r: (-int(r[4]), r[0]))

    (PACKAGE_DIR / "branch_evidence_weight_table.md").write_text(
        "# Branch Evidence Weight Table\n\n"
        "Weights are planning weights only. They do not certify branch truth.\n\n"
        + md_table(
            ["family", "branch", "planning_weight", "status", "evidence", "branch_stress_signature"],
            branch_rows,
        ),
        encoding="utf-8",
    )
    (PACKAGE_DIR / "survivor_discrimination_matrix.md").write_text(
        "# Survivor Discrimination Matrix\n\n"
        "All candidates are first-ladder survivors. Source score is a planning score, not a truth score.\n\n"
        + md_table(
            [
                "candidate",
                "L64",
                "L68",
                "EQ8",
                "source_score",
                "first_ladder_blocker",
                "unstable_roots",
                "largest_finite_root",
                "infinite_root",
                "dynamic_caution",
                "decision",
                "evidence_basis",
            ],
            survivor_rows,
        ),
        encoding="utf-8",
    )
    (RUN_DIR / "survivor_discrimination.tsv").write_text(
        "\n".join(
            "\t".join(row)
            for row in [
                [
                    "candidate",
                    "L64",
                    "L68",
                    "EQ8",
                    "source_score",
                    "first_ladder_blocker",
                    "unstable_roots",
                    "largest_finite_root",
                    "infinite_root",
                    "dynamic_caution",
                    "decision",
                    "evidence_basis",
                ]
            ]
            + survivor_rows
        )
        + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
