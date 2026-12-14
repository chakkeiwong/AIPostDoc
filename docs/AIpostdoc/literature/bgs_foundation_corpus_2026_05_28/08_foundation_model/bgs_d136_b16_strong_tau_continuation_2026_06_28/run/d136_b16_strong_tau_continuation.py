#!/usr/bin/env python3
"""D136 append-only continuation of the D132 B16 chains.

This script preserves the D132 HDF backends as read-only inputs, appends new
samples into D136-local HDF backends, and analyzes old + new samples as one
seed-specific chain. Passing this diagnostic can strengthen the B16 posterior
diagnostic gate, but it cannot certify active lamb_cbl repair, full Section 5
BGS truth, shock extraction, counterfactual readiness, or unique BGS truth.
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

D132 = FOUNDATION / "bgs_d132_b16_full_shock_long_replicate_protocol_2026_06_27"
D132_RUNNER = D132 / "run/d132_b16_thread_limited_long_replicate.py"
D132_RESULT = D132 / "run/d132_b16_thread_limited_long_replicate_result.json"

EXPECTED_NDIM = 45
PASS_MIN_ACCEPTANCE = 0.05
MIN_NSTEPS_OVER_50TAU_STRONG = 1.0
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

SEED_BACKENDS = {
    13221: D132 / "run/output/d132_b16_tau_ext1_64w12288_4p_seed13221_64w12288_4p.h5",
    13222: D132 / "run/output/d132_b16_tau_ext2_64w12288_4p_seed13222_64w12288_4p.h5",
}

RESULT_JSON = RUN / "d136_b16_strong_tau_continuation_result.json"
COMBINED_TSV = RUN / "d136_b16_combined_replicate_summary.tsv"
PARAM_TSV = RUN / "d136_b16_combined_parameter_summary.tsv"
WATCHED_TSV = RUN / "d136_b16_watched_spread_summary.tsv"
POOLED_TSV = RUN / "d136_b16_pooled_parameter_summary.tsv"
NODE_CARD = NODE_CARDS / "d136_node_b16_strong_tau_continuation.md"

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


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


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


def active_hdf_steps(path: Path) -> int:
    with h5py.File(path, "r") as handle:
        return int(handle["mcmc"].attrs["iteration"])


def read_backend(path: Path) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    steps = active_hdf_steps(path)
    with h5py.File(path, "r") as handle:
        chain = np.asarray(handle["mcmc/chain"][:steps])
        log_prob = np.asarray(handle["mcmc/log_prob"][:steps])
        accepted = np.asarray(handle["mcmc/accepted"][:steps])
    if chain.ndim != 3 or chain.shape[-1] != EXPECTED_NDIM:
        raise RuntimeError(f"backend dimension mismatch: {path} has {chain.shape}")
    return chain, log_prob, accepted


def summarize_chain(
    d132,
    wrapper,
    names: list[str],
    *,
    seed: int,
    old_backend: Path,
    new_backend: Path,
    label: str,
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    old_chain, old_log_prob, old_accepted = read_backend(old_backend)
    new_chain, new_log_prob, new_accepted = read_backend(new_backend)
    combined_chain = np.concatenate([old_chain, new_chain], axis=0)
    combined_log_prob = np.concatenate([old_log_prob, new_log_prob], axis=0)
    combined_accepted = np.concatenate([old_accepted, new_accepted], axis=0)
    raw_chain, _coord_series = wrapper.raw_chain_from_coord_chain(combined_chain)

    param_rows: list[dict[str, Any]] = []
    tau_values: list[float] = []
    active_steps = int(combined_chain.shape[0])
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
        "old_backend": rel(old_backend),
        "new_backend": rel(new_backend),
        "old_steps": int(old_chain.shape[0]),
        "new_steps": int(new_chain.shape[0]),
        "active_steps": active_steps,
        "chain_shape": json.dumps(list(combined_chain.shape)),
        "log_prob_all_finite": bool(np.isfinite(combined_log_prob).all()),
        "log_prob_min": float(np.nanmin(combined_log_prob)),
        "log_prob_q01": float(np.nanquantile(combined_log_prob, 0.01)),
        "log_prob_q05": float(np.nanquantile(combined_log_prob, 0.05)),
        "log_prob_q50": float(np.nanquantile(combined_log_prob, 0.50)),
        "log_prob_q95": float(np.nanquantile(combined_log_prob, 0.95)),
        "log_prob_q99": float(np.nanquantile(combined_log_prob, 0.99)),
        "log_prob_max": float(np.nanmax(combined_log_prob)),
        "accepted_moves": int(np.asarray(combined_accepted).sum()),
        "acceptance_fraction": float(np.asarray(combined_accepted).sum() / max(1, combined_log_prob.size)),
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


def run_continuation(
    d132,
    wrapper,
    seed: int,
    old_backend: Path,
    *,
    steps: int,
    processes: int,
    aimh_prob: float,
    label: str,
) -> tuple[Path, dict[str, Any]]:
    import emcee
    import emcwrap as ew

    old_reader = emcee.backends.HDFBackend(str(old_backend), read_only=True)
    last_sample = old_reader.get_last_sample()
    if last_sample.coords.shape != (64, EXPECTED_NDIM):
        raise RuntimeError(f"last-sample shape mismatch for seed {seed}: {last_sample.coords.shape}")
    if not np.isfinite(last_sample.coords).all() or not np.isfinite(last_sample.log_prob).all():
        raise RuntimeError(f"last sample is not finite for seed {seed}")

    backend_path = OUTPUT / f"{label}_seed{seed}_append{steps}_{processes}p.h5"
    if backend_path.exists():
        raise RuntimeError(f"artifact overwrite ambiguity: {backend_path}")
    backend = emcee.backends.HDFBackend(str(backend_path))
    backend.reset(64, EXPECTED_NDIM)

    install_global_wrapper(wrapper)
    moves = ew.DIMEMove(aimh_prob=aimh_prob, live_dangerously=True)
    pool_obj = mp.get_context("fork").Pool(processes=processes)
    started = time.perf_counter()
    try:
        sampler = emcee.EnsembleSampler(
            64,
            EXPECTED_NDIM,
            pool_target_value,
            moves=moves,
            backend=backend,
            pool=pool_obj,
        )
        sampler.run_mcmc(last_sample, steps, progress=False, skip_initial_state_check=True)
    finally:
        pool_obj.close()
        pool_obj.join()
    elapsed = time.perf_counter() - started

    new_chain, new_log_prob, new_accepted = read_backend(backend_path)
    append_summary = {
        "seed": seed,
        "append_backend": rel(backend_path),
        "append_steps": int(new_chain.shape[0]),
        "elapsed_seconds": elapsed,
        "seconds_per_step": elapsed / max(1, int(new_chain.shape[0])),
        "append_log_prob_all_finite": bool(np.isfinite(new_log_prob).all()),
        "append_log_prob_min": float(np.nanmin(new_log_prob)),
        "append_log_prob_q50": float(np.nanquantile(new_log_prob, 0.50)),
        "append_log_prob_max": float(np.nanmax(new_log_prob)),
        "append_accepted_moves": int(np.asarray(new_accepted).sum()),
        "append_acceptance_fraction": float(np.asarray(new_accepted).sum() / max(1, new_log_prob.size)),
    }
    return backend_path, append_summary


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seeds", nargs="+", type=int, default=[13221, 13222])
    parser.add_argument("--append-steps", type=int, default=4096)
    parser.add_argument("--processes", type=int, default=4)
    parser.add_argument("--aimh-prob", type=float, default=0.10)
    parser.add_argument("--label", default="d136_b16_strong_tau")
    parser.add_argument("--analyze-only", action="store_true")
    parser.add_argument("--new-backend", action="append", default=[], help="seed=path for analyze-only or merge")
    args = parser.parse_args()

    started = time.time()
    for path in (RUN, OUTPUT, NODE_CARDS):
        path.mkdir(parents=True, exist_ok=True)

    result: dict[str, Any] = {
        "phase": "D136",
        "objective": "append-only B16 strong-tau continuation",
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
            "append_only_not_new_independent_replicates",
            "b16_full_shock_candidate_only",
            "no_active_lamb_cbl_repair",
            "no_full_54_section5_truth",
            "no_publication_grade_posterior_convergence",
            "no_posterior_moments_or_economic_interpretation",
            "no_shock_extraction",
            "no_counterfactual",
            "no_qe_cbl_headline_replication",
            "no_final_unique_bgs_truth",
        ],
        "pass_thresholds": {
            "min_acceptance_fraction": PASS_MIN_ACCEPTANCE,
            "min_nsteps_over_50tau_strong": MIN_NSTEPS_OVER_50TAU_STRONG,
            "max_watched_median_spread_over_pooled_sd": MAX_WATCHED_MEDIAN_SPREAD_SD,
            "max_best_log_prob_spread": MAX_BEST_LOG_PROB_SPREAD,
        },
    }

    try:
        required = [D132_RUNNER, D132_RESULT]
        required.extend(SEED_BACKENDS[seed] for seed in args.seeds)
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result["verdict"] = "D136_BLOCKED_MISSING_INPUTS"
            result["missing_inputs"] = missing
            return
        d132_result = load_json(D132_RESULT)
        if d132_result.get("verdict") != "D132_B16_LONG_REPLICATES_SUPPORT_REPORT_CANDIDATE_WITH_LIMITS":
            result["verdict"] = "D136_BLOCKED_D132_DID_NOT_PASS_B16_REPORT_GATE"
            result["d132_verdict"] = d132_result.get("verdict")
            return

        d132 = load_module(D132_RUNNER, "d136_d132")
        d91 = d132.load_module(d132.D91_RUNNER, "d136_d91")
        d110 = d132.load_module(d132.D110_RUNNER, "d136_d110")
        wrapper, names, loaded, raw_mode = d132.setup_wrapper(d91, d110)
        if len(names) != EXPECTED_NDIM or int(getattr(wrapper.mod, "ndim")) != EXPECTED_NDIM:
            raise RuntimeError("D136 setup dimension gate failed")

        supplied_new: dict[int, Path] = {}
        for item in args.new_backend:
            seed_str, path_str = item.split("=", 1)
            path = Path(path_str)
            if not path.is_absolute():
                path = ROOT / path
            supplied_new[int(seed_str)] = path

        append_summaries: list[dict[str, Any]] = []
        new_backends: dict[int, Path] = {}
        for seed in args.seeds:
            old_backend = SEED_BACKENDS[seed]
            if seed in supplied_new:
                new_backend = supplied_new[seed]
                if not new_backend.exists():
                    raise RuntimeError(f"supplied new backend missing for seed {seed}: {new_backend}")
                new_backends[seed] = new_backend
                append_summaries.append({"seed": seed, "append_backend": rel(new_backend), "source": "supplied_existing"})
            elif args.analyze_only:
                matches = sorted(OUTPUT.glob(f"{args.label}_seed{seed}_append*_{args.processes}p.h5"))
                if not matches:
                    raise RuntimeError(f"analyze-only has no D136 append backend for seed {seed}")
                new_backends[seed] = matches[-1]
                append_summaries.append({"seed": seed, "append_backend": rel(matches[-1]), "source": "auto_discovered"})
            else:
                new_backend, append_summary = run_continuation(
                    d132,
                    wrapper,
                    seed,
                    old_backend,
                    steps=args.append_steps,
                    processes=args.processes,
                    aimh_prob=args.aimh_prob,
                    label=args.label,
                )
                new_backends[seed] = new_backend
                append_summaries.append(append_summary)

        combined_rows: list[dict[str, Any]] = []
        param_rows: list[dict[str, Any]] = []
        for seed in args.seeds:
            summary, rows = summarize_chain(
                d132,
                wrapper,
                names,
                seed=seed,
                old_backend=SEED_BACKENDS[seed],
                new_backend=new_backends[seed],
                label=args.label,
            )
            combined_rows.append(summary)
            param_rows.extend(rows)

        spread_rows = watched_spread(param_rows)
        pooled_rows = pooled_parameter_summary(param_rows)
        write_tsv(COMBINED_TSV, combined_rows, list(combined_rows[0].keys()))
        write_tsv(
            PARAM_TSV,
            param_rows,
            ["label", "seed", "parameter", "mean", "sd", "q01", "q05", "q50", "q95", "q99", "rough_tau", "nsteps_over_50tau"],
        )
        write_tsv(
            WATCHED_TSV,
            spread_rows,
            ["parameter", "replicates", "median_min", "median_max", "median_spread", "pooled_sd", "median_spread_over_pooled_sd", "replicate_medians"],
        )
        write_tsv(
            POOLED_TSV,
            pooled_rows,
            ["parameter", "replicates", "mean_of_means", "mean_of_medians", "mean_sd", "min_q05", "max_q95", "max_rough_tau", "min_nsteps_over_50tau"],
        )

        finite_moving = all(row["log_prob_all_finite"] and int(row["accepted_moves"]) > 0 for row in combined_rows)
        acceptance_ok = all(float(row["acceptance_fraction"]) >= PASS_MIN_ACCEPTANCE for row in combined_rows)
        tau_strong = all(
            math.isfinite(float(row["min_nsteps_over_50tau"])) and float(row["min_nsteps_over_50tau"]) >= MIN_NSTEPS_OVER_50TAU_STRONG
            for row in combined_rows
        )
        worst_spread = max((float(row["median_spread_over_pooled_sd"]) for row in spread_rows), default=math.nan)
        spread_ok = math.isfinite(worst_spread) and worst_spread <= MAX_WATCHED_MEDIAN_SPREAD_SD
        best_log_prob_spread = float(max(row["log_prob_max"] for row in combined_rows) - min(row["log_prob_max"] for row in combined_rows))
        logprob_ok = best_log_prob_spread <= MAX_BEST_LOG_PROB_SPREAD

        result["setup"] = {
            "loaded_rows": int(getattr(loaded, "shape", [0])[0]) if getattr(loaded, "shape", None) else 0,
            "ndim": EXPECTED_NDIM,
            "n_priors": len(names),
            "raw_mode_logprob": float(wrapper.mod.lprob(raw_mode, linear=True, verbose=False, lprob_seed="set")),
            "d132_verdict": d132_result.get("verdict"),
        }
        result["append_summaries"] = append_summaries
        result["combined_summaries"] = combined_rows
        result["top_watched_spreads"] = spread_rows[:15]
        result["decision"] = {
            "seed_count": len(combined_rows),
            "finite_moving": finite_moving,
            "acceptance_ok": acceptance_ok,
            "tau_strong": tau_strong,
            "watched_spread_ok": spread_ok,
            "logprob_neighborhood_ok": logprob_ok,
            "worst_watched_median_spread_over_pooled_sd": worst_spread,
            "best_log_prob_spread": best_log_prob_spread,
            "b16_strong_tau_diagnostic_support": len(combined_rows) >= 2 and finite_moving and acceptance_ok and tau_strong and spread_ok and logprob_ok,
        }
        result["artifacts"] = {
            "combined_tsv": rel(COMBINED_TSV),
            "parameter_tsv": rel(PARAM_TSV),
            "watched_tsv": rel(WATCHED_TSV),
            "pooled_tsv": rel(POOLED_TSV),
            "append_backends": {str(seed): rel(path) for seed, path in new_backends.items()},
        }

        if len(combined_rows) < 2:
            result["verdict"] = "D136_SMOKE_OR_PARTIAL_APPEND_INTERIM_NOT_PHASE_CLOSE"
            result["next_frontier"] = "D136_RUN_BOTH_SEEDS_FOR_STRONG_TAU_GATE"
        elif result["decision"]["b16_strong_tau_diagnostic_support"]:
            result["verdict"] = "D136_B16_STRONG_TAU_DIAGNOSTIC_SUPPORT_WITH_LIMITS"
            result["next_frontier"] = "D136_WRITE_CLOSE_READOUT_AND_DECIDE_STRONGER_CLAIM_BRANCH"
        elif finite_moving and acceptance_ok and spread_ok and logprob_ok:
            result["verdict"] = "D136_B16_REMAINS_REPORT_CANDIDATE_BUT_STRONG_TAU_BLOCKED"
            result["next_frontier"] = "D136_EXTEND_BOTH_SEEDS_AGAIN_OR_CLOSE_STRONG_TAU_LIMIT"
        else:
            result["verdict"] = "D136_B16_CONTINUATION_COHERENCE_BLOCKED"
            result["next_frontier"] = "D136_LOCALIZE_CONTINUATION_FAILURE"
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D136_RUNTIME_OR_EVIDENCE_CONTRACT_BLOCKED"
        result["next_frontier"] = "D136_REPAIR_OR_CLOSE_RUNTIME_BLOCKER"
        result["error_type"] = type(exc).__name__
        result["error"] = str(exc)
        result["traceback_tail"] = traceback.format_exc().splitlines()[-100:]
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        NODE_CARD.write_text(
            "# D136 Node: B16 Strong-Tau Continuation\n\n"
            f"Verdict: `{result.get('verdict', 'UNKNOWN')}`.\n\n"
            f"Next frontier: `{result.get('next_frontier', 'UNKNOWN')}`.\n\n"
            "This node is append-only continuation evidence for D132 B16. It does not certify active "
            "`lamb_cbl`, full Section 5 BGS truth, publication-grade posterior convergence, "
            "shock extraction, counterfactual readiness, QE/CBL headline replication, or unique BGS truth.\n",
            encoding="utf-8",
        )


if __name__ == "__main__":
    main()
