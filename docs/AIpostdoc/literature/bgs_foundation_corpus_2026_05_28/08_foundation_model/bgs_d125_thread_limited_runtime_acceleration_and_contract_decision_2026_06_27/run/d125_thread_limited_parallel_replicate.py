#!/usr/bin/env python3
"""D125 thread-limited parallel restricted posterior replicate."""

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
D119_RUNNER = FOUNDATION / "bgs_d119_restricted_fixed_low_lambcbl_longer_posterior_protocol_2026_06_27/run/d119_restricted_fixed_low_lambcbl_longer_posterior_protocol.py"

EXPECTED_NDIM = 45
PASS_MIN_ACCEPTANCE = 0.05
MIN_NSTEPS_OVER_50TAU_REPORTABLE = 0.50
MIN_NSTEPS_OVER_50TAU_STRONG = 1.00
MAX_BEST_LOG_PROB_SPREAD = 10.0

RESULT_JSON = RUN / "d125_thread_limited_parallel_replicate_result.json"
REPLICATE_TSV = RUN / "d125_thread_limited_parallel_replicate_summary.tsv"
PARAM_TSV = RUN / "d125_thread_limited_parallel_parameter_summary.tsv"
NODE_CARD = NODE_CARDS / "d125_node_thread_limited_parallel_replicate.md"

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


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def load_d119():
    module = load_module(D119_RUNNER, "d125_d119_runner")
    module.PKG = PKG
    module.RUN = RUN
    module.OUTPUT = OUTPUT
    module.NODE_CARDS = NODE_CARDS
    return module


def active_hdf_steps(path: Path, fallback_steps: int) -> int:
    if not path.exists():
        return 0
    with h5py.File(path, "r") as handle:
        return int(handle["mcmc"].attrs.get("iteration", fallback_steps))


def run_replicate(
    d119,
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

    starts, start_rows = d110.mode_centered_starts(wrapper, center, target_n=walkers, radius=radius, seed=seed)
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

    raw_chain, coord_series = wrapper.raw_chain_from_coord_chain(chain)
    param_rows: list[dict[str, Any]] = []
    tau_values: list[float] = []
    for idx, name in enumerate(names):
        series = raw_chain[:, :, idx]
        tau = d119.rough_integrated_time(series)
        tau_values.append(tau)
        param_rows.append(
            {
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


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--walkers", type=int, default=64)
    parser.add_argument("--steps", type=int, default=8192)
    parser.add_argument("--seed", type=int, default=12511)
    parser.add_argument("--processes", type=int, default=4)
    parser.add_argument("--radius", type=float, default=0.06)
    parser.add_argument("--aimh-prob", type=float, default=0.10)
    parser.add_argument("--label", default="d125_thread_pool_long")
    args = parser.parse_args()

    started = time.time()
    for path in (RUN, OUTPUT, NODE_CARDS):
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D125",
        "objective": "thread-limited four-process restricted posterior replicate",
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
            "single_replicate_or_smoke_only",
            "no_posterior_validity",
            "no_final_bgs_truth",
            "no_active_lamb_cbl_repair",
            "no_full_54_bgs_model",
            "no_shock_counterfactual",
        ],
    }
    try:
        d119 = load_d119()
        d91 = d119.load_module(d119.D91_RUNNER, "d125_d91")
        d110 = d119.load_module(d119.D110_RUNNER, "d125_d110")
        wrapper, names, loaded, raw_mode, coord_mode = d119.setup_wrapper(d91, d110)
        import emcwrap as ew

        summary, param_rows = run_replicate(
            d119,
            d110,
            wrapper,
            ew,
            coord_mode,
            names,
            seed=args.seed,
            walkers=args.walkers,
            steps=args.steps,
            radius=args.radius,
            aimh_prob=args.aimh_prob,
            processes=args.processes,
            label=args.label,
        )
        write_tsv(REPLICATE_TSV, [summary], list(summary.keys()))
        write_tsv(
            PARAM_TSV,
            param_rows,
            ["seed", "parameter", "mean", "sd", "q01", "q05", "q50", "q95", "q99", "rough_tau", "nsteps_over_50tau"],
        )
        result["replicate_summary"] = summary
        result["artifacts"] = {
            "replicate_tsv": rel(REPLICATE_TSV),
            "parameter_tsv": rel(PARAM_TSV),
            "backend": summary["backend"],
        }
        coherence_ok = bool(summary["log_prob_all_finite"]) and float(summary["acceptance_fraction"]) >= PASS_MIN_ACCEPTANCE
        tau_reportable = float(summary["min_nsteps_over_50tau"]) >= MIN_NSTEPS_OVER_50TAU_REPORTABLE
        tau_strong = float(summary["min_nsteps_over_50tau"]) >= MIN_NSTEPS_OVER_50TAU_STRONG
        result["decision"] = {
            "finite_acceptance_ok": coherence_ok,
            "tau_reportable": tau_reportable,
            "tau_strong": tau_strong,
            "second_independent_replicate_required_for_report_gate": args.steps >= 8192 and tau_reportable,
        }
        if args.steps < 8192:
            result["verdict"] = "D125_THREAD_LIMITED_POOL_SMOKE_PASS" if coherence_ok else "D125_THREAD_LIMITED_POOL_SMOKE_BLOCKED"
            result["next_frontier"] = "D125_LAUNCH_LONG_REPLICATE" if coherence_ok else "D125_POOL_SMOKE_REPAIR"
        elif tau_strong:
            result["verdict"] = "D125_FIRST_LONG_REPLICATE_STRONG_PASS_SECOND_REPLICATE_REQUIRED"
            result["next_frontier"] = "D125_SECOND_INDEPENDENT_LONG_REPLICATE"
        elif tau_reportable:
            result["verdict"] = "D125_FIRST_LONG_REPLICATE_REPORTABLE_PASS_SECOND_REPLICATE_REQUIRED"
            result["next_frontier"] = "D125_SECOND_INDEPENDENT_LONG_REPLICATE"
        elif coherence_ok:
            result["verdict"] = "D125_FIRST_LONG_REPLICATE_COHERENT_TAU_BUDGET_STILL_BLOCKED"
            result["next_frontier"] = "D125_EXTEND_OR_REVIEW_TAU_CONTRACT"
        else:
            result["verdict"] = "D125_FIRST_LONG_REPLICATE_COHERENCE_BLOCKED"
            result["next_frontier"] = "D125_LOCALIZE_COHERENCE_FAILURE"
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D125_THREAD_LIMITED_PARALLEL_REPLICATE_BLOCKED_WITH_EXACT_REASON"
        result["next_frontier"] = "D125_REPAIR_OR_CLOSE_RUNTIME_BLOCKER"
        result["error_type"] = type(exc).__name__
        result["error"] = str(exc)
        result["traceback_tail"] = traceback.format_exc().splitlines()[-100:]
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=str) + "\n", encoding="utf-8")
        NODE_CARD.write_text(
            "# D125 Node: Thread-Limited Parallel Replicate\n\n"
            f"Verdict: `{result.get('verdict', 'UNKNOWN')}`.\n\n"
            f"Next frontier: `{result.get('next_frontier', 'UNKNOWN')}`.\n\n"
            "This node is restricted-lane posterior diagnostic evidence only. It does not certify final BGS truth.\n",
            encoding="utf-8",
        )


if __name__ == "__main__":
    main()
