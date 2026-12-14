#!/usr/bin/env python3
"""D115-B14 backend geometry and best sampled point audit.

This no-new-MCMC diagnostic compares constructed active-mode centers with the
best sampled points already present in the B8 and B11 DIME backends. It asks
whether a recentered bounded rung is justified, without promoting any sampled
point as an optimized mode or posterior-valid result.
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
B13_RESULT = RUN / "d115_lane_b13_b11_interaction_profiles_result.json"

RESULT_JSON = RUN / "d115_lane_b14_backend_geometry_best_point_audit_result.json"
SUMMARY_TSV = RUN / "d115_lane_b14_backend_geometry_summary.tsv"
BEST_POINT_TSV = RUN / "d115_lane_b14_best_point_parameters.tsv"
WINDOW_TSV = RUN / "d115_lane_b14_logprob_windows.tsv"
NODE_CARD = NODE_CARDS / "d115_node_b14_backend_geometry_best_point_audit.md"

EXPECTED_NDIM = 45
RECENTER_TARGET_GATE = 10.0
RECENTER_RAW_GATE = 5.0
TOP_N = 15
BACKENDS = [
    {
        "variant": "B8",
        "backend": B8_BACKEND,
        "result": B8_RESULT,
        "center_override": {"phi_y": 0.0, "rho_lk": 0.95},
    },
    {
        "variant": "B11",
        "backend": B11_BACKEND,
        "result": B11_RESULT,
        "center_override": {"phi_y": 0.0, "rho_lk": 0.95, "phiss": 8.0},
    },
]
WINDOWS = [
    ("full", 0.0, 1.0),
    ("first50", 0.0, 0.50),
    ("drop50", 0.50, 1.0),
    ("last25", 0.75, 1.0),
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
    d91.COMPAT_PATH = RUN / "d115_lane_b14_compatibility_shim_report.tsv"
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
    return mod, wrapper, names, raw_mode, {
        "loaded_rows": int(getattr(loaded, "shape", [0])[0]) if getattr(loaded, "shape", None) else 0,
        "ndim": int(getattr(mod, "ndim")),
        "n_priors": len(names),
        "projection_complete": bool(projection_complete),
        "projection_missing": projection_missing,
    }


def apply_overrides(raw_mode: np.ndarray, names: list[str], overrides: dict[str, float]) -> tuple[np.ndarray, dict[str, Any]]:
    vector = np.array(raw_mode, dtype=float, copy=True)
    applied: dict[str, Any] = {}
    missing: list[str] = []
    for name, value in overrides.items():
        if name not in names:
            missing.append(name)
            continue
        idx = names.index(name)
        old_value = float(vector[idx])
        new_value = float(value)
        vector[idx] = new_value
        applied[name] = {"index": idx, "old_value": old_value, "new_value": new_value}
    return vector, {"applied": applied, "missing": missing}


def window_slice(n_steps: int, start_frac: float, end_frac: float) -> slice:
    start = int(math.floor(n_steps * start_frac))
    end = int(math.floor(n_steps * end_frac))
    start = max(0, min(start, n_steps - 2))
    end = max(start + 2, min(end, n_steps))
    return slice(start, end)


def audit_backend(mod, wrapper, names: list[str], raw_mode: np.ndarray, spec: dict[str, Any]) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]]]:
    center_raw, override_manifest = apply_overrides(raw_mode, names, spec["center_override"])
    if override_manifest["missing"]:
        raise RuntimeError(f"{spec['variant']} missing overrides {override_manifest['missing']}")
    center_coord = wrapper.raw_to_coord(center_raw)
    center_raw_lprob = float(mod.lprob(center_raw, linear=True, verbose=False, lprob_seed="set"))
    center_target = float(wrapper.target(center_coord))

    with h5py.File(spec["backend"], "r") as handle:
        coord_chain = np.asarray(handle["mcmc/chain"])
        backend_log_prob = np.asarray(handle["mcmc/log_prob"])
        accepted = np.asarray(handle["mcmc/accepted"])
    if coord_chain.shape[-1] != EXPECTED_NDIM or not np.isfinite(backend_log_prob).all():
        raise RuntimeError(f"{spec['variant']} backend gate failed")

    raw_chain, coord_series = wrapper.raw_chain_from_coord_chain(coord_chain)
    flat_coord = coord_chain.reshape(-1, coord_chain.shape[-1])
    flat_raw = raw_chain.reshape(-1, raw_chain.shape[-1])
    flat_target = backend_log_prob.reshape(-1)
    best_index = int(np.nanargmax(flat_target))
    best_step, best_walker = np.unravel_index(best_index, backend_log_prob.shape)
    best_coord = flat_coord[best_index]
    best_raw = flat_raw[best_index]
    best_backend_target = float(flat_target[best_index])
    best_raw_lprob = float(mod.lprob(best_raw, linear=True, verbose=False, lprob_seed="set"))
    best_target_recomputed = float(wrapper.target(best_coord))
    raw_delta = best_raw - center_raw
    coord_delta = best_coord - center_coord
    raw_dist = float(np.linalg.norm(raw_delta))
    coord_dist = float(np.linalg.norm(coord_delta))

    param_rows: list[dict[str, Any]] = []
    for idx, name in enumerate(names):
        param_rows.append(
            {
                "variant": spec["variant"],
                "parameter": name,
                "center_raw": float(center_raw[idx]),
                "best_raw": float(best_raw[idx]),
                "raw_delta": float(raw_delta[idx]),
                "abs_raw_delta": float(abs(raw_delta[idx])),
                "center_coord": float(center_coord[idx]),
                "best_coord": float(best_coord[idx]),
                "coord_delta": float(coord_delta[idx]),
                "abs_coord_delta": float(abs(coord_delta[idx])),
            }
        )
    param_rows = sorted(param_rows, key=lambda row: float(row["abs_coord_delta"]), reverse=True)
    for rank, row in enumerate(param_rows, start=1):
        row["rank_abs_coord_delta"] = rank

    window_rows: list[dict[str, Any]] = []
    n_steps = backend_log_prob.shape[0]
    for window, start_frac, end_frac in WINDOWS:
        sl = window_slice(n_steps, start_frac, end_frac)
        lp = backend_log_prob[sl, :]
        window_rows.append(
            {
                "variant": spec["variant"],
                "window": window,
                "start_step": sl.start,
                "end_step": sl.stop,
                "n_steps": sl.stop - sl.start,
                "log_prob_min": float(np.nanmin(lp)),
                "log_prob_max": float(np.nanmax(lp)),
                "log_prob_mean": float(np.nanmean(lp)),
                "log_prob_p10": float(np.nanpercentile(lp, 10)),
                "log_prob_p50": float(np.nanpercentile(lp, 50)),
                "log_prob_p90": float(np.nanpercentile(lp, 90)),
            }
        )

    target_delta = best_backend_target - center_target
    raw_delta_lprob = best_raw_lprob - center_raw_lprob
    nominated_recenter = (
        math.isfinite(target_delta)
        and math.isfinite(raw_delta_lprob)
        and target_delta >= RECENTER_TARGET_GATE
        and raw_delta_lprob >= RECENTER_RAW_GATE
    )
    summary = {
        "variant": spec["variant"],
        "backend": rel(spec["backend"]),
        "center_overrides": json.dumps(spec["center_override"], sort_keys=True),
        "chain_shape": json.dumps(list(coord_chain.shape)),
        "accepted_moves": int(np.asarray(accepted).sum()),
        "center_target": center_target,
        "center_raw_lprob": center_raw_lprob,
        "best_step": int(best_step),
        "best_walker": int(best_walker),
        "best_backend_target": best_backend_target,
        "best_target_recomputed": best_target_recomputed,
        "best_raw_lprob": best_raw_lprob,
        "best_minus_center_target": target_delta,
        "best_minus_center_raw_lprob": raw_delta_lprob,
        "raw_distance_from_center": raw_dist,
        "coord_distance_from_center": coord_dist,
        "top_abs_coord_delta_parameters": ",".join(row["parameter"] for row in param_rows[:TOP_N]),
        "top_abs_raw_delta_parameters": ",".join(row["parameter"] for row in sorted(param_rows, key=lambda row: float(row["abs_raw_delta"]), reverse=True)[:TOP_N]),
        "nominated_recenter": bool(nominated_recenter),
        "recenter_gate": f"target_delta>={RECENTER_TARGET_GATE} and raw_lprob_delta>={RECENTER_RAW_GATE}",
        "override_manifest": json.dumps(override_manifest, sort_keys=True),
    }
    return summary, param_rows, window_rows


def main() -> None:
    started = time.time()
    for path in (RUN, NODE_CARDS):
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D115-B14",
        "lane": "Lane B active lamb_cbl / full-54 repair",
        "objective": "backend geometry and best sampled point audit for B8/B11",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "recenter_gates": {"target_delta": RECENTER_TARGET_GATE, "raw_lprob_delta": RECENTER_RAW_GATE},
        "non_claims": [
            "post_hoc_backend_analysis_only",
            "no_new_mcmc_runtime",
            "best_sampled_point_not_optimized_mode",
            "no_posterior_validity_claim",
            "no_final_parameter_default",
            "no_full_54_parameter_model",
            "no_active_lamb_cbl_repair",
            "no_shock_extraction",
            "no_counterfactual",
            "no_final_bgs_truth",
        ],
    }
    try:
        missing = [str(path) for path in (D91_RUNNER, D110_RUNNER, B5_YAML, B5_DATA, B5_MODE, B8_RESULT, B8_BACKEND, B11_RESULT, B11_BACKEND, B13_RESULT) if not path.exists()]
        if missing:
            result["verdict"] = "D115_B14_BLOCKED_MISSING_INPUTS"
            result["missing"] = missing
            return

        result["b8_verdict"] = json.loads(B8_RESULT.read_text(encoding="utf-8")).get("verdict")
        result["b11_verdict"] = json.loads(B11_RESULT.read_text(encoding="utf-8")).get("verdict")
        result["b13_verdict"] = json.loads(B13_RESULT.read_text(encoding="utf-8")).get("verdict")

        d91 = load_module(D91_RUNNER, "d115_b14_d91_runner")
        d110 = load_module(D110_RUNNER, "d115_b14_d110_runner")
        mod, wrapper, names, raw_mode, setup = setup_wrapper(d91, d110)
        result["setup"] = setup
        if setup["ndim"] != EXPECTED_NDIM or setup["n_priors"] != EXPECTED_NDIM or not setup["projection_complete"]:
            result["verdict"] = "D115_B14_BLOCKED_SETUP_GATE_FAILED"
            return

        summary_rows: list[dict[str, Any]] = []
        parameter_rows: list[dict[str, Any]] = []
        window_rows: list[dict[str, Any]] = []
        for spec in BACKENDS:
            summary, params, windows = audit_backend(mod, wrapper, names, raw_mode, spec)
            summary_rows.append(summary)
            parameter_rows.extend(params)
            window_rows.extend(windows)

        summary_fields = [
            "variant",
            "backend",
            "center_overrides",
            "chain_shape",
            "accepted_moves",
            "center_target",
            "center_raw_lprob",
            "best_step",
            "best_walker",
            "best_backend_target",
            "best_target_recomputed",
            "best_raw_lprob",
            "best_minus_center_target",
            "best_minus_center_raw_lprob",
            "raw_distance_from_center",
            "coord_distance_from_center",
            "top_abs_coord_delta_parameters",
            "top_abs_raw_delta_parameters",
            "nominated_recenter",
            "recenter_gate",
            "override_manifest",
        ]
        parameter_fields = [
            "variant",
            "rank_abs_coord_delta",
            "parameter",
            "center_raw",
            "best_raw",
            "raw_delta",
            "abs_raw_delta",
            "center_coord",
            "best_coord",
            "coord_delta",
            "abs_coord_delta",
        ]
        window_fields = ["variant", "window", "start_step", "end_step", "n_steps", "log_prob_min", "log_prob_max", "log_prob_mean", "log_prob_p10", "log_prob_p50", "log_prob_p90"]
        write_tsv(SUMMARY_TSV, summary_rows, summary_fields)
        write_tsv(BEST_POINT_TSV, parameter_rows, parameter_fields)
        write_tsv(WINDOW_TSV, window_rows, window_fields)
        result["summary_rows"] = summary_rows
        result["summary_tsv"] = rel(SUMMARY_TSV)
        result["best_point_tsv"] = rel(BEST_POINT_TSV)
        result["window_tsv"] = rel(WINDOW_TSV)

        recentered = [row for row in summary_rows if row["nominated_recenter"]]
        if recentered:
            result["verdict"] = "D115_B14_BACKEND_GEOMETRY_NOMINATES_RECENTERED_DIAGNOSTIC_RUNG"
            result["next_frontier"] = "D115_B15_BEST_POINT_RECENTERED_BOUNDED_DIME"
        else:
            result["verdict"] = "D115_B14_BACKEND_GEOMETRY_DOES_NOT_NOMINATE_SAFE_RECENTERING"
            result["next_frontier"] = "D115_METHOD_GEOMETRY_OR_PHASE_CLOSE_WITH_BLOCKERS"

        NODE_CARD.write_text(
            "# D115 Node B14: Backend Geometry Best-Point Audit\n\n"
            f"Verdict: `{result['verdict']}`.\n\n"
            f"Summary artifact: `{rel(SUMMARY_TSV)}`.\n\n"
            f"Recenter nominations: `{', '.join(row['variant'] for row in recentered)}`.\n\n"
            "Best sampled points are diagnostics only. This node does not certify "
            "posterior validity, optimized modes, final defaults, or full BGS truth.\n",
            encoding="utf-8",
        )
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "d115_b14", exc)
        result["verdict"] = "D115_B14_RUNTIME_BLOCKED_WITH_EXACT_REASON"
        result["next_frontier"] = "LANE_B_EXPAND_NOW_B14_REPAIR"
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
