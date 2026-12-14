#!/usr/bin/env python3
"""D121-A1 tau-budget forecast from completed D119 restricted backends.

This reads D119 HDF backends and estimates whether the failed D119 tau gate is
a simple length problem or a sign that same-lane method repair should be tested.
It launches no new MCMC and edits no source model/data files.
"""

from __future__ import annotations

import csv
import importlib.util
import json
import math
import os
import platform
import subprocess
import sys
import time
import traceback
from pathlib import Path
from typing import Any

import h5py
import numpy as np


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
NODE_CARDS = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D110 = FOUNDATION / "bgs_d110_d107_confirmatory_longer_protocol_2026_06_26"
D91 = FOUNDATION / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26"
D115 = FOUNDATION / "bgs_d115_dual_lane_restricted_posterior_and_full54_repair_2026_06_26"
D91_RUNNER = D91 / "run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
D110_RUNNER = D110 / "run/d110_d107_confirmatory_longer_protocol.py"
D119 = FOUNDATION / "bgs_d119_restricted_fixed_low_lambcbl_longer_posterior_protocol_2026_06_27"
D119_RESULT = D119 / "run/d119_a1_longer_lane_a_replicates_result.json"
D119_PARAM_TSV = D119 / "run/d119_a1_longer_lane_a_parameter_replicate_summary.tsv"
D119_BACKENDS = [
    D119 / "run/output/d119_a1_lane_a_seed11911_64w2048.h5",
    D119 / "run/output/d119_a1_lane_a_seed11912_64w2048.h5",
]

LANE_A_YAML = D115 / "local_inputs/bgs_rnk_exo_l68a_d75d_restricted_d115_lane_a.yaml"
LANE_A_DATA = D115 / "local_inputs/BGS_est_data_d115_lane_a.csv"
LANE_A_MODE = D115 / "local_inputs/d115_lane_a_d75d_mode.mat"

RESULT_JSON = RUN / "d121_a1_d119_tau_budget_forecast_result.json"
PARAM_TSV = RUN / "d121_a1_prefix_tau_by_parameter.tsv"
REPLICATE_TSV = RUN / "d121_a1_replicate_tau_forecast_summary.tsv"
NODE_CARD = NODE_CARDS / "d121_node_a1_d119_tau_budget_forecast.md"

EXPECTED_NDIM = 45
REPORTABLE_RATIO = 0.50
STRONG_RATIO = 1.00
PREFIXES = [256, 512, 1024, 1536, 2048]
WATCHED_PARAMS = [
    "rho_lk",
    "sig_lk",
    "pac",
    "LEV",
    "theta",
    "phi_y",
    "rho_u",
    "rho_r",
    "mean_l",
    "rootb2",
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


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def fail_result(result: dict[str, Any], step: str, exc: BaseException) -> None:
    result[f"{step}_status"] = "ERROR"
    result[f"{step}_error_type"] = type(exc).__name__
    result[f"{step}_error"] = str(exc)
    result[f"{step}_traceback_tail"] = traceback.format_exc().splitlines()[-80:]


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


def read_param_names() -> list[str]:
    rows = D119_PARAM_TSV.read_text(encoding="utf-8").splitlines()
    names: list[str] = []
    for line in rows[1:]:
        parts = line.split("\t")
        if len(parts) > 1 and parts[1] not in names:
            names.append(parts[1])
    return names


def setup_wrapper(d91, d110):
    d91.LOCAL_YAML = LANE_A_YAML
    d91.LOCAL_DATA = LANE_A_DATA
    d91.LOCAL_MODE = LANE_A_MODE
    d91.COMPAT_PATH = RUN / "d121_a1_compatibility.tsv"
    d91.COMPAT_ROWS = []
    d91.install_numba_cache_shim()
    d91.install_compat_shims()
    d91.install_pydsge_symbol_shim()

    from emcwrap.tools import get_prior as get_emc_prior
    from pydsge import DSGE

    mod, loaded = d91.setup_model(DSGE)
    names = d91.prior_names(mod)
    raw_mode, projection_rows, projection_complete, projection_missing = d91.mode_projection(mod, names)
    if int(getattr(mod, "ndim")) != EXPECTED_NDIM or len(names) != EXPECTED_NDIM or not projection_complete:
        raise RuntimeError(f"setup gate failed: ndim={getattr(mod, 'ndim')} names={len(names)} missing={projection_missing}")
    frozen, log_prior, bptrans, initv, bounds = get_emc_prior(mod.prior, verbose=False)
    wrapper = d110.DualSortedRootWrapper(mod=mod, bptrans=bptrans, prior_names=names, prior_specs=mod.prior)
    return wrapper, names, loaded, raw_mode


def analyze_backend(wrapper, names: list[str], backend_path: Path) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    with h5py.File(backend_path, "r") as handle:
        coord_chain = np.asarray(handle["mcmc/chain"])
        log_prob = np.asarray(handle["mcmc/log_prob"])
        accepted = np.asarray(handle["mcmc/accepted"])
    if coord_chain.ndim != 3 or coord_chain.shape[-1] != EXPECTED_NDIM:
        raise RuntimeError(f"backend dimension mismatch for {backend_path}: {coord_chain.shape}")
    if len(names) != EXPECTED_NDIM:
        raise RuntimeError(f"expected {EXPECTED_NDIM} names, got {len(names)}")
    raw_chain, _ = wrapper.raw_chain_from_coord_chain(coord_chain)

    prefix_rows: list[dict[str, Any]] = []
    final_taus: list[float] = []
    for prefix in PREFIXES:
        if prefix > coord_chain.shape[0]:
            continue
        for idx, name in enumerate(names):
            series = raw_chain[:prefix, :, idx]
            tau = rough_integrated_time(series)
            ratio = float(prefix / (50.0 * tau)) if math.isfinite(tau) and tau > 0 else math.nan
            final_taus.append(tau) if prefix == coord_chain.shape[0] and math.isfinite(tau) and tau > 0 else None
            prefix_rows.append(
                {
                    "backend": rel(backend_path),
                    "seed": backend_path.stem.split("_seed")[-1].split("_")[0],
                    "prefix_steps": prefix,
                    "parameter_index": idx,
                    "parameter": name,
                    "rough_tau_raw": tau,
                    "nsteps_over_50tau": ratio,
                    "watched": name in WATCHED_PARAMS,
                }
            )
    final_rows = [row for row in prefix_rows if int(row["prefix_steps"]) == coord_chain.shape[0]]
    finite_final = [float(row["rough_tau_raw"]) for row in final_rows if math.isfinite(float(row["rough_tau_raw"])) and float(row["rough_tau_raw"]) > 0]
    worst_final = max(final_rows, key=lambda row: float(row["rough_tau_raw"]) if math.isfinite(float(row["rough_tau_raw"])) else -math.inf)
    worst_tau = max(finite_final) if finite_final else math.nan
    needed_reportable = int(math.ceil(50.0 * worst_tau * REPORTABLE_RATIO)) if math.isfinite(worst_tau) else None
    needed_strong = int(math.ceil(50.0 * worst_tau * STRONG_RATIO)) if math.isfinite(worst_tau) else None
    summary = {
        "backend": rel(backend_path),
        "chain_shape": json.dumps(list(coord_chain.shape)),
        "log_prob_all_finite": bool(np.isfinite(log_prob).all()),
        "accepted_moves": int(np.asarray(accepted).sum()),
        "acceptance_fraction": float(np.asarray(accepted).sum() / max(1, log_prob.size)),
        "log_prob_min": float(np.nanmin(log_prob)),
        "log_prob_q50": float(np.nanquantile(log_prob, 0.50)),
        "log_prob_max": float(np.nanmax(log_prob)),
        "worst_final_parameter": worst_final["parameter"],
        "worst_final_parameter_index": int(worst_final["parameter_index"]),
        "worst_final_tau_raw": float(worst_tau),
        "current_nsteps_over_50tau_raw": float(coord_chain.shape[0] / (50.0 * worst_tau)) if math.isfinite(worst_tau) else math.nan,
        "estimated_total_steps_for_reportable": needed_reportable,
        "estimated_additional_steps_for_reportable": max(0, needed_reportable - coord_chain.shape[0]) if needed_reportable else None,
        "estimated_total_steps_for_strong": needed_strong,
        "estimated_additional_steps_for_strong": max(0, needed_strong - coord_chain.shape[0]) if needed_strong else None,
    }
    return summary, prefix_rows


def main() -> None:
    started = time.time()
    for path in (RUN, NODE_CARDS):
        path.mkdir(parents=True, exist_ok=True)

    result: dict[str, Any] = {
        "phase": "D121-A1",
        "objective": "forecast restricted posterior tau budget from D119 completed backends",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "non_claims": [
            "forecast_only",
            "no_new_mcmc",
            "no_posterior_validity",
            "no_final_bgs_code_doc",
            "no_active_lamb_cbl_repair",
            "no_full_54_bgs_truth",
        ],
    }

    try:
        missing = [rel(path) for path in [D119_RESULT, D119_PARAM_TSV, *D119_BACKENDS] if not path.exists()]
        if missing:
            result["verdict"] = "D121_A1_BLOCKED_MISSING_D119_INPUTS"
            result["missing_inputs"] = missing
            return
        d119 = json.loads(D119_RESULT.read_text(encoding="utf-8"))
        if d119.get("verdict") != "D119_A1_RESTRICTED_LONGER_DIAGNOSTIC_BLOCKED":
            result["verdict"] = "D121_A1_BLOCKED_UNEXPECTED_D119_VERDICT"
            result["d119_verdict"] = d119.get("verdict")
            return
        decision = d119.get("decision", {})
        required_passes = ["finite_moving", "acceptance_ok", "watched_spread_ok", "logprob_neighborhood_ok"]
        if not all(bool(decision.get(key)) for key in required_passes) or bool(decision.get("tau_reportable")):
            result["verdict"] = "D121_A1_BLOCKED_D119_NOT_PURE_TAU_BUDGET_FAILURE"
            result["d119_decision"] = decision
            return
        tsv_names = read_param_names()
        d91 = load_module(D91_RUNNER, "d121_a1_d91")
        d110 = load_module(D110_RUNNER, "d121_a1_d110")
        wrapper, names, loaded, raw_mode = setup_wrapper(d91, d110)
        if names != tsv_names:
            result["name_warning"] = {
                "d119_tsv_names_first5": tsv_names[:5],
                "wrapper_names_first5": names[:5],
                "names_match": False,
            }
        replicate_rows: list[dict[str, Any]] = []
        prefix_rows: list[dict[str, Any]] = []
        for backend in D119_BACKENDS:
            summary, rows = analyze_backend(wrapper, names, backend)
            replicate_rows.append(summary)
            prefix_rows.extend(rows)
        write_tsv(
            REPLICATE_TSV,
            replicate_rows,
            [
                "backend",
                "chain_shape",
                "log_prob_all_finite",
                "accepted_moves",
                "acceptance_fraction",
                "log_prob_min",
                "log_prob_q50",
                "log_prob_max",
                "worst_final_parameter",
                "worst_final_parameter_index",
                "worst_final_tau_raw",
                "current_nsteps_over_50tau_raw",
                "estimated_total_steps_for_reportable",
                "estimated_additional_steps_for_reportable",
                "estimated_total_steps_for_strong",
                "estimated_additional_steps_for_strong",
            ],
        )
        write_tsv(
            PARAM_TSV,
            prefix_rows,
            ["backend", "seed", "prefix_steps", "parameter_index", "parameter", "rough_tau_raw", "nsteps_over_50tau", "watched"],
        )
        max_total_reportable = max(int(row["estimated_total_steps_for_reportable"]) for row in replicate_rows)
        max_additional_reportable = max(int(row["estimated_additional_steps_for_reportable"]) for row in replicate_rows)
        max_total_strong = max(int(row["estimated_total_steps_for_strong"]) for row in replicate_rows)
        result["d119_decision"] = decision
        result["replicate_forecast"] = replicate_rows
        result["artifacts"] = {
            "replicate_tsv": rel(REPLICATE_TSV),
            "prefix_parameter_tsv": rel(PARAM_TSV),
        }
        result["decision"] = {
            "pure_tau_budget_failure": True,
            "max_total_steps_for_reportable": max_total_reportable,
            "max_additional_steps_for_reportable": max_additional_reportable,
            "max_total_steps_for_strong": max_total_strong,
            "continuation_budget_plausible_in_remaining_goal": max_additional_reportable <= 4096,
            "fresh_8192_run_likely_reportable_if_tau_stable": max_total_reportable <= 8192,
        }
        if result["decision"]["continuation_budget_plausible_in_remaining_goal"]:
            result["verdict"] = "D121_A1_CONTINUATION_BUDGET_NOMINATED"
            result["next_frontier"] = "D121_A2_PACKAGE_LOCAL_CONTINUATION_OR_FRESH_8192_PROTOCOL"
        elif result["decision"]["fresh_8192_run_likely_reportable_if_tau_stable"]:
            result["verdict"] = "D121_A1_FRESH_8192_PROTOCOL_NOMINATED"
            result["next_frontier"] = "D121_A2_FRESH_8192_RESTRICTED_POSTERIOR_PROTOCOL"
        else:
            result["verdict"] = "D121_A1_RESTRICTED_POSTERIOR_UNDERBUDGETED_FOR_REPORT_GATE"
            result["next_frontier"] = "D121_CLOSE_WITH_REQUIRED_RUNTIME_BUDGET_OR_MIXING_REPAIR_PLAN"
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "d121_a1", exc)
        result["verdict"] = "D121_A1_RUNTIME_BLOCKED_WITH_EXACT_REASON"
        result["next_frontier"] = "D121_A1_REPAIR_OR_TRUE_BOUNDARY_REVIEW"
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        NODE_CARD.write_text(
            "# D121 Node A1: D119 Tau-Budget Forecast\n\n"
            f"Verdict: `{result.get('verdict', 'UNKNOWN')}`.\n\n"
            f"Next frontier: `{result.get('next_frontier', 'UNKNOWN')}`.\n\n"
            "This node reads completed D119 restricted-lane backends and launches no new MCMC. "
            "It does not certify posterior validity, final BGS code/doc, active `lamb_cbl`, full-54 truth, "
            "shock extraction, counterfactual readiness, QE/CBL headline replication, or final unique BGS truth.\n",
            encoding="utf-8",
        )


if __name__ == "__main__":
    main()
