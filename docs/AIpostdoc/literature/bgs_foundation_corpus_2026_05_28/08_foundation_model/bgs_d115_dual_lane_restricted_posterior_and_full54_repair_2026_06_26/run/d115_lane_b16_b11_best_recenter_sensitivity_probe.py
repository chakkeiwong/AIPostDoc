#!/usr/bin/env python3
"""D115-B16 diagnostic-only B11 best-point recenter sensitivity probe.

This node asks whether the B11 mixing blocker is mainly an initialization /
center-geometry problem. It reconstructs the full raw and transformed vector
at the best sampled point in the completed B11 backend and runs the same
bounded author-style DIME mechanics from that center.

It is not a mode optimizer and does not promote the sampled point as a final
parameter default.
"""

from __future__ import annotations

import argparse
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
OUTPUT = RUN / "output"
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
B11_RESULT = RUN / "d115_lane_b11_phiss8_active_update_dime_diagnostic_result.json"
B11_BACKEND = OUTPUT / "d115_lane_b11_phi0_rholk095_phiss8_dime_64w256.h5"
B15_RESULT = RUN / "d115_lane_b15_chain_geometry_drift_audit_result.json"

RESULT_JSON = RUN / "d115_lane_b16_b11_best_recenter_sensitivity_probe_result.json"
BEST_POINT_TSV = RUN / "d115_lane_b16_best_point_manifest.tsv"
SETUP_TSV = RUN / "d115_lane_b16_setup_summary.tsv"
STARTS_TSV = RUN / "d115_lane_b16_start_diagnostics.tsv"
SUMMARY_TSV = RUN / "d115_lane_b16_variant_summary.tsv"
WATCHED_TSV = RUN / "d115_lane_b16_watched_parameter_summary.tsv"
RHAT_TSV = RUN / "d115_lane_b16_split_rhat.tsv"
COORD_RHAT_TSV = RUN / "d115_lane_b16_coordinate_rhat.tsv"
ESS_TSV = RUN / "d115_lane_b16_rough_ess.tsv"
COMPARISON_TSV = RUN / "d115_lane_b16_comparison_summary.tsv"
NODE_CARD = NODE_CARDS / "d115_node_b16_b11_best_recenter_sensitivity_probe.md"

EXPECTED_NDIM = 45
DEFAULT_WALKERS = 64
DEFAULT_STEPS = 256
DEFAULT_RADIUS = 0.04
DEFAULT_SEED = 11516
VARIANT = "d115_lane_b16_b11_best_recenter_dime"
BACKEND_NAME = "d115_lane_b16_b11_best_recenter_dime"
PASS_RHAT_MAX = 1.20
PASS_MIN_ESS = 64.0
MATERIAL_RHAT_IMPROVEMENT = 0.05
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


def rough_ess_1d(values: np.ndarray, max_lag: int = 150) -> float:
    values = np.asarray(values, dtype=float)
    if values.ndim != 2:
        return math.nan
    n_steps, n_chains = values.shape
    if n_steps < 8 or n_chains < 2:
        return math.nan
    centered = values - np.nanmean(values, axis=0, keepdims=True)
    var0 = np.nanmean(centered * centered)
    if not math.isfinite(var0) or var0 <= 0:
        return math.nan
    rho_sum = 0.0
    for lag in range(1, min(max_lag, n_steps - 2) + 1):
        cov = np.nanmean(centered[:-lag, :] * centered[lag:, :])
        rho = float(cov / var0)
        if not math.isfinite(rho) or rho <= 0.0:
            break
        rho_sum += rho
    tau = max(1.0 + 2.0 * rho_sum, 1.0)
    return float((n_steps * n_chains) / tau)


def setup_model(d91):
    d91.LOCAL_YAML = B5_YAML
    d91.LOCAL_DATA = B5_DATA
    d91.LOCAL_MODE = B5_MODE
    d91.COMPAT_PATH = RUN / "d115_lane_b16_compatibility.tsv"
    d91.COMPAT_ROWS = []
    d91.install_numba_cache_shim()
    d91.install_compat_shims()
    d91.install_pydsge_symbol_shim()

    from pydsge import DSGE

    mod, loaded = d91.setup_model(DSGE)
    names = d91.prior_names(mod)
    raw_mode, projection_rows, projection_complete, projection_missing = d91.mode_projection(mod, names)
    if int(getattr(mod, "ndim")) != EXPECTED_NDIM or len(names) != EXPECTED_NDIM:
        raise RuntimeError(f"dimension gate failed: ndim={getattr(mod, 'ndim')} priors={len(names)}")
    if not projection_complete:
        raise RuntimeError(f"mode projection missing {projection_missing}")
    return mod, loaded, names, raw_mode


def reconstruct_b11_best(wrapper, names: list[str]) -> tuple[np.ndarray, np.ndarray, dict[str, Any]]:
    with h5py.File(B11_BACKEND, "r") as handle:
        coord_chain = np.asarray(handle["mcmc/chain"])
        log_prob = np.asarray(handle["mcmc/log_prob"])
    if coord_chain.shape[-1] != EXPECTED_NDIM:
        raise RuntimeError(f"B11 backend dimension mismatch: {coord_chain.shape}")
    if not np.isfinite(log_prob).all():
        raise RuntimeError("B11 backend contains nonfinite log probabilities")
    best_flat = int(np.nanargmax(log_prob.reshape(-1)))
    best_step, best_walker = np.unravel_index(best_flat, log_prob.shape)
    best_coord = np.asarray(coord_chain[best_step, best_walker, :], dtype=float)
    raw_chain, coord_series = wrapper.raw_chain_from_coord_chain(coord_chain)
    best_raw = np.asarray(raw_chain[best_step, best_walker, :], dtype=float)
    raw_lprob = float(wrapper.mod.lprob(best_raw, linear=True, verbose=False, lprob_seed="set"))
    target_lprob = float(wrapper.target(best_coord))
    manifest: dict[str, Any] = {
        "backend": rel(B11_BACKEND),
        "best_step": int(best_step),
        "best_walker": int(best_walker),
        "backend_log_prob": float(log_prob[best_step, best_walker]),
        "recomputed_raw_lprob": raw_lprob,
        "recomputed_target_lprob": target_lprob,
        "raw_coord_roundtrip_max_abs": float(np.nanmax(np.abs(wrapper.raw_to_coord(best_raw) - best_coord))),
    }
    rows: list[dict[str, Any]] = []
    for name in names:
        idx = names.index(name)
        rows.append(
            {
                "parameter": name,
                "best_raw": float(best_raw[idx]),
                "best_coord": float(best_coord[idx]),
            }
        )
    write_tsv(BEST_POINT_TSV, rows, ["parameter", "best_raw", "best_coord"])
    return best_raw, best_coord, manifest


def run_variant(d110, wrapper, ew, coord_center: np.ndarray, *, walkers: int, steps: int, radius: float, seed: int):
    import emcee

    starts, start_rows = d110.mode_centered_starts(wrapper, coord_center, target_n=walkers, radius=radius, seed=seed)
    if len(starts) != walkers:
        raise RuntimeError(f"{VARIANT} constructed only {len(starts)} finite starts out of {walkers}")

    backend_path = OUTPUT / f"{BACKEND_NAME}_{walkers}w{steps}.h5"
    if backend_path.exists():
        raise RuntimeError(f"artifact overwrite ambiguity: {backend_path} already exists")
    backend = emcee.backends.HDFBackend(str(backend_path))
    backend.reset(walkers, EXPECTED_NDIM)
    moves = ew.DIMEMove(aimh_prob=0.1, live_dangerously=True)
    sampler = emcee.EnsembleSampler(walkers, EXPECTED_NDIM, wrapper.target, moves=moves, backend=backend)
    sampler.run_mcmc(starts, steps, progress=True, skip_initial_state_check=True)

    with h5py.File(backend_path, "r") as handle:
        chain = np.asarray(handle["mcmc/chain"])
        log_prob = np.asarray(handle["mcmc/log_prob"])
        accepted = np.asarray(handle["mcmc/accepted"])

    raw_chain, coord_series = wrapper.raw_chain_from_coord_chain(chain)
    flat_raw = raw_chain.reshape(-1, raw_chain.shape[-1])
    flat_coord = chain.reshape(-1, chain.shape[-1])
    step_delta = np.diff(chain, axis=0)
    rhat_rows: list[dict[str, Any]] = []
    watched_rows: list[dict[str, Any]] = []
    ess_rows: list[dict[str, Any]] = []
    for idx, name in enumerate(wrapper.prior_names):
        series = raw_chain[:, :, idx]
        rhat = d110.split_rhat(series)
        ess = rough_ess_1d(series)
        rhat_rows.append({"variant": VARIANT, "parameter": name, "split_rhat": rhat})
        ess_rows.append({"variant": VARIANT, "parameter": name, "rough_ess": ess})
        if name in WATCHED_PARAMS:
            watched_rows.append(
                {
                    "variant": VARIANT,
                    "parameter": name,
                    "raw_mean": float(np.nanmean(series)),
                    "raw_sd": float(np.nanstd(series)),
                    "raw_min": float(np.nanmin(series)),
                    "raw_max": float(np.nanmax(series)),
                    "split_rhat": rhat,
                    "rough_ess": ess,
                }
            )
    coord_rows = [{"variant": VARIANT, "coordinate": name, "split_rhat": d110.split_rhat(series)} for name, series in coord_series.items()]
    finite_rhats = [row["split_rhat"] for row in rhat_rows if math.isfinite(row["split_rhat"])]
    finite_ess = [row["rough_ess"] for row in ess_rows if math.isfinite(row["rough_ess"])]
    top_rhat = sorted(rhat_rows, key=lambda row: row["split_rhat"] if math.isfinite(row["split_rhat"]) else -math.inf, reverse=True)[:12]
    low_ess = sorted(ess_rows, key=lambda row: row["rough_ess"] if math.isfinite(row["rough_ess"]) else math.inf)[:12]
    summary = {
        "variant": VARIANT,
        "backend_path": rel(backend_path),
        "backend_exists": backend_path.exists(),
        "backend_size_bytes": backend_path.stat().st_size if backend_path.exists() else 0,
        "chain_shape": list(chain.shape),
        "log_prob_finite_count": int(np.isfinite(log_prob).sum()),
        "log_prob_total_count": int(log_prob.size),
        "log_prob_all_finite": bool(np.isfinite(log_prob).all()),
        "log_prob_min": float(np.nanmin(log_prob)),
        "log_prob_max": float(np.nanmax(log_prob)),
        "accepted_moves": int(np.asarray(accepted).sum()),
        "acceptance_fraction": float(np.asarray(accepted).sum() / max(1, walkers * steps)),
        "mean_abs_delta_coord_per_step": float(np.nanmean(np.abs(step_delta))) if step_delta.size else math.nan,
        "coord_min": float(np.nanmin(flat_coord)),
        "coord_max": float(np.nanmax(flat_coord)),
        "raw_min": float(np.nanmin(flat_raw)),
        "raw_max": float(np.nanmax(flat_raw)),
        "split_rhat_max": max(finite_rhats) if finite_rhats else math.nan,
        "split_rhat_above_1p1_count": int(sum(1 for value in finite_rhats if value > 1.1)),
        "split_rhat_above_1p2_count": int(sum(1 for value in finite_rhats if value > PASS_RHAT_MAX)),
        "rough_ess_min": min(finite_ess) if finite_ess else math.nan,
        "rough_ess_below_gate_count": int(sum(1 for value in finite_ess if value < PASS_MIN_ESS)),
        "top_rhat_parameters": ",".join(row["parameter"] for row in top_rhat),
        "low_ess_parameters": ",".join(row["parameter"] for row in low_ess),
    }
    return summary, watched_rows, rhat_rows, coord_rows, ess_rows, start_rows


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--walkers", type=int, default=DEFAULT_WALKERS)
    parser.add_argument("--steps", type=int, default=DEFAULT_STEPS)
    parser.add_argument("--radius", type=float, default=DEFAULT_RADIUS)
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    args = parser.parse_args()

    started = time.time()
    for path in (RUN, OUTPUT, NODE_CARDS):
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D115-B16",
        "lane": "Lane B active lamb_cbl / full-54 repair",
        "objective": "diagnostic-only B11 best-point recenter sensitivity probe",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "runtime": {"walkers": args.walkers, "steps": args.steps, "radius": args.radius, "seed": args.seed},
        "pass_thresholds": {"split_rhat_max": PASS_RHAT_MAX, "rough_ess_min": PASS_MIN_ESS, "material_rhat_improvement": MATERIAL_RHAT_IMPROVEMENT},
        "non_claims": [
            "diagnostic_only_recenter",
            "not_an_optimized_mode",
            "not_a_final_parameter_default",
            "no_full_54_parameter_model",
            "no_active_lamb_cbl_repair",
            "no_posterior_validity_from_short_mechanics",
            "no_source_yaml_or_model_edit",
            "no_shock_extraction",
            "no_counterfactual",
            "no_final_bgs_truth",
        ],
    }
    try:
        missing = [str(path) for path in (D91_RUNNER, D110_RUNNER, B5_YAML, B5_DATA, B5_MODE, B8_RESULT, B11_RESULT, B11_BACKEND, B15_RESULT) if not path.exists()]
        if missing:
            result["verdict"] = "D115_B16_BLOCKED_MISSING_INPUTS"
            result["missing"] = missing
            return
        b8 = load_json(B8_RESULT)
        b11 = load_json(B11_RESULT)
        b15 = load_json(B15_RESULT)
        result["b8_verdict"] = b8.get("verdict")
        result["b11_verdict"] = b11.get("verdict")
        result["b15_verdict"] = b15.get("verdict")

        d91 = load_module(D91_RUNNER, "d115_b16_d91_runner")
        d110 = load_module(D110_RUNNER, "d115_b16_d110_runner")
        mod, loaded, names, raw_mode = setup_model(d91)

        from emcwrap.tools import get_prior as get_emc_prior
        import emcwrap as ew

        frozen, log_prior, bptrans, initv, bounds = get_emc_prior(mod.prior, verbose=False)
        wrapper = d110.DualSortedRootWrapper(mod=mod, bptrans=bptrans, prior_names=names, prior_specs=mod.prior)
        best_raw, best_coord, best_manifest = reconstruct_b11_best(wrapper, names)
        result["best_point_manifest"] = best_manifest
        result["best_point_tsv"] = rel(BEST_POINT_TSV)
        setup_row = {
            "yaml": rel(B5_YAML),
            "loaded_rows": int(getattr(loaded, "shape", [0])[0]) if getattr(loaded, "shape", None) else 0,
            "ndim": int(getattr(mod, "ndim")),
            "n_priors": len(names),
            "best_step": best_manifest["best_step"],
            "best_walker": best_manifest["best_walker"],
            "best_backend_log_prob": best_manifest["backend_log_prob"],
            "best_recomputed_raw_lprob": best_manifest["recomputed_raw_lprob"],
            "best_recomputed_target_lprob": best_manifest["recomputed_target_lprob"],
            "roundtrip_max_abs": best_manifest["raw_coord_roundtrip_max_abs"],
            "prior_names": ",".join(names),
        }
        write_tsv(SETUP_TSV, [setup_row], list(setup_row.keys()))
        result["setup"] = setup_row
        if not all(math.isfinite(float(setup_row[key])) for key in ["best_backend_log_prob", "best_recomputed_raw_lprob", "best_recomputed_target_lprob", "roundtrip_max_abs"]):
            result["verdict"] = "D115_B16_BLOCKED_NONFINITE_RECONSTRUCTED_BEST_POINT"
            return

        summary, watched_rows, rhat_rows, coord_rows, ess_rows, start_rows = run_variant(
            d110,
            wrapper,
            ew,
            best_coord,
            walkers=args.walkers,
            steps=args.steps,
            radius=args.radius,
            seed=args.seed,
        )
        write_tsv(SUMMARY_TSV, [summary], list(summary.keys()))
        write_tsv(WATCHED_TSV, watched_rows, ["variant", "parameter", "raw_mean", "raw_sd", "raw_min", "raw_max", "split_rhat", "rough_ess"])
        write_tsv(RHAT_TSV, rhat_rows, ["variant", "parameter", "split_rhat"])
        write_tsv(COORD_RHAT_TSV, coord_rows, ["variant", "coordinate", "split_rhat"])
        write_tsv(ESS_TSV, ess_rows, ["variant", "parameter", "rough_ess"])
        write_tsv(
            STARTS_TSV,
            start_rows,
            [
                "variant",
                "seed",
                "radius",
                "attempt_index",
                "accepted_start_index",
                "finite",
                "status",
                "raw_logprob",
                "log_jacobian",
                "target_logprob",
                "bond_root_high",
                "bond_root_low",
                "capital_root_high",
                "capital_root_low",
                "coord_min",
                "coord_max",
                "coord_distance_from_mode",
            ],
        )
        b8_summary = b8.get("summary", {}) or {}
        b11_summary = b11.get("summary", {}) or {}
        b8_rhat = float(b8_summary.get("split_rhat_max", math.nan))
        b11_rhat = float(b11_summary.get("split_rhat_max", math.nan))
        b11_ess = float(b11_summary.get("rough_ess_min", math.nan))
        finite_and_moved = summary["log_prob_all_finite"] and summary["accepted_moves"] > 0
        rhat_pass = math.isfinite(summary["split_rhat_max"]) and summary["split_rhat_max"] <= PASS_RHAT_MAX
        ess_pass = math.isfinite(summary["rough_ess_min"]) and summary["rough_ess_min"] >= PASS_MIN_ESS
        material_vs_b11 = math.isfinite(b11_rhat) and summary["split_rhat_max"] <= b11_rhat - MATERIAL_RHAT_IMPROVEMENT
        material_vs_b8 = math.isfinite(b8_rhat) and summary["split_rhat_max"] <= b8_rhat - MATERIAL_RHAT_IMPROVEMENT
        comparison = {
            "b8_split_rhat_max": b8_rhat,
            "b11_split_rhat_max": b11_rhat,
            "b16_split_rhat_max": summary["split_rhat_max"],
            "b16_minus_b11_split_rhat_max": summary["split_rhat_max"] - b11_rhat if math.isfinite(b11_rhat) else math.nan,
            "b16_minus_b8_split_rhat_max": summary["split_rhat_max"] - b8_rhat if math.isfinite(b8_rhat) else math.nan,
            "b11_rough_ess_min": b11_ess,
            "b16_rough_ess_min": summary["rough_ess_min"],
            "b11_acceptance_fraction": b11_summary.get("acceptance_fraction", math.nan),
            "b16_acceptance_fraction": summary["acceptance_fraction"],
            "b11_log_prob_max": b11_summary.get("log_prob_max", math.nan),
            "b16_log_prob_max": summary["log_prob_max"],
            "finite_and_moved": finite_and_moved,
            "rhat_pass": rhat_pass,
            "ess_pass": ess_pass,
            "material_rhat_improvement_vs_b11": material_vs_b11,
            "material_rhat_improvement_vs_b8": material_vs_b8,
            "primary_gate_pass": finite_and_moved and rhat_pass and ess_pass,
        }
        write_tsv(COMPARISON_TSV, [comparison], list(comparison.keys()))
        result["summary"] = summary
        result["comparison"] = comparison
        result["artifacts"] = {
            "summary_tsv": rel(SUMMARY_TSV),
            "watched_tsv": rel(WATCHED_TSV),
            "rhat_tsv": rel(RHAT_TSV),
            "coordinate_rhat_tsv": rel(COORD_RHAT_TSV),
            "ess_tsv": rel(ESS_TSV),
            "starts_tsv": rel(STARTS_TSV),
            "comparison_tsv": rel(COMPARISON_TSV),
        }
        if comparison["primary_gate_pass"]:
            result["verdict"] = "D115_B16_B11_BEST_RECENTER_DIAGNOSTICALLY_ACCEPTED"
            result["next_frontier"] = "D115_B17_CONFIRMATORY_RECENTERED_POSTERIOR_RUNG_OR_DOC_GATE_REVIEW"
        elif finite_and_moved and (material_vs_b11 or material_vs_b8):
            result["verdict"] = "D115_B16_RECENTER_PROBE_IMPROVES_BUT_STILL_MIXING_BLOCKED"
            result["next_frontier"] = "D115_B17_BOUNDED_METHOD_GEOMETRY_FOLLOWUP"
        elif finite_and_moved:
            result["verdict"] = "D115_B16_RECENTER_PROBE_RUNNABLE_BUT_STILL_METHOD_GEOMETRY_BLOCKED"
            result["next_frontier"] = "D115_PHASE_CLOSE_METHOD_GEOMETRY_BLOCKER"
        else:
            result["verdict"] = "D115_B16_RECENTER_PROBE_RUNTIME_BLOCKED"
            result["next_frontier"] = "LANE_B_EXPAND_NOW_B16_RUNTIME_REPAIR"

        NODE_CARD.write_text(
            "# D115 Node B16: B11 Best-Point Recenter Sensitivity Probe\n\n"
            f"Verdict: `{result['verdict']}`.\n\n"
            f"Best sampled B11 point: step `{best_manifest['best_step']}`, walker `{best_manifest['best_walker']}`.\n\n"
            f"Max split R-hat: `{summary['split_rhat_max']}`. Rough min ESS: `{summary['rough_ess_min']}`.\n\n"
            "This is diagnostic-only recentering. It does not certify posterior validity, "
            "an optimized mode, final defaults, active `lamb_cbl` repair, full-54 BGS truth, "
            "shock extraction, or counterfactual readiness.\n",
            encoding="utf-8",
        )
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "d115_b16", exc)
        result["verdict"] = "D115_B16_RUNTIME_BLOCKED_WITH_EXACT_REASON"
        result["next_frontier"] = "LANE_B_EXPAND_NOW_B16_REPAIR"
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
