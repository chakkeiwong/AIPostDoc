#!/usr/bin/env python3
"""D116-A2 terminal cluster and drift decomposition for B16.

This no-new-MCMC script asks whether B16 late-window R-hat failure is driven by
a small block or broad high-dimensional method geometry.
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

D91 = FOUNDATION / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26"
D110 = FOUNDATION / "bgs_d110_d107_confirmatory_longer_protocol_2026_06_26"
D115 = FOUNDATION / "bgs_d115_dual_lane_restricted_posterior_and_full54_repair_2026_06_26"
D91_RUNNER = D91 / "run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
D110_RUNNER = D110 / "run/d110_d107_confirmatory_longer_protocol.py"

B5_YAML = D115 / "local_inputs/bgs_rnk_exo_l68a_d75d_d115_b5_sw_prior_center_coupling.yaml"
B5_DATA = D115 / "local_inputs/BGS_est_data_d115_lane_b5.csv"
B5_MODE = D115 / "local_inputs/d115_lane_b5_d75d_mode.mat"
B16_RESULT = D115 / "run/d115_lane_b16_b11_best_recenter_sensitivity_probe_result.json"
B16_BACKEND = D115 / "run/output/d115_lane_b16_b11_best_recenter_dime_64w256.h5"
B17_RESULT = D115 / "run/d115_lane_b17_sorted_root_transform_quotient_audit_result.json"
A1_RESULT = RUN / "d116_a1_b16_window_representation_localization_result.json"

RESULT_JSON = RUN / "d116_a2_terminal_cluster_drift_decomposition_result.json"
PARAM_SEP_TSV = RUN / "d116_a2_parameter_terminal_separation.tsv"
SOURCE_SEP_TSV = RUN / "d116_a2_source_coordinate_terminal_separation.tsv"
WALKER_DRIFT_TSV = RUN / "d116_a2_per_walker_terminal_drift.tsv"
GROUP_SUMMARY_TSV = RUN / "d116_a2_terminal_group_summary.tsv"
NODE_CARD = NODE_CARDS / "d116_node_a2_terminal_cluster_drift_decomposition.md"

EXPECTED_NDIM = 45
TERMINAL_FRAC = 0.25
EARLY_FRAC = 0.25
GROUP_FRAC = 0.25
LOCALIZED_TOP_K = 8
STD_DIFF_LOCALIZED_GATE = 1.0
CORR_LOCALIZED_GATE = 0.55
BROAD_DIM_COUNT_GATE = 15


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
    result[f"{step}_traceback_tail"] = traceback.format_exc().splitlines()[-60:]


def setup_wrapper(d91, d110):
    d91.LOCAL_YAML = B5_YAML
    d91.LOCAL_DATA = B5_DATA
    d91.LOCAL_MODE = B5_MODE
    d91.COMPAT_PATH = RUN / "d116_a2_compatibility.tsv"
    d91.COMPAT_ROWS = []
    d91.install_numba_cache_shim()
    d91.install_compat_shims()
    d91.install_pydsge_symbol_shim()

    from emcwrap.tools import get_prior as get_emc_prior
    from pydsge import DSGE

    mod, loaded = d91.setup_model(DSGE)
    names = d91.prior_names(mod)
    if int(getattr(mod, "ndim")) != EXPECTED_NDIM or len(names) != EXPECTED_NDIM:
        raise RuntimeError(f"dimension gate failed: ndim={getattr(mod, 'ndim')} priors={len(names)}")
    frozen, log_prior, bptrans, initv, bounds = get_emc_prior(mod.prior, verbose=False)
    wrapper = d110.DualSortedRootWrapper(mod=mod, bptrans=bptrans, prior_names=names, prior_specs=mod.prior)
    return wrapper, names, loaded


def safe_corr(x: np.ndarray, y: np.ndarray) -> float:
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    if x.size < 3 or y.size < 3:
        return math.nan
    sx = float(np.nanstd(x))
    sy = float(np.nanstd(y))
    if sx <= 0.0 or sy <= 0.0 or not math.isfinite(sx) or not math.isfinite(sy):
        return math.nan
    return float(np.corrcoef(x, y)[0, 1])


def separation_rows(
    *,
    label: str,
    names: list[str],
    terminal_means: np.ndarray,
    early_means: np.ndarray,
    terminal_lp: np.ndarray,
    high_idx: np.ndarray,
    low_idx: np.ndarray,
) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    all_sd = np.nanstd(terminal_means, axis=0)
    for idx, name in enumerate(names):
        high_mean = float(np.nanmean(terminal_means[high_idx, idx]))
        low_mean = float(np.nanmean(terminal_means[low_idx, idx]))
        sd = float(all_sd[idx])
        std_diff = (high_mean - low_mean) / sd if math.isfinite(sd) and sd > 0.0 else math.nan
        drift_corr = safe_corr(terminal_means[:, idx] - early_means[:, idx], terminal_lp)
        terminal_corr = safe_corr(terminal_means[:, idx], terminal_lp)
        rows.append(
            {
                "representation": label,
                "parameter": name,
                "high_mean": high_mean,
                "low_mean": low_mean,
                "high_minus_low": high_mean - low_mean,
                "terminal_sd_across_walkers": sd,
                "standardized_high_minus_low": std_diff,
                "abs_standardized_high_minus_low": abs(std_diff) if math.isfinite(std_diff) else math.nan,
                "terminal_mean_logprob_corr": terminal_corr,
                "abs_terminal_mean_logprob_corr": abs(terminal_corr) if math.isfinite(terminal_corr) else math.nan,
                "terminal_minus_early_corr_with_logprob": drift_corr,
                "abs_terminal_minus_early_corr_with_logprob": abs(drift_corr) if math.isfinite(drift_corr) else math.nan,
            }
        )
    return rows


def main() -> None:
    started = time.time()
    for path in (RUN, NODE_CARDS):
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D116-A2",
        "objective": "terminal cluster and drift decomposition for B16",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "thresholds": {
            "terminal_frac": TERMINAL_FRAC,
            "early_frac": EARLY_FRAC,
            "group_frac": GROUP_FRAC,
            "std_diff_localized_gate": STD_DIFF_LOCALIZED_GATE,
            "corr_localized_gate": CORR_LOCALIZED_GATE,
            "broad_dim_count_gate": BROAD_DIM_COUNT_GATE,
        },
        "non_claims": [
            "no_new_mcmc_runtime",
            "post_hoc_backend_cluster_analysis_only",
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
        missing = [rel(path) for path in (D91_RUNNER, D110_RUNNER, B5_YAML, B5_DATA, B5_MODE, B16_RESULT, B16_BACKEND, B17_RESULT, A1_RESULT) if not path.exists()]
        if missing:
            result["verdict"] = "D116_A2_BLOCKED_MISSING_INPUTS"
            result["missing"] = missing
            return
        b16 = json.loads(B16_RESULT.read_text(encoding="utf-8"))
        b17 = json.loads(B17_RESULT.read_text(encoding="utf-8"))
        a1 = json.loads(A1_RESULT.read_text(encoding="utf-8"))
        result["b16_verdict"] = b16.get("verdict")
        result["b17_verdict"] = b17.get("verdict")
        result["a1_verdict"] = a1.get("verdict")

        d91 = load_module(D91_RUNNER, "d116_a2_d91_runner")
        d110 = load_module(D110_RUNNER, "d116_a2_d110_runner")
        wrapper, names, loaded = setup_wrapper(d91, d110)
        result["setup"] = {
            "loaded_rows": int(getattr(loaded, "shape", [0])[0]) if getattr(loaded, "shape", None) else 0,
            "ndim": EXPECTED_NDIM,
            "n_priors": len(names),
            "prior_names": ",".join(names),
        }
        with h5py.File(B16_BACKEND, "r") as handle:
            coord_chain = np.asarray(handle["mcmc/chain"])
            log_prob = np.asarray(handle["mcmc/log_prob"])
            accepted = np.asarray(handle["mcmc/accepted"])
        if coord_chain.shape[-1] != EXPECTED_NDIM or not np.isfinite(log_prob).all():
            result["verdict"] = "D116_A2_BLOCKED_B16_BACKEND_GATE_FAILED"
            return
        raw_sorted, source_series = wrapper.raw_chain_from_coord_chain(coord_chain)
        n_steps, n_walkers, _ = raw_sorted.shape
        early = slice(0, max(2, int(n_steps * EARLY_FRAC)))
        terminal = slice(max(0, int(n_steps * (1.0 - TERMINAL_FRAC))), n_steps)
        terminal_lp = np.nanmean(log_prob[terminal, :], axis=0)
        early_lp = np.nanmean(log_prob[early, :], axis=0)
        order = np.argsort(terminal_lp)
        group_n = max(2, int(round(n_walkers * GROUP_FRAC)))
        low_idx = order[:group_n]
        high_idx = order[-group_n:]
        raw_terminal = np.nanmean(raw_sorted[terminal, :, :], axis=0)
        raw_early = np.nanmean(raw_sorted[early, :, :], axis=0)

        param_rows = separation_rows(
            label="raw_sorted",
            names=names,
            terminal_means=raw_terminal,
            early_means=raw_early,
            terminal_lp=terminal_lp,
            high_idx=high_idx,
            low_idx=low_idx,
        )
        source_names = list(source_series.keys())
        source_stack = np.stack([source_series[name] for name in source_names], axis=2)
        source_terminal = np.nanmean(source_stack[terminal, :, :], axis=0)
        source_early = np.nanmean(source_stack[early, :, :], axis=0)
        source_rows = separation_rows(
            label="source_root_coeff",
            names=source_names,
            terminal_means=source_terminal,
            early_means=source_early,
            terminal_lp=terminal_lp,
            high_idx=high_idx,
            low_idx=low_idx,
        )
        param_rows_sorted = sorted(param_rows, key=lambda row: row["abs_standardized_high_minus_low"] if math.isfinite(row["abs_standardized_high_minus_low"]) else -math.inf, reverse=True)
        source_rows_sorted = sorted(source_rows, key=lambda row: row["abs_standardized_high_minus_low"] if math.isfinite(row["abs_standardized_high_minus_low"]) else -math.inf, reverse=True)
        write_tsv(PARAM_SEP_TSV, param_rows_sorted, list(param_rows_sorted[0].keys()))
        write_tsv(SOURCE_SEP_TSV, source_rows_sorted, list(source_rows_sorted[0].keys()))

        walker_rows: list[dict[str, Any]] = []
        accepted_arr = np.asarray(accepted)
        for walker in range(n_walkers):
            group = "high" if walker in set(high_idx.tolist()) else ("low" if walker in set(low_idx.tolist()) else "middle")
            walker_rows.append(
                {
                    "walker": walker,
                    "group": group,
                    "early_mean_logprob": float(early_lp[walker]),
                    "terminal_mean_logprob": float(terminal_lp[walker]),
                    "terminal_minus_early_logprob": float(terminal_lp[walker] - early_lp[walker]),
                    "accepted_moves": int(accepted_arr[walker]) if accepted_arr.ndim == 1 else "",
                }
            )
        write_tsv(WALKER_DRIFT_TSV, walker_rows, ["walker", "group", "early_mean_logprob", "terminal_mean_logprob", "terminal_minus_early_logprob", "accepted_moves"])
        group_summary_rows = []
        for group, idxs in [("low", low_idx), ("middle", np.asarray([i for i in range(n_walkers) if i not in set(low_idx.tolist()) and i not in set(high_idx.tolist())])), ("high", high_idx)]:
            group_summary_rows.append(
                {
                    "group": group,
                    "n_walkers": int(len(idxs)),
                    "terminal_logprob_mean": float(np.nanmean(terminal_lp[idxs])),
                    "terminal_logprob_min": float(np.nanmin(terminal_lp[idxs])),
                    "terminal_logprob_max": float(np.nanmax(terminal_lp[idxs])),
                    "terminal_minus_early_logprob_mean": float(np.nanmean(terminal_lp[idxs] - early_lp[idxs])),
                }
            )
        write_tsv(GROUP_SUMMARY_TSV, group_summary_rows, list(group_summary_rows[0].keys()))

        std_over_1 = [row for row in param_rows if math.isfinite(row["abs_standardized_high_minus_low"]) and row["abs_standardized_high_minus_low"] >= STD_DIFF_LOCALIZED_GATE]
        corr_over = [row for row in param_rows if math.isfinite(row["abs_terminal_mean_logprob_corr"]) and row["abs_terminal_mean_logprob_corr"] >= CORR_LOCALIZED_GATE]
        source_std_over_1 = [row for row in source_rows if math.isfinite(row["abs_standardized_high_minus_low"]) and row["abs_standardized_high_minus_low"] >= STD_DIFF_LOCALIZED_GATE]
        top_names = [row["parameter"] for row in param_rows_sorted[:LOCALIZED_TOP_K]]
        top_source = [row["parameter"] for row in source_rows_sorted[:LOCALIZED_TOP_K]]
        broad = len(std_over_1) >= BROAD_DIM_COUNT_GATE or len(corr_over) >= BROAD_DIM_COUNT_GATE
        localized = not broad and (len(std_over_1) > 0 or len(source_std_over_1) > 0)
        result["summary"] = {
            "backend": rel(B16_BACKEND),
            "chain_shape": list(coord_chain.shape),
            "accepted_moves": int(accepted_arr.sum()),
            "group_size": int(group_n),
            "high_terminal_logprob_mean": float(np.nanmean(terminal_lp[high_idx])),
            "low_terminal_logprob_mean": float(np.nanmean(terminal_lp[low_idx])),
            "high_minus_low_terminal_logprob_mean": float(np.nanmean(terminal_lp[high_idx]) - np.nanmean(terminal_lp[low_idx])),
            "parameters_with_abs_std_diff_ge_1": len(std_over_1),
            "parameters_with_abs_corr_ge_0p55": len(corr_over),
            "source_coordinates_with_abs_std_diff_ge_1": len(source_std_over_1),
            "top_parameter_std_diff_names": ",".join(top_names),
            "top_source_std_diff_names": ",".join(top_source),
            "top_parameter_std_diff_values": ",".join(str(row["abs_standardized_high_minus_low"]) for row in param_rows_sorted[:LOCALIZED_TOP_K]),
        }
        result["artifacts"] = {
            "parameter_separation_tsv": rel(PARAM_SEP_TSV),
            "source_separation_tsv": rel(SOURCE_SEP_TSV),
            "walker_drift_tsv": rel(WALKER_DRIFT_TSV),
            "group_summary_tsv": rel(GROUP_SUMMARY_TSV),
        }
        if broad:
            result["verdict"] = "D116_A2_TERMINAL_SEPARATION_BROAD_METHOD_GEOMETRY"
            result["next_frontier"] = "D116_CLOSE_METHOD_GEOMETRY_BLOCKER_OR_SAMPLER_PROTOCOL_DECISION"
        elif localized:
            result["verdict"] = "D116_A2_TERMINAL_SEPARATION_LOCALIZED_BLOCK_NOMINATED"
            result["next_frontier"] = "D116_A3_SOURCE_BACKED_LOCAL_BLOCK_REVIEW"
        else:
            result["verdict"] = "D116_A2_TERMINAL_SEPARATION_WEAK_OR_INSUFFICIENT_LOCALIZATION"
            result["next_frontier"] = "D116_CLOSE_METHOD_GEOMETRY_BLOCKER"

        NODE_CARD.write_text(
            "# D116 Node A2: Terminal Cluster And Drift Decomposition\n\n"
            f"Verdict: `{result['verdict']}`.\n\n"
            f"High-minus-low terminal log probability mean: `{result['summary']['high_minus_low_terminal_logprob_mean']}`.\n\n"
            f"Parameters with abs standardized high-low difference >= 1: `{len(std_over_1)}`.\n\n"
            f"Top parameters: `{result['summary']['top_parameter_std_diff_names']}`.\n\n"
            "This is post-hoc cluster analysis only. It does not certify posterior validity, final code/doc readiness, active `lamb_cbl`, full-54 truth, shock extraction, or counterfactual readiness.\n",
            encoding="utf-8",
        )
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "d116_a2", exc)
        result["verdict"] = "D116_A2_RUNTIME_BLOCKED_WITH_EXACT_REASON"
        result["next_frontier"] = "D116_A2_REPAIR"
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
