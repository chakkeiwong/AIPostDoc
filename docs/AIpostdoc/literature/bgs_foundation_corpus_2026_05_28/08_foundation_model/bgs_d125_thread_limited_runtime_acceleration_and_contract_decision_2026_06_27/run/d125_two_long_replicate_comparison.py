#!/usr/bin/env python3
"""Compare the two D125 long restricted posterior replicates."""

from __future__ import annotations

import csv
import json
import math
from pathlib import Path
from typing import Any


RUN = Path(__file__).resolve().parent

FIRST_RESULT = RUN / "d125_first_long_replicate_result_seed12511.json"
SECOND_RESULT = RUN / "d125_second_long_replicate_result_seed12512.json"
FIRST_REP_TSV = RUN / "d125_first_long_replicate_summary_seed12511.tsv"
SECOND_REP_TSV = RUN / "d125_second_long_replicate_summary_seed12512.tsv"
FIRST_PARAM_TSV = RUN / "d125_first_long_parameter_summary_seed12511.tsv"
SECOND_PARAM_TSV = RUN / "d125_second_long_parameter_summary_seed12512.tsv"

RESULT_JSON = RUN / "d125_two_long_replicate_comparison_result.json"
REPLICATE_TSV = RUN / "d125_two_long_replicate_summary.tsv"
PARAM_SPREAD_TSV = RUN / "d125_two_long_parameter_spread_summary.tsv"

PASS_MIN_ACCEPTANCE = 0.05
MIN_NSTEPS_OVER_50TAU_REPORTABLE = 0.50
MIN_NSTEPS_OVER_50TAU_STRONG = 1.00
MAX_BEST_LOG_PROB_SPREAD = 10.0
MAX_MEDIAN_SPREAD_OVER_POOLED_SD = 2.5


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def f(row: dict[str, Any], key: str) -> float:
    try:
        return float(row[key])
    except (KeyError, TypeError, ValueError):
        return math.nan


def load_param_rows(path: Path) -> dict[str, dict[str, Any]]:
    rows = read_tsv(path)
    out: dict[str, dict[str, Any]] = {}
    for row in rows:
        out[str(row["parameter"])] = row
    return out


def bool_text(value: bool) -> str:
    return "pass" if value else "fail"


def main() -> None:
    first_result = read_json(FIRST_RESULT)
    second_result = read_json(SECOND_RESULT)
    first_rep = read_tsv(FIRST_REP_TSV)[0]
    second_rep = read_tsv(SECOND_REP_TSV)[0]
    first_params = load_param_rows(FIRST_PARAM_TSV)
    second_params = load_param_rows(SECOND_PARAM_TSV)

    common_parameters = sorted(set(first_params) & set(second_params))
    param_rows: list[dict[str, Any]] = []
    max_spread = -math.inf
    max_spread_parameter = "none"
    for name in common_parameters:
        a = first_params[name]
        b = second_params[name]
        sd_a = f(a, "sd")
        sd_b = f(b, "sd")
        q50_a = f(a, "q50")
        q50_b = f(b, "q50")
        pooled_sd = math.sqrt((sd_a * sd_a + sd_b * sd_b) / 2.0) if math.isfinite(sd_a) and math.isfinite(sd_b) else math.nan
        median_spread = abs(q50_a - q50_b) if math.isfinite(q50_a) and math.isfinite(q50_b) else math.nan
        ratio = median_spread / pooled_sd if math.isfinite(median_spread) and math.isfinite(pooled_sd) and pooled_sd > 0 else math.nan
        tau_min_ratio = min(f(a, "nsteps_over_50tau"), f(b, "nsteps_over_50tau"))
        row = {
            "parameter": name,
            "seed12511_q50": q50_a,
            "seed12512_q50": q50_b,
            "median_abs_spread": median_spread,
            "pooled_sd": pooled_sd,
            "median_spread_over_pooled_sd": ratio,
            "seed12511_rough_tau": f(a, "rough_tau"),
            "seed12512_rough_tau": f(b, "rough_tau"),
            "min_nsteps_over_50tau": tau_min_ratio,
        }
        param_rows.append(row)
        if math.isfinite(ratio) and ratio > max_spread:
            max_spread = ratio
            max_spread_parameter = name

    rep_rows = [
        {
            "replicate": "seed12511",
            "active_steps": f(first_rep, "active_steps"),
            "acceptance_fraction": f(first_rep, "acceptance_fraction"),
            "log_prob_max": f(first_rep, "log_prob_max"),
            "rough_tau_max": f(first_rep, "rough_tau_max"),
            "min_nsteps_over_50tau": f(first_rep, "min_nsteps_over_50tau"),
            "backend": first_rep.get("backend", ""),
        },
        {
            "replicate": "seed12512",
            "active_steps": f(second_rep, "active_steps"),
            "acceptance_fraction": f(second_rep, "acceptance_fraction"),
            "log_prob_max": f(second_rep, "log_prob_max"),
            "rough_tau_max": f(second_rep, "rough_tau_max"),
            "min_nsteps_over_50tau": f(second_rep, "min_nsteps_over_50tau"),
            "backend": second_rep.get("backend", ""),
        },
    ]

    finite_both = bool(first_rep.get("log_prob_all_finite") == "True" and second_rep.get("log_prob_all_finite") == "True")
    acceptance_both = all(f(row, "acceptance_fraction") >= PASS_MIN_ACCEPTANCE for row in (first_rep, second_rep))
    tau_reportable_both = all(f(row, "min_nsteps_over_50tau") >= MIN_NSTEPS_OVER_50TAU_REPORTABLE for row in (first_rep, second_rep))
    tau_strong_both = all(f(row, "min_nsteps_over_50tau") >= MIN_NSTEPS_OVER_50TAU_STRONG for row in (first_rep, second_rep))
    log_prob_spread = abs(f(first_rep, "log_prob_max") - f(second_rep, "log_prob_max"))
    log_prob_neighborhood_ok = math.isfinite(log_prob_spread) and log_prob_spread <= MAX_BEST_LOG_PROB_SPREAD
    parameter_spread_ok = math.isfinite(max_spread) and max_spread <= MAX_MEDIAN_SPREAD_OVER_POOLED_SD
    all_parameters_compared = len(common_parameters) == len(first_params) == len(second_params)

    decision = {
        "finite_both": finite_both,
        "acceptance_both": acceptance_both,
        "tau_reportable_both": tau_reportable_both,
        "tau_strong_both": tau_strong_both,
        "log_prob_neighborhood_ok": log_prob_neighborhood_ok,
        "parameter_spread_ok": parameter_spread_ok,
        "all_parameters_compared": all_parameters_compared,
        "restricted_report_gate_candidate": bool(
            finite_both
            and acceptance_both
            and tau_reportable_both
            and log_prob_neighborhood_ok
            and parameter_spread_ok
            and all_parameters_compared
        ),
    }
    if decision["restricted_report_gate_candidate"]:
        verdict = "D125_TWO_LONG_REPLICATE_RESTRICTED_REPORT_GATE_PASS_WITH_NONCLAIMS"
        next_frontier = "D126_CURRENT_BEST_RESTRICTED_POSTERIOR_AND_CODE_DOC_CONSOLIDATION"
    elif finite_both and acceptance_both and not tau_reportable_both:
        verdict = "D125_TWO_LONG_REPLICATE_COHERENT_BUT_TAU_BUDGET_BLOCKED"
        next_frontier = "D125_TAU_BUDGET_CONTRACT_REVIEW_OR_MIXING_REPAIR"
    elif finite_both and acceptance_both:
        verdict = "D125_TWO_LONG_REPLICATE_COMPATIBILITY_OR_NEIGHBORHOOD_BLOCKED"
        next_frontier = "D125_LOCALIZE_REPLICATE_COMPATIBILITY_FAILURE"
    else:
        verdict = "D125_TWO_LONG_REPLICATE_COHERENCE_BLOCKED"
        next_frontier = "D125_LOCALIZE_FINITE_MOVEMENT_FAILURE"

    result = {
        "phase": "D125",
        "objective": "compare two independent 64x8192 restricted fixed-low-lamb_cbl posterior replicates",
        "inputs": {
            "first_result": str(FIRST_RESULT),
            "second_result": str(SECOND_RESULT),
            "first_replicate_summary": str(FIRST_REP_TSV),
            "second_replicate_summary": str(SECOND_REP_TSV),
            "first_parameter_summary": str(FIRST_PARAM_TSV),
            "second_parameter_summary": str(SECOND_PARAM_TSV),
        },
        "first_verdict": first_result.get("verdict"),
        "second_verdict": second_result.get("verdict"),
        "thresholds": {
            "pass_min_acceptance": PASS_MIN_ACCEPTANCE,
            "min_nsteps_over_50tau_reportable": MIN_NSTEPS_OVER_50TAU_REPORTABLE,
            "min_nsteps_over_50tau_strong": MIN_NSTEPS_OVER_50TAU_STRONG,
            "max_best_log_prob_spread": MAX_BEST_LOG_PROB_SPREAD,
            "max_median_spread_over_pooled_sd": MAX_MEDIAN_SPREAD_OVER_POOLED_SD,
        },
        "diagnostics": {
            "log_prob_max_spread": log_prob_spread,
            "max_median_spread_over_pooled_sd": max_spread,
            "max_median_spread_parameter": max_spread_parameter,
            "common_parameter_count": len(common_parameters),
            "first_parameter_count": len(first_params),
            "second_parameter_count": len(second_params),
        },
        "decision": decision,
        "decision_table": [
            {"check": "finite log probabilities", "status": bool_text(finite_both)},
            {"check": "acceptance floor", "status": bool_text(acceptance_both)},
            {"check": "tau reportable floor", "status": bool_text(tau_reportable_both)},
            {"check": "tau strong floor", "status": bool_text(tau_strong_both)},
            {"check": "best log-probability spread", "status": bool_text(log_prob_neighborhood_ok)},
            {"check": "parameter median-spread compatibility", "status": bool_text(parameter_spread_ok)},
            {"check": "all parameter rows compared", "status": bool_text(all_parameters_compared)},
        ],
        "artifacts": {
            "result_json": str(RESULT_JSON),
            "replicate_summary_tsv": str(REPLICATE_TSV),
            "parameter_spread_tsv": str(PARAM_SPREAD_TSV),
        },
        "verdict": verdict,
        "next_frontier": next_frontier,
        "non_claims": [
            "restricted_lane_only",
            "no_active_lamb_cbl_repair",
            "no_full_54_bgs_model",
            "no_final_bgs_truth",
            "no_shock_counterfactual",
            "no_qe_cbl_headline_replication",
            "no_source_yaml_data_model_edit",
        ],
    }

    write_tsv(
        REPLICATE_TSV,
        rep_rows,
        ["replicate", "active_steps", "acceptance_fraction", "log_prob_max", "rough_tau_max", "min_nsteps_over_50tau", "backend"],
    )
    write_tsv(
        PARAM_SPREAD_TSV,
        param_rows,
        [
            "parameter",
            "seed12511_q50",
            "seed12512_q50",
            "median_abs_spread",
            "pooled_sd",
            "median_spread_over_pooled_sd",
            "seed12511_rough_tau",
            "seed12512_rough_tau",
            "min_nsteps_over_50tau",
        ],
    )
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"verdict": verdict, "next_frontier": next_frontier, "decision": decision}, sort_keys=True))


if __name__ == "__main__":
    main()
