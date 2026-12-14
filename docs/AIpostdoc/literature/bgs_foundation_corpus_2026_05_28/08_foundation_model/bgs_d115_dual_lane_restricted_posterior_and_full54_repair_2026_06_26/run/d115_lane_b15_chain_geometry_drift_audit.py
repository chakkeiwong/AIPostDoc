#!/usr/bin/env python3
"""D115-B15 chain geometry and drift audit for B8/B11 backends.

This no-new-MCMC diagnostic classifies whether the B8/B11 R-hat failures look
like coherent uphill drift, separated chain clusters, or broader sampler/model
geometry. It consumes existing HDF backends only.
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
LOCAL = PKG / "local_inputs"
NODE_CARDS = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D91 = FOUNDATION / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26"
D110 = FOUNDATION / "bgs_d110_d107_confirmatory_longer_protocol_2026_06_26"
D91_RUNNER = D91 / "run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
D110_RUNNER = D110 / "run/d110_d107_confirmatory_longer_protocol.py"

B5_YAML = LOCAL / "bgs_rnk_exo_l68a_d75d_d115_b5_sw_prior_center_coupling.yaml"
B5_DATA = LOCAL / "BGS_est_data_d115_lane_b5.csv"
B5_MODE = LOCAL / "d115_lane_b5_d75d_mode.mat"
B8_RESULT = RUN / "d115_lane_b8_joint_active_update_dime_diagnostic_result.json"
B8_BACKEND = RUN / "output/d115_lane_b8_phi0_rholk095_dime_64w256.h5"
B11_RESULT = RUN / "d115_lane_b11_phiss8_active_update_dime_diagnostic_result.json"
B11_BACKEND = RUN / "output/d115_lane_b11_phi0_rholk095_phiss8_dime_64w256.h5"
B14_RESULT = RUN / "d115_lane_b14_backend_geometry_best_point_audit_result.json"

RESULT_JSON = RUN / "d115_lane_b15_chain_geometry_drift_audit_result.json"
SUMMARY_TSV = RUN / "d115_lane_b15_chain_geometry_summary.tsv"
CHAIN_TSV = RUN / "d115_lane_b15_per_chain_drift.tsv"
TOP_POINTS_TSV = RUN / "d115_lane_b15_top_point_dispersion.tsv"
NODE_CARD = NODE_CARDS / "d115_node_b15_chain_geometry_drift_audit.md"

EXPECTED_NDIM = 45
TOP_POINTS = 128
LATE_STEP_FRACTION_GATE = 0.60
TERMINAL_IMPROVEMENT_GATE = 3.0
BEST_SPREAD_GATE = 12.0
TOP_DISPERSION_GATE = 0.75
BACKENDS = [
    {"variant": "B8", "backend": B8_BACKEND, "result": B8_RESULT},
    {"variant": "B11", "backend": B11_BACKEND, "result": B11_RESULT},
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
    result[f"{step}_traceback_tail"] = traceback.format_exc().splitlines()[-50:]


def setup_wrapper(d91, d110):
    d91.LOCAL_YAML = B5_YAML
    d91.LOCAL_DATA = B5_DATA
    d91.LOCAL_MODE = B5_MODE
    d91.COMPAT_PATH = RUN / "d115_lane_b15_compatibility_shim_report.tsv"
    d91.COMPAT_ROWS = []
    d91.install_numba_cache_shim()
    d91.install_compat_shims()
    d91.install_pydsge_symbol_shim()

    from emcwrap.tools import get_prior as get_emc_prior
    from pydsge import DSGE

    mod, loaded = d91.setup_model(DSGE)
    names = d91.prior_names(mod)
    raw_mode, projection_rows, projection_complete, projection_missing = d91.mode_projection(mod, names)
    frozen, log_prior, bptrans, initv, bounds = get_emc_prior(mod.prior, verbose=False)
    wrapper = d110.DualSortedRootWrapper(mod=mod, bptrans=bptrans, prior_names=names, prior_specs=mod.prior)
    return wrapper, names, {
        "loaded_rows": int(getattr(loaded, "shape", [0])[0]) if getattr(loaded, "shape", None) else 0,
        "ndim": int(getattr(mod, "ndim")),
        "n_priors": len(names),
        "projection_complete": bool(projection_complete),
        "projection_missing": projection_missing,
    }


def audit_backend(wrapper, names: list[str], spec: dict[str, Any]) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]]]:
    with h5py.File(spec["backend"], "r") as handle:
        coord_chain = np.asarray(handle["mcmc/chain"])
        log_prob = np.asarray(handle["mcmc/log_prob"])
        accepted = np.asarray(handle["mcmc/accepted"])
    if coord_chain.shape[-1] != EXPECTED_NDIM or not np.isfinite(log_prob).all():
        raise RuntimeError(f"{spec['variant']} backend gate failed")
    raw_chain, coord_series = wrapper.raw_chain_from_coord_chain(coord_chain)
    n_steps, n_walkers, _ = coord_chain.shape
    early = slice(0, max(2, n_steps // 4))
    terminal = slice(max(0, (3 * n_steps) // 4), n_steps)
    first = log_prob[0, :]
    last = log_prob[-1, :]
    early_mean = np.nanmean(log_prob[early, :], axis=0)
    terminal_mean = np.nanmean(log_prob[terminal, :], axis=0)

    chain_rows: list[dict[str, Any]] = []
    best_steps: list[int] = []
    best_lps: list[float] = []
    terminal_improvements: list[float] = []
    for walker in range(n_walkers):
        series = log_prob[:, walker]
        best_step = int(np.nanargmax(series))
        best_lp = float(series[best_step])
        best_steps.append(best_step)
        best_lps.append(best_lp)
        terminal_improvement = float(terminal_mean[walker] - early_mean[walker])
        terminal_improvements.append(terminal_improvement)
        chain_rows.append(
            {
                "variant": spec["variant"],
                "walker": walker,
                "first_log_prob": float(first[walker]),
                "last_log_prob": float(last[walker]),
                "best_step": best_step,
                "best_log_prob": best_lp,
                "best_minus_first": float(best_lp - first[walker]),
                "last_minus_first": float(last[walker] - first[walker]),
                "terminal_mean_minus_early_mean": terminal_improvement,
                "accepted_moves": int(accepted[walker]) if accepted.ndim == 1 else math.nan,
            }
        )

    flat_lp = log_prob.reshape(-1)
    top_count = min(TOP_POINTS, flat_lp.size)
    top_indices = np.argpartition(flat_lp, -top_count)[-top_count:]
    top_indices = top_indices[np.argsort(flat_lp[top_indices])[::-1]]
    flat_coord = coord_chain.reshape(-1, coord_chain.shape[-1])
    flat_raw = raw_chain.reshape(-1, raw_chain.shape[-1])
    top_coord = flat_coord[top_indices]
    top_raw = flat_raw[top_indices]
    center_coord = np.nanmean(top_coord, axis=0)
    coord_dist = np.linalg.norm(top_coord - center_coord[None, :], axis=1)
    top_rows: list[dict[str, Any]] = []
    for rank, idx in enumerate(top_indices[:25], start=1):
        step, walker = np.unravel_index(int(idx), log_prob.shape)
        row = {
            "variant": spec["variant"],
            "rank": rank,
            "step": int(step),
            "walker": int(walker),
            "log_prob": float(flat_lp[idx]),
        }
        for name in ["phi_y", "rho_lk", "phiss", "mean_l", "rho_p", "theta", "LEV", "sig_z", "sig_i", "sig_lk"]:
            if name in names:
                row[name] = float(flat_raw[idx, names.index(name)])
        top_rows.append(row)

    late_best_fraction = float(np.mean(np.asarray(best_steps) >= int(n_steps * LATE_STEP_FRACTION_GATE)))
    median_terminal_improvement = float(np.nanmedian(terminal_improvements))
    best_spread = float(np.nanmax(best_lps) - np.nanmin(best_lps))
    top_coord_dispersion = float(np.nanmedian(coord_dist))
    top_raw_sd = float(np.nanmedian(np.nanstd(top_raw, axis=0)))
    if late_best_fraction >= 0.50 and median_terminal_improvement >= TERMINAL_IMPROVEMENT_GATE:
        geometry_class = "coherent_uphill_drift"
        next_method = "RECENTER_PROBE_ONLY_IF_SUPERVISOR_ACCEPTS_LOOSER_GATE"
    elif best_spread >= BEST_SPREAD_GATE or top_coord_dispersion >= TOP_DISPERSION_GATE:
        geometry_class = "separated_chain_clusters_or_ridge"
        next_method = "SAMPLER_GEOMETRY_METHOD_NODE"
    else:
        geometry_class = "local_persistent_mixing_without_clear_recenter"
        next_method = "PHASE_CLOSE_METHOD_GEOMETRY_BLOCKER"
    summary = {
        "variant": spec["variant"],
        "backend": rel(spec["backend"]),
        "chain_shape": json.dumps(list(coord_chain.shape)),
        "accepted_moves_total": int(np.asarray(accepted).sum()),
        "global_best_log_prob": float(np.nanmax(log_prob)),
        "global_worst_log_prob": float(np.nanmin(log_prob)),
        "median_best_step": float(np.nanmedian(best_steps)),
        "late_best_fraction": late_best_fraction,
        "median_terminal_minus_early_log_prob": median_terminal_improvement,
        "best_log_prob_spread_across_walkers": best_spread,
        "top_point_median_coord_dispersion": top_coord_dispersion,
        "top_point_median_raw_sd": top_raw_sd,
        "geometry_class": geometry_class,
        "next_method": next_method,
        "late_best_gate": LATE_STEP_FRACTION_GATE,
        "terminal_improvement_gate": TERMINAL_IMPROVEMENT_GATE,
        "best_spread_gate": BEST_SPREAD_GATE,
        "top_dispersion_gate": TOP_DISPERSION_GATE,
    }
    return summary, chain_rows, top_rows


def main() -> None:
    started = time.time()
    for path in (RUN, NODE_CARDS):
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D115-B15",
        "lane": "Lane B active lamb_cbl / full-54 repair",
        "objective": "classify B8/B11 chain geometry after no scalar profile fix",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "classification_gates": {
            "late_best_fraction": LATE_STEP_FRACTION_GATE,
            "terminal_improvement": TERMINAL_IMPROVEMENT_GATE,
            "best_spread": BEST_SPREAD_GATE,
            "top_dispersion": TOP_DISPERSION_GATE,
        },
        "non_claims": [
            "post_hoc_backend_analysis_only",
            "no_new_mcmc_runtime",
            "no_posterior_validity_claim",
            "no_optimized_mode",
            "no_final_parameter_default",
            "no_full_54_parameter_model",
            "no_active_lamb_cbl_repair",
            "no_shock_extraction",
            "no_counterfactual",
            "no_final_bgs_truth",
        ],
    }
    try:
        missing = [str(path) for path in (D91_RUNNER, D110_RUNNER, B5_YAML, B5_DATA, B5_MODE, B8_RESULT, B8_BACKEND, B11_RESULT, B11_BACKEND, B14_RESULT) if not path.exists()]
        if missing:
            result["verdict"] = "D115_B15_BLOCKED_MISSING_INPUTS"
            result["missing"] = missing
            return
        result["b8_verdict"] = json.loads(B8_RESULT.read_text(encoding="utf-8")).get("verdict")
        result["b11_verdict"] = json.loads(B11_RESULT.read_text(encoding="utf-8")).get("verdict")
        result["b14_verdict"] = json.loads(B14_RESULT.read_text(encoding="utf-8")).get("verdict")

        d91 = load_module(D91_RUNNER, "d115_b15_d91_runner")
        d110 = load_module(D110_RUNNER, "d115_b15_d110_runner")
        wrapper, names, setup = setup_wrapper(d91, d110)
        result["setup"] = setup
        if setup["ndim"] != EXPECTED_NDIM or setup["n_priors"] != EXPECTED_NDIM or not setup["projection_complete"]:
            result["verdict"] = "D115_B15_BLOCKED_SETUP_GATE_FAILED"
            return

        summary_rows: list[dict[str, Any]] = []
        chain_rows: list[dict[str, Any]] = []
        top_rows: list[dict[str, Any]] = []
        for spec in BACKENDS:
            summary, chains, top = audit_backend(wrapper, names, spec)
            summary_rows.append(summary)
            chain_rows.extend(chains)
            top_rows.extend(top)
        summary_fields = [
            "variant",
            "backend",
            "chain_shape",
            "accepted_moves_total",
            "global_best_log_prob",
            "global_worst_log_prob",
            "median_best_step",
            "late_best_fraction",
            "median_terminal_minus_early_log_prob",
            "best_log_prob_spread_across_walkers",
            "top_point_median_coord_dispersion",
            "top_point_median_raw_sd",
            "geometry_class",
            "next_method",
            "late_best_gate",
            "terminal_improvement_gate",
            "best_spread_gate",
            "top_dispersion_gate",
        ]
        chain_fields = ["variant", "walker", "first_log_prob", "last_log_prob", "best_step", "best_log_prob", "best_minus_first", "last_minus_first", "terminal_mean_minus_early_mean", "accepted_moves"]
        top_fields = ["variant", "rank", "step", "walker", "log_prob", "phi_y", "rho_lk", "phiss", "mean_l", "rho_p", "theta", "LEV", "sig_z", "sig_i", "sig_lk"]
        write_tsv(SUMMARY_TSV, summary_rows, summary_fields)
        write_tsv(CHAIN_TSV, chain_rows, chain_fields)
        write_tsv(TOP_POINTS_TSV, top_rows, top_fields)
        result["summary_rows"] = summary_rows
        result["summary_tsv"] = rel(SUMMARY_TSV)
        result["chain_tsv"] = rel(CHAIN_TSV)
        result["top_points_tsv"] = rel(TOP_POINTS_TSV)

        classes = {row["geometry_class"] for row in summary_rows}
        if "separated_chain_clusters_or_ridge" in classes:
            result["verdict"] = "D115_B15_CHAIN_GEOMETRY_NOMINATES_SAMPLER_GEOMETRY_METHOD_NODE"
            result["next_frontier"] = "D115_B16_BOUNDED_SAMPLER_GEOMETRY_PROBE"
        elif "coherent_uphill_drift" in classes:
            result["verdict"] = "D115_B15_CHAIN_GEOMETRY_NOMINATES_RECENTER_GATE_REVIEW"
            result["next_frontier"] = "D115_B16_RECENTER_GATE_REVIEW_OR_PROBE"
        else:
            result["verdict"] = "D115_B15_CHAIN_GEOMETRY_METHOD_BLOCKER_WITHOUT_SAFE_NEXT_RUNTIME"
            result["next_frontier"] = "D115_PHASE_CLOSE_METHOD_GEOMETRY_BLOCKER"

        NODE_CARD.write_text(
            "# D115 Node B15: Chain Geometry Drift Audit\n\n"
            f"Verdict: `{result['verdict']}`.\n\n"
            f"Summary artifact: `{rel(SUMMARY_TSV)}`.\n\n"
            f"Classes: `{', '.join(sorted(classes))}`.\n\n"
            "This is a no-new-MCMC chain-geometry diagnostic. It does not certify "
            "posterior validity, optimized modes, or final BGS truth.\n",
            encoding="utf-8",
        )
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "d115_b15", exc)
        result["verdict"] = "D115_B15_RUNTIME_BLOCKED_WITH_EXACT_REASON"
        result["next_frontier"] = "LANE_B_EXPAND_NOW_B15_REPAIR"
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
