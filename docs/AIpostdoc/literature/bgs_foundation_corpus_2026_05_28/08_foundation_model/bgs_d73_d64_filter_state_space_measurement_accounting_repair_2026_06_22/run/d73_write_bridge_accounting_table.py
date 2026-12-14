#!/usr/bin/env python3
"""Write D73 pydsge/Dynare calibrated-H bridge accounting table."""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Any


RUN = Path(__file__).resolve().parent
D72 = RUN.parents[1] / "bgs_d72_objective_accounting_measurement_error_bridge_2026_06_22" / "run"

COMPONENT = D72 / "d72_best_frontier_component_recompute.tsv"
PRIOR = D72 / "d72_dynare_prior_probe.tsv"
LIKINIT = RUN / "d73_likinit_accounting.tsv"
CAL_H = RUN / "d73_calibrated_H_variant_summary.tsv"
OUT = RUN / "d73_calibrated_H_bridge_accounting.tsv"


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def as_float(row: dict[str, str], key: str) -> float:
    return float(row[key])


def main() -> None:
    component = {row["candidate"]: row for row in read_tsv(COMPONENT)}
    prior = {row["candidate"]: row for row in read_tsv(PRIOR)}
    likinit = {row["candidate"]: row for row in read_tsv(LIKINIT)}
    cal_rows = read_tsv(CAL_H)
    h_lik1 = {
        row["candidate"]: row
        for row in cal_rows
        if row["route"] == "shocks_block_observable_H" and row["lik_init"] == "1"
    }
    rows: list[dict[str, Any]] = []
    for candidate in ("D63", "D64"):
        comp = component[candidate]
        prior_row = prior[candidate]
        base = likinit[candidate]
        h = h_lik1[candidate]
        pydsge_lprob = as_float(comp, "pydsge_lprob")
        pydsge_llike = as_float(comp, "pydsge_llike")
        pydsge_lprior = as_float(comp, "pydsge_lprior")
        dynare_prior = as_float(prior_row, "dynare_prior_logdensity")
        no_h_likinit1 = as_float(base, "dynare_lik_init_1")
        h_likinit1 = float(h["initial_log_posterior_or_likelihood"])
        dynare_h_implied_llike = h_likinit1 - dynare_prior
        rows.append(
            {
                "candidate": candidate,
                "pydsge_lprob": f"{pydsge_lprob:.16g}",
                "pydsge_llike": f"{pydsge_llike:.16g}",
                "pydsge_lprior": f"{pydsge_lprior:.16g}",
                "dynare_prior_logdensity": f"{dynare_prior:.16g}",
                "prior_normalization_gap_pydsge_minus_dynare": f"{pydsge_lprior - dynare_prior:.16g}",
                "dynare_no_H_likinit1_objective": f"{no_h_likinit1:.16g}",
                "dynare_calibrated_H_likinit1_objective": f"{h_likinit1:.16g}",
                "pydsge_lprob_minus_dynare_calibrated_H_objective": f"{pydsge_lprob - h_likinit1:.16g}",
                "dynare_calibrated_H_implied_llike": f"{dynare_h_implied_llike:.16g}",
                "pydsge_llike_minus_dynare_calibrated_H_implied_llike": f"{pydsge_llike - dynare_h_implied_llike:.16g}",
                "no_H_to_calibrated_H_objective_shift": f"{h_likinit1 - no_h_likinit1:.16g}",
                "bridge_verdict": (
                    "CALIBRATED_H_BRIDGES_LIKELIHOOD_TO_SUB_LOG_UNIT_REMAINING_PRIOR_NORMALIZATION"
                    if abs(pydsge_llike - dynare_h_implied_llike) < 1.0
                    else "CALIBRATED_H_DOES_NOT_BRIDGE_LIKELIHOOD"
                ),
            }
        )
    fields = list(rows[0].keys())
    with OUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
