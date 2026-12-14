#!/usr/bin/env python3
"""D132 thread-limited B16 full/shock long-replicate diagnostic.

This runner reuses the D117-B2 B16 setup and the D125 thread-limited
replicate pattern. It is a bounded diagnostic only: passing this script can
support a report candidate with limits, but cannot certify active lamb_cbl,
full BGS truth, posterior convergence, shock extraction, or counterfactuals.
"""

from __future__ import annotations

import argparse
import csv
import importlib.util
import json
import math
import multiprocessing as mp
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
OUTPUT = RUN / "output"
NODE_CARDS = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D91 = FOUNDATION / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26"
D110 = FOUNDATION / "bgs_d110_d107_confirmatory_longer_protocol_2026_06_26"
D115 = FOUNDATION / "bgs_d115_dual_lane_restricted_posterior_and_full54_repair_2026_06_26"
D117 = FOUNDATION / "bgs_d117_ensemble_diagnostic_contract_and_independent_replicate_preflight_2026_06_27"
D125 = FOUNDATION / "bgs_d125_thread_limited_runtime_acceleration_and_contract_decision_2026_06_27"
D131 = FOUNDATION / "bgs_d131_active_cbl_full54_continuation_2026_06_27"

D91_RUNNER = D91 / "run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
D110_RUNNER = D110 / "run/d110_d107_confirmatory_longer_protocol.py"
D117_A1_RESULT = D117 / "run/d117_a1_ensemble_diagnostic_contract_audit_result.json"
D117_B2_RESULT = D117 / "run/d117_b2_b16_independent_replicate_preflight_result.json"
D125_COMPARISON = D125 / "run/d125_two_long_replicate_comparison_result.json"
D131_NODE_TABLE = D131 / "run/d131_cbl_five_object_node_table.tsv"

B5_YAML = D115 / "local_inputs/bgs_rnk_exo_l68a_d75d_d115_b5_sw_prior_center_coupling.yaml"
B5_DATA = D115 / "local_inputs/BGS_est_data_d115_lane_b5.csv"
B5_MODE = D115 / "local_inputs/d115_lane_b5_d75d_mode.mat"
B16_BACKEND = D115 / "run/output/d115_lane_b16_b11_best_recenter_dime_64w256.h5"
B16_RESULT = D115 / "run/d115_lane_b16_b11_best_recenter_sensitivity_probe_result.json"

EXPECTED_NDIM = 45
PASS_MIN_ACCEPTANCE = 0.05
MIN_NSTEPS_OVER_50TAU_REPORTABLE = 0.50
MIN_NSTEPS_OVER_50TAU_STRONG = 1.00
MAX_WATCHED_MEDIAN_SPREAD_SD = 2.5
MAX_BEST_LOG_PROB_SPREAD = 10.0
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

RESULT_JSON = RUN / "d132_b16_thread_limited_long_replicate_result.json"
REPLICATE_TSV = RUN / "d132_b16_thread_limited_replicate_summary.tsv"
PARAM_TSV = RUN / "d132_b16_thread_limited_parameter_summary.tsv"
WATCHED_TSV = RUN / "d132_b16_thread_limited_watched_spread_summary.tsv"
POOLED_TSV = RUN / "d132_b16_thread_limited_pooled_parameter_summary.tsv"
NODE_CARD = NODE_CARDS / "d132_node_b16_thread_limited_long_replicate.md"

GLOBAL_WRAPPER: Any | None = None


def install_global_wrapper(wrapper: Any) -> None:
    global GLOBAL_WRAPPER
    GLOBAL_WRAPPER = wrapper


def pool_target_value(point: np.ndarray) -> float:
    if GLOBAL_WRAPPER is None:
        raise RuntimeError("GLOBAL_WRAPPER is not installed")
    return float(GLOBAL_WRAPPER.target(point))


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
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


def setup_wrapper(d91, d110):
    d91.LOCAL_YAML = B5_YAML
    d91.LOCAL_DATA = B5_DATA
    d91.LOCAL_MODE = B5_MODE
    d91.COMPAT_PATH = RUN / "d132_compatibility.tsv"
    d91.COMPAT_ROWS = []
    d91.install_numba_cache_shim()
    d91.install_compat_shims()
    d91.install_pydsge_symbol_shim()

    from emcwrap.tools import get_prior as get_emc_prior
    from pydsge import DSGE

    mod, loaded = d91.setup_model(DSGE)
    names = d91.prior_names(mod)
    raw_mode, _projection_rows, projection_complete, projection_missing = d91.mode_projection(mod, names)
    if int(getattr(mod, "ndim")) != EXPECTED_NDIM or len(names) != EXPECTED_NDIM or not projection_complete:
        raise RuntimeError(f"setup gate failed: ndim={getattr(mod, 'ndim')} names={len(names)} missing={projection_missing}")
    _frozen, _log_prior, bptrans, _initv, _bounds = get_emc_prior(mod.prior, verbose=False)
    wrapper = d110.DualSortedRootWrapper(mod=mod, bptrans=bptrans, prior_names=names, prior_specs=mod.prior)
    return wrapper, names, loaded, raw_mode


def reconstruct_b16_center(wrapper) -> tuple[np.ndarray, dict[str, Any]]:
    with h5py.File(B16_BACKEND, "r") as handle:
        coord_chain = np.asarray(handle["mcmc/chain"])
        log_prob = np.asarray(handle["mcmc/log_prob"])
    if coord_chain.shape[-1] != EXPECTED_NDIM or not np.isfinite(log_prob).all():
        raise RuntimeError(f"B16 backend failed finite/dimension gate: {coord_chain.shape}")
    flat = int(np.nanargmax(log_prob.reshape(-1)))
    step, walker = np.unravel_index(flat, log_prob.shape)
    center = np.asarray(coord_chain[step, walker, :], dtype=float)
    return center, {
        "best_step": int(step),
        "best_walker": int(walker),
        "best_log_prob": float(log_prob[step, walker]),
        "target_at_center": float(wrapper.target(center)),
        "source_backend": rel(B16_BACKEND),
    }


def active_hdf_steps(path: Path, fallback_steps: int) -> int:
    if not path.exists():
        return 0
    with h5py.File(path, "r") as handle:
        return int(handle["mcmc"].attrs.get("iteration", fallback_steps))


def run_replicate(
    d110,
    wrapper,
    ew,
    center: np.ndarray,
    names: list[str],
    *,
    seed: int,
    walkers: int,
    steps: int,
    radius: float,
    aimh_prob: float,
    processes: int,
    label: str,
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    import emcee

    starts, _start_rows = d110.mode_centered_starts(wrapper, center, target_n=walkers, radius=radius, seed=seed)
    if len(starts) != walkers:
        raise RuntimeError(f"seed {seed} constructed only {len(starts)} finite starts")

    backend_path = OUTPUT / f"{label}_seed{seed}_{walkers}w{steps}_{processes}p.h5"
    if backend_path.exists():
        raise RuntimeError(f"artifact overwrite ambiguity: {backend_path}")
    backend = emcee.backends.HDFBackend(str(backend_path))
    backend.reset(walkers, EXPECTED_NDIM)

    install_global_wrapper(wrapper)
    moves = ew.DIMEMove(aimh_prob=aimh_prob, live_dangerously=True)
    pool_obj = mp.get_context("fork").Pool(processes=processes)
    started = time.perf_counter()
    try:
        sampler = emcee.EnsembleSampler(
            walkers,
            EXPECTED_NDIM,
            pool_target_value,
            moves=moves,
            backend=backend,
            pool=pool_obj,
        )
        sampler.run_mcmc(starts, steps, progress=False, skip_initial_state_check=True)
    finally:
        pool_obj.close()
        pool_obj.join()
    elapsed = time.perf_counter() - started

    active_steps = active_hdf_steps(backend_path, steps)
    with h5py.File(backend_path, "r") as handle:
        chain = np.asarray(handle["mcmc/chain"][:active_steps])
        log_prob = np.asarray(handle["mcmc/log_prob"][:active_steps])
        accepted = np.asarray(handle["mcmc/accepted"][:active_steps])

    raw_chain, _coord_series = wrapper.raw_chain_from_coord_chain(chain)
    param_rows: list[dict[str, Any]] = []
    tau_values: list[float] = []
    for idx, name in enumerate(names):
        series = raw_chain[:, :, idx]
        tau = rough_integrated_time(series)
        tau_values.append(tau)
        param_rows.append(
            {
                "label": label,
                "seed": seed,
                "parameter": name,
                "mean": float(np.nanmean(series)),
                "sd": float(np.nanstd(series)),
                "q01": float(np.nanquantile(series, 0.01)),
                "q05": float(np.nanquantile(series, 0.05)),
                "q50": float(np.nanquantile(series, 0.50)),
                "q95": float(np.nanquantile(series, 0.95)),
                "q99": float(np.nanquantile(series, 0.99)),
                "rough_tau": tau,
                "nsteps_over_50tau": float(active_steps / (50.0 * tau)) if math.isfinite(tau) and tau > 0 else math.nan,
            }
        )
    finite_tau = [value for value in tau_values if math.isfinite(value) and value > 0]
    summary = {
        "label": label,
        "seed": seed,
        "walkers": walkers,
        "steps_requested": steps,
        "active_steps": active_steps,
        "processes": processes,
        "radius": radius,
        "aimh_prob": aimh_prob,
        "backend": rel(backend_path),
        "elapsed_seconds": elapsed,
        "seconds_per_step": elapsed / max(1, active_steps),
        "chain_shape": json.dumps(list(chain.shape)),
        "log_prob_all_finite": bool(np.isfinite(log_prob).all()),
        "log_prob_min": float(np.nanmin(log_prob)),
        "log_prob_q01": float(np.nanquantile(log_prob, 0.01)),
        "log_prob_q05": float(np.nanquantile(log_prob, 0.05)),
        "log_prob_q50": float(np.nanquantile(log_prob, 0.50)),
        "log_prob_q95": float(np.nanquantile(log_prob, 0.95)),
        "log_prob_q99": float(np.nanquantile(log_prob, 0.99)),
        "log_prob_max": float(np.nanmax(log_prob)),
        "accepted_moves": int(np.asarray(accepted).sum()),
        "acceptance_fraction": float(np.asarray(accepted).sum() / max(1, log_prob.size)),
        "rough_tau_min": min(finite_tau) if finite_tau else math.nan,
        "rough_tau_max": max(finite_tau) if finite_tau else math.nan,
        "min_nsteps_over_50tau": min((active_steps / (50.0 * value) for value in finite_tau), default=math.nan),
    }
    return summary, param_rows


def watched_spread(param_rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    by_param: dict[str, list[dict[str, Any]]] = {}
    for row in param_rows:
        by_param.setdefault(str(row["parameter"]), []).append(row)
    for name in WATCHED_PARAMS:
        items = by_param.get(name, [])
        if len(items) < 2:
            continue
        medians = np.asarray([float(row["q50"]) for row in items], dtype=float)
        widths = np.asarray([max(float(row["sd"]), 1e-12) for row in items], dtype=float)
        pooled_sd = float(np.sqrt(np.nanmean(widths * widths)))
        median_spread = float(np.nanmax(medians) - np.nanmin(medians))
        rows.append(
            {
                "parameter": name,
                "replicates": len(items),
                "median_min": float(np.nanmin(medians)),
                "median_max": float(np.nanmax(medians)),
                "median_spread": median_spread,
                "pooled_sd": pooled_sd,
                "median_spread_over_pooled_sd": median_spread / pooled_sd if pooled_sd > 0 else math.inf,
                "replicate_medians": ",".join(f"{value:.8g}" for value in medians),
            }
        )
    return sorted(rows, key=lambda row: float(row["median_spread_over_pooled_sd"]), reverse=True)


def pooled_parameter_summary(param_rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    by_param: dict[str, list[dict[str, Any]]] = {}
    for row in param_rows:
        by_param.setdefault(str(row["parameter"]), []).append(row)
    for name, items in sorted(by_param.items()):
        means = np.asarray([float(row["mean"]) for row in items], dtype=float)
        medians = np.asarray([float(row["q50"]) for row in items], dtype=float)
        sds = np.asarray([float(row["sd"]) for row in items], dtype=float)
        tau = np.asarray([float(row["rough_tau"]) for row in items], dtype=float)
        ratios = np.asarray([float(row["nsteps_over_50tau"]) for row in items], dtype=float)
        rows.append(
            {
                "parameter": name,
                "replicates": len(items),
                "mean_of_means": float(np.nanmean(means)),
                "mean_of_medians": float(np.nanmean(medians)),
                "mean_sd": float(np.nanmean(sds)),
                "min_q05": float(np.nanmin([float(row["q05"]) for row in items])),
                "max_q95": float(np.nanmax([float(row["q95"]) for row in items])),
                "max_rough_tau": float(np.nanmax(tau)),
                "min_nsteps_over_50tau": float(np.nanmin(ratios)),
            }
        )
    return rows


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--walkers", type=int, default=64)
    parser.add_argument("--steps", type=int, default=8192)
    parser.add_argument("--seed", type=int, default=13211)
    parser.add_argument("--processes", type=int, default=4)
    parser.add_argument("--radius", type=float, default=0.06)
    parser.add_argument("--aimh-prob", type=float, default=0.10)
    parser.add_argument("--label", default="d132_b16_long")
    parser.add_argument("--merge-existing", nargs="*", default=[])
    args = parser.parse_args()

    started = time.time()
    for path in (RUN, OUTPUT, NODE_CARDS):
        path.mkdir(parents=True, exist_ok=True)

    result: dict[str, Any] = {
        "phase": "D132",
        "objective": "thread-limited B16 full/shock long-replicate diagnostic",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "env_threads": {
            "OMP_NUM_THREADS": os.environ.get("OMP_NUM_THREADS", "NA"),
            "OPENBLAS_NUM_THREADS": os.environ.get("OPENBLAS_NUM_THREADS", "NA"),
            "MKL_NUM_THREADS": os.environ.get("MKL_NUM_THREADS", "NA"),
            "NUMEXPR_NUM_THREADS": os.environ.get("NUMEXPR_NUM_THREADS", "NA"),
        },
        "runtime": vars(args),
        "non_claims": [
            "b16_full_shock_candidate_only",
            "no_active_lamb_cbl_repair",
            "no_full_54_section5_truth",
            "no_posterior_convergence",
            "no_shock_extraction",
            "no_counterfactual",
            "no_qe_cbl_headline_replication",
            "no_final_unique_bgs_truth",
        ],
        "pass_thresholds": {
            "min_acceptance_fraction": PASS_MIN_ACCEPTANCE,
            "min_nsteps_over_50tau_reportable": MIN_NSTEPS_OVER_50TAU_REPORTABLE,
            "min_nsteps_over_50tau_strong": MIN_NSTEPS_OVER_50TAU_STRONG,
            "max_watched_median_spread_over_pooled_sd": MAX_WATCHED_MEDIAN_SPREAD_SD,
            "max_best_log_prob_spread": MAX_BEST_LOG_PROB_SPREAD,
        },
    }
    try:
        required = [
            D91_RUNNER,
            D110_RUNNER,
            D117_A1_RESULT,
            D117_B2_RESULT,
            D125_COMPARISON,
            D131_NODE_TABLE,
            B5_YAML,
            B5_DATA,
            B5_MODE,
            B16_BACKEND,
            B16_RESULT,
        ]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result["verdict"] = "D132_BLOCKED_MISSING_INPUTS"
            result["missing_inputs"] = missing
            return

        d117_a1 = load_json(D117_A1_RESULT)
        d117_b2 = load_json(D117_B2_RESULT)
        if d117_a1.get("verdict") != "D117_A1_WALKER_RHAT_GATE_DEMOTED_TO_EXPLANATORY_ONLY":
            result["verdict"] = "D132_BLOCKED_D117_CONTRACT_NOT_REPAIRED"
            result["d117_a1_verdict"] = d117_a1.get("verdict")
            return
        if d117_b2.get("verdict") != "D117_B2_B16_REPLICATE_PREFLIGHT_NOMINATES_LONGER_REPLACEMENT_PROTOCOL":
            result["verdict"] = "D132_BLOCKED_B16_PREFLIGHT_DID_NOT_NOMINATE_LONGER_PROTOCOL"
            result["d117_b2_verdict"] = d117_b2.get("verdict")
            return

        d91 = load_module(D91_RUNNER, "d132_d91")
        d110 = load_module(D110_RUNNER, "d132_d110")
        wrapper, names, loaded, raw_mode = setup_wrapper(d91, d110)
        center, center_manifest = reconstruct_b16_center(wrapper)

        import emcwrap as ew

        replicate_rows: list[dict[str, Any]] = []
        param_rows: list[dict[str, Any]] = []
        for existing in args.merge_existing:
            existing_path = Path(existing)
            if not existing_path.is_absolute():
                existing_path = ROOT / existing_path
            payload = load_json(existing_path)
            summary = payload.get("replicate_summary")
            if not isinstance(summary, dict):
                raise RuntimeError(f"missing replicate_summary in merge file {existing_path}")
            replicate_rows.append(summary)
            param_path = payload.get("artifacts", {}).get("parameter_tsv", "")
            if param_path:
                p = ROOT / param_path
                with p.open("r", encoding="utf-8", newline="") as handle:
                    param_rows.extend(list(csv.DictReader(handle, delimiter="\t")))

        summary, rows = run_replicate(
            d110,
            wrapper,
            ew,
            center,
            names,
            seed=args.seed,
            walkers=args.walkers,
            steps=args.steps,
            radius=args.radius,
            aimh_prob=args.aimh_prob,
            processes=args.processes,
            label=args.label,
        )
        replicate_rows.append(summary)
        param_rows.extend(rows)

        write_tsv(REPLICATE_TSV, replicate_rows, list(replicate_rows[0].keys()))
        write_tsv(
            PARAM_TSV,
            param_rows,
            ["label", "seed", "parameter", "mean", "sd", "q01", "q05", "q50", "q95", "q99", "rough_tau", "nsteps_over_50tau"],
        )

        spread_rows = watched_spread(param_rows)
        pooled_rows = pooled_parameter_summary(param_rows)
        if spread_rows:
            write_tsv(
                WATCHED_TSV,
                spread_rows,
                ["parameter", "replicates", "median_min", "median_max", "median_spread", "pooled_sd", "median_spread_over_pooled_sd", "replicate_medians"],
            )
        if pooled_rows:
            write_tsv(
                POOLED_TSV,
                pooled_rows,
                ["parameter", "replicates", "mean_of_means", "mean_of_medians", "mean_sd", "min_q05", "max_q95", "max_rough_tau", "min_nsteps_over_50tau"],
            )

        finite_moving = all(row["log_prob_all_finite"] and int(row["accepted_moves"]) > 0 for row in replicate_rows)
        acceptance_ok = all(float(row["acceptance_fraction"]) >= PASS_MIN_ACCEPTANCE for row in replicate_rows)
        tau_reportable = all(
            math.isfinite(float(row["min_nsteps_over_50tau"])) and float(row["min_nsteps_over_50tau"]) >= MIN_NSTEPS_OVER_50TAU_REPORTABLE
            for row in replicate_rows
        )
        tau_strong = all(
            math.isfinite(float(row["min_nsteps_over_50tau"])) and float(row["min_nsteps_over_50tau"]) >= MIN_NSTEPS_OVER_50TAU_STRONG
            for row in replicate_rows
        )
        worst_spread = max((float(row["median_spread_over_pooled_sd"]) for row in spread_rows), default=math.nan)
        spread_ok = (len(replicate_rows) < 2) or (math.isfinite(worst_spread) and worst_spread <= MAX_WATCHED_MEDIAN_SPREAD_SD)
        best_log_prob_spread = float(max(row["log_prob_max"] for row in replicate_rows) - min(row["log_prob_max"] for row in replicate_rows))
        logprob_ok = best_log_prob_spread <= MAX_BEST_LOG_PROB_SPREAD

        result["setup"] = {
            "loaded_rows": int(getattr(loaded, "shape", [0])[0]) if getattr(loaded, "shape", None) else 0,
            "ndim": EXPECTED_NDIM,
            "n_priors": len(names),
            "raw_mode_logprob": float(wrapper.mod.lprob(raw_mode, linear=True, verbose=False, lprob_seed="set")),
            "center_manifest": center_manifest,
            "d117_b2_baseline_verdict": d117_b2.get("verdict"),
        }
        result["replicate_summary"] = summary
        result["replicate_summaries"] = replicate_rows
        result["top_watched_spreads"] = spread_rows[:15]
        result["decision"] = {
            "replicate_count": len(replicate_rows),
            "finite_moving": finite_moving,
            "acceptance_ok": acceptance_ok,
            "tau_reportable": tau_reportable,
            "tau_strong": tau_strong,
            "watched_spread_ok": spread_ok,
            "logprob_neighborhood_ok": logprob_ok,
            "worst_watched_median_spread_over_pooled_sd": worst_spread,
            "best_log_prob_spread": best_log_prob_spread,
            "b16_report_support": len(replicate_rows) >= 2 and finite_moving and acceptance_ok and tau_reportable and spread_ok and logprob_ok,
            "posterior_validity_support": len(replicate_rows) >= 2 and finite_moving and acceptance_ok and tau_strong and spread_ok and logprob_ok,
            "second_independent_replicate_required_for_report_gate": len(replicate_rows) < 2 and args.steps >= 8192 and finite_moving and acceptance_ok and tau_reportable,
        }
        result["artifacts"] = {
            "replicate_tsv": rel(REPLICATE_TSV),
            "parameter_tsv": rel(PARAM_TSV),
            "watched_tsv": rel(WATCHED_TSV) if spread_rows else "none",
            "pooled_tsv": rel(POOLED_TSV) if pooled_rows else "none",
            "backend": summary["backend"],
        }

        if args.steps < 8192:
            result["verdict"] = "D132_B16_THREAD_LIMITED_SMOKE_PASS" if finite_moving and acceptance_ok else "D132_B16_THREAD_LIMITED_SMOKE_BLOCKED"
            result["next_frontier"] = "D132_FIRST_LONG_REPLICATE" if finite_moving and acceptance_ok else "D132_LOCALIZE_SMOKE_FAILURE"
        elif result["decision"]["b16_report_support"]:
            result["verdict"] = "D132_B16_LONG_REPLICATES_SUPPORT_REPORT_CANDIDATE_WITH_LIMITS"
            result["next_frontier"] = "D132_WRITE_COMPARISON_REPORT_AND_FINAL_GATE_REVIEW"
        elif result["decision"]["second_independent_replicate_required_for_report_gate"]:
            result["verdict"] = "D132_FIRST_B16_LONG_REPLICATE_REPORTABLE_PASS_SECOND_REPLICATE_REQUIRED"
            result["next_frontier"] = "D132_SECOND_INDEPENDENT_B16_LONG_REPLICATE"
        elif finite_moving and acceptance_ok:
            if not tau_reportable:
                result["verdict"] = "D132_B16_LONG_REPLICATE_COHERENT_BUT_TAU_REPORTABILITY_BLOCKED"
                result["next_frontier"] = "D132_TAU_BUDGET_EXTENSION_OR_KEEP_RESTRICTED_ENDPOINT"
            else:
                result["verdict"] = "D132_B16_LONG_REPLICATE_COHERENT_BUT_REPORT_GATE_BLOCKED"
                result["next_frontier"] = "D132_LOCALIZE_SPREAD_OR_LOGPROB_FAILURE"
        else:
            result["verdict"] = "D132_B16_LONG_REPLICATE_COHERENCE_BLOCKED"
            result["next_frontier"] = "D132_LOCALIZE_COHERENCE_FAILURE"
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D132_RUNTIME_BLOCKED_WITH_EXACT_REASON"
        result["next_frontier"] = "D132_REPAIR_OR_CLOSE_RUNTIME_BLOCKER"
        result["error_type"] = type(exc).__name__
        result["error"] = str(exc)
        result["traceback_tail"] = traceback.format_exc().splitlines()[-100:]
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        NODE_CARD.write_text(
            "# D132 Node: B16 Thread-Limited Long Replicate\n\n"
            f"Verdict: `{result.get('verdict', 'UNKNOWN')}`.\n\n"
            f"Next frontier: `{result.get('next_frontier', 'UNKNOWN')}`.\n\n"
            "This node tests the D115-B16 full/shock candidate under the repaired D117 diagnostic contract. "
            "It does not certify active `lamb_cbl`, full Section 5 BGS truth, posterior convergence, "
            "shock extraction, counterfactual readiness, or QE/CBL headline replication.\n",
            encoding="utf-8",
        )


if __name__ == "__main__":
    main()
