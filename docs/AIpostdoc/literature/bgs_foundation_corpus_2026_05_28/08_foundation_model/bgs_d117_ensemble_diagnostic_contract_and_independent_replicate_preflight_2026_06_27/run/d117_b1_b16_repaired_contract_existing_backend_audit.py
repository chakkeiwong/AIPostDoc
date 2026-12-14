#!/usr/bin/env python3
"""D117-B1 no-new-MCMC B16 repaired-contract audit."""

from __future__ import annotations

import csv
import json
import math
import os
import platform
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

import h5py
import numpy as np


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
NODE_CARDS = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
D115 = FOUNDATION / "bgs_d115_dual_lane_restricted_posterior_and_full54_repair_2026_06_26"
D116 = FOUNDATION / "bgs_d116_b16_method_geometry_localization_2026_06_26"

B16_BACKEND = D115 / "run/output/d115_lane_b16_b11_best_recenter_dime_64w256.h5"
B16_RESULT = D115 / "run/d115_lane_b16_b11_best_recenter_sensitivity_probe_result.json"
B6B_RESULT = D115 / "run/d115_lane_b6b_shock_updated_lamb_cbl_profile_result.json"
A2_RESULT = RUN / "d117_a2_lane_a_independent_replicate_preflight_result.json"
A1_RESULT = RUN / "d117_a1_ensemble_diagnostic_contract_audit_result.json"
D116_A3_RESULT = D116 / "run/d116_a3_bounded_sampler_geometry_preflight_result.json"

RESULT_JSON = RUN / "d117_b1_b16_repaired_contract_existing_backend_audit_result.json"
PARAM_TSV = RUN / "d117_b1_b16_parameter_summary.tsv"
COMPARE_TSV = RUN / "d117_b1_b16_vs_lane_a_repaired_contract_summary.tsv"
NODE_CARD = NODE_CARDS / "d117_node_b1_b16_repaired_contract_existing_backend_audit.md"

EXPECTED_NDIM = 45
WATCHED_PARAMS = [
    "phiss",
    "phi_y",
    "rho_lk",
    "i_p",
    "rho_r",
    "mu_p",
    "theta",
    "rho",
    "kap_tau",
    "psi",
    "rho_u",
    "rho_cbl",
    "phi_dy",
    "phi_pi",
    "zeta_p",
    "LEV",
    "mean_l",
    "rootb1",
    "rootb2",
    "rootk1",
    "rootk2",
    "sig_z",
    "sig_i",
    "sig_lk",
    "sig_g",
    "sig_cbl",
    "pac",
]


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def json_default(obj: Any) -> Any:
    if isinstance(obj, np.integer):
        return int(obj)
    if isinstance(obj, np.floating):
        return float(obj)
    if isinstance(obj, np.bool_):
        return bool(obj)
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    return str(obj)


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def rough_integrated_time(values: np.ndarray, max_lag: int | None = None) -> float:
    values = np.asarray(values, dtype=float)
    if values.ndim != 2:
        return math.nan
    n_steps, n_walkers = values.shape
    if n_steps < 8 or n_walkers < 2:
        return math.nan
    max_lag = min(max_lag or (n_steps // 2), n_steps - 2)
    centered = values - np.nanmean(values, axis=0, keepdims=True)
    var0 = np.nanmean(centered * centered)
    if not math.isfinite(var0) or var0 <= 0:
        return math.nan
    rho_sum = 0.0
    for lag in range(1, max_lag + 1):
        cov = np.nanmean(centered[:-lag, :] * centered[lag:, :])
        rho = float(cov / var0)
        if not math.isfinite(rho) or rho <= 0.0:
            break
        rho_sum += rho
    return float(max(1.0 + 2.0 * rho_sum, 1.0))


def load_prior_names() -> list[str]:
    a1 = load_json(A1_RESULT)
    # D117-A1 itself may not store names. Fall back to D115 Lane A result.
    lane_a_result = D115 / "run/d115_lane_a_restricted_dime_posterior_protocol_result.json"
    names = load_json(lane_a_result).get("prior_names")
    if not isinstance(names, list) or len(names) != EXPECTED_NDIM:
        return [f"theta_{idx:02d}" for idx in range(EXPECTED_NDIM)]
    return [str(name) for name in names]


def backend_summary(names: list[str]) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    with h5py.File(B16_BACKEND, "r") as handle:
        chain = np.asarray(handle["mcmc/chain"])
        log_prob = np.asarray(handle["mcmc/log_prob"])
        accepted = np.asarray(handle["mcmc/accepted"])
    if chain.ndim != 3 or chain.shape[-1] != EXPECTED_NDIM:
        raise RuntimeError(f"B16 backend dimension mismatch: {chain.shape}")
    rows: list[dict[str, Any]] = []
    tau_values: list[float] = []
    for idx, name in enumerate(names):
        series = chain[:, :, idx]
        tau = rough_integrated_time(series)
        tau_values.append(tau)
        rows.append(
            {
                "parameter": name,
                "watched": name in WATCHED_PARAMS,
                "mean": float(np.nanmean(series)),
                "sd": float(np.nanstd(series)),
                "q05": float(np.nanquantile(series, 0.05)),
                "q50": float(np.nanquantile(series, 0.50)),
                "q95": float(np.nanquantile(series, 0.95)),
                "rough_tau": tau,
                "nsteps_over_50tau": float(chain.shape[0] / (50.0 * tau)) if math.isfinite(tau) and tau > 0 else math.nan,
            }
        )
    finite_tau = [value for value in tau_values if math.isfinite(value) and value > 0]
    summary = {
        "backend": rel(B16_BACKEND),
        "chain_shape": json.dumps(list(chain.shape)),
        "log_prob_all_finite": bool(np.isfinite(log_prob).all()),
        "log_prob_min": float(np.nanmin(log_prob)),
        "log_prob_q05": float(np.nanquantile(log_prob, 0.05)),
        "log_prob_q50": float(np.nanquantile(log_prob, 0.50)),
        "log_prob_q95": float(np.nanquantile(log_prob, 0.95)),
        "log_prob_max": float(np.nanmax(log_prob)),
        "accepted_moves": int(np.asarray(accepted).sum()),
        "acceptance_fraction": float(np.asarray(accepted).sum() / max(1, log_prob.size)),
        "rough_tau_min": min(finite_tau) if finite_tau else math.nan,
        "rough_tau_max": max(finite_tau) if finite_tau else math.nan,
        "min_nsteps_over_50tau": min((chain.shape[0] / (50.0 * value) for value in finite_tau), default=math.nan),
        "rough_tau_over_nsteps_max": max((value / chain.shape[0] for value in finite_tau), default=math.nan),
    }
    return summary, rows


def main() -> None:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_CARDS.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D117-B1",
        "objective": "B16 existing-backend audit under repaired DIME diagnostic contract",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "non_claims": [
            "no_new_mcmc",
            "no_posterior_validity",
            "no_final_bgs_code",
            "no_final_bgs_doc",
            "no_active_lamb_cbl_repair",
            "no_full_54_parameter_model",
            "no_shock_extraction",
            "no_counterfactual",
            "no_final_bgs_truth",
        ],
    }
    try:
        missing = [rel(path) for path in [B16_BACKEND, B16_RESULT, A2_RESULT, A1_RESULT, D116_A3_RESULT] if not path.exists()]
        result["missing_inputs"] = missing
        if missing:
            result["verdict"] = "D117_B1_BLOCKED_MISSING_INPUTS"
            return
        a2 = load_json(A2_RESULT)
        if a2.get("verdict") != "D117_A2_LANE_A_REPLICATE_PREFLIGHT_NOMINATES_LONGER_REPLACEMENT_PROTOCOL":
            result["verdict"] = "D117_B1_BLOCKED_LANE_A_PREFLIGHT_NOT_ACCEPTED"
            result["a2_verdict"] = a2.get("verdict")
            return
        names = load_prior_names()
        b16_summary, param_rows = backend_summary(names)
        write_tsv(PARAM_TSV, param_rows, ["parameter", "watched", "mean", "sd", "q05", "q50", "q95", "rough_tau", "nsteps_over_50tau"])

        lane_a_reps = a2.get("replicate_summaries", [])
        lane_a_accept_min = min(float(row["acceptance_fraction"]) for row in lane_a_reps)
        lane_a_accept_max = max(float(row["acceptance_fraction"]) for row in lane_a_reps)
        lane_a_tau_ratio_min = min(float(row["min_nsteps_over_50tau"]) for row in lane_a_reps)
        lane_a_log_prob_max_min = min(float(row["log_prob_max"]) for row in lane_a_reps)
        lane_a_log_prob_max_max = max(float(row["log_prob_max"]) for row in lane_a_reps)
        b16 = load_json(B16_RESULT)
        d116_a3 = load_json(D116_A3_RESULT)
        b6b = load_json(B6B_RESULT) if B6B_RESULT.exists() else {}
        comparison = {
            "lane_a_acceptance_min": lane_a_accept_min,
            "lane_a_acceptance_max": lane_a_accept_max,
            "b16_acceptance_fraction": b16_summary["acceptance_fraction"],
            "lane_a_min_nsteps_over_50tau_min": lane_a_tau_ratio_min,
            "b16_min_nsteps_over_50tau": b16_summary["min_nsteps_over_50tau"],
            "lane_a_log_prob_max_min": lane_a_log_prob_max_min,
            "lane_a_log_prob_max_max": lane_a_log_prob_max_max,
            "b16_log_prob_max": b16_summary["log_prob_max"],
            "b16_best_minus_lane_a_best_max": b16_summary["log_prob_max"] - lane_a_log_prob_max_max,
            "d116_a3_verdict": d116_a3.get("verdict", ""),
            "active_lamb_cbl_profile_verdict": b6b.get("verdict", ""),
            "active_lamb_cbl_next_frontier": b6b.get("next_frontier", ""),
        }
        write_tsv(COMPARE_TSV, [comparison], list(comparison.keys()))
        comparable = (
            b16_summary["log_prob_all_finite"]
            and b16_summary["accepted_moves"] > 0
            and float(b16_summary["acceptance_fraction"]) >= lane_a_accept_min * 0.75
            and float(b16_summary["min_nsteps_over_50tau"]) >= max(0.05, lane_a_tau_ratio_min * 0.75)
        )
        result["b16_summary"] = b16_summary
        result["comparison"] = comparison
        result["artifacts"] = {"parameter_tsv": rel(PARAM_TSV), "comparison_tsv": rel(COMPARE_TSV)}
        if comparable:
            result["verdict"] = "D117_B1_B16_REPAIRED_CONTRACT_COMPARABLE_NOMINATES_BOUNDED_REPLICATE_PREFLIGHT"
            result["next_frontier"] = "D117_B2_B16_INDEPENDENT_REPLICATE_PREFLIGHT"
        elif "lamb_cbl" in json.dumps(b6b):
            result["verdict"] = "D117_B1_B16_REPAIRED_CONTRACT_BLOCKED_BY_ACTIVE_LAMBCBL_MODEL_DESIGN"
            result["next_frontier"] = "LANE_B_SOURCE_BACKED_LAMBCBL_MODEL_DESIGN_DECISION_PACKET"
        else:
            result["verdict"] = "D117_B1_B16_REPAIRED_CONTRACT_METHOD_GEOMETRY_OR_COST_BLOCKER"
            result["next_frontier"] = "D117_CLOSE_EXACT_METHOD_GEOMETRY_BLOCKER"
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        NODE_CARD.write_text(
            "# D117 Node B1: B16 Repaired-Contract Existing-Backend Audit\n\n"
            f"Verdict: `{result.get('verdict', 'UNKNOWN')}`.\n\n"
            f"Next frontier: `{result.get('next_frontier', 'UNKNOWN')}`.\n\n"
            "This no-new-MCMC audit does not certify posterior validity, final BGS code/doc, "
            "active `lamb_cbl`, full-54 truth, shock extraction, or counterfactual readiness.\n",
            encoding="utf-8",
        )


if __name__ == "__main__":
    main()
