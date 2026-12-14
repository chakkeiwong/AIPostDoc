#!/usr/bin/env python3
"""D124 restricted posterior parallel runtime-method feasibility probe."""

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
D123 = FOUNDATION / "bgs_d123_restricted_posterior_runtime_performance_repair_2026_06_27"
D91_RUNNER = D91 / "run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
D110_RUNNER = D110 / "run/d110_d107_confirmatory_longer_protocol.py"
LANE_A_YAML = D115 / "local_inputs/bgs_rnk_exo_l68a_d75d_restricted_d115_lane_a.yaml"
LANE_A_DATA = D115 / "local_inputs/BGS_est_data_d115_lane_a.csv"
LANE_A_MODE = D115 / "local_inputs/d115_lane_a_d75d_mode.mat"
D123_RESULT = D123 / "run/d123_a1b_incremental_runtime_probe_result.json"

RESULT_JSON = RUN / "d124_parallel_runtime_feasibility_probe_result.json"
SUMMARY_TSV = RUN / "d124_parallel_runtime_feasibility_summary.tsv"
NODE_CARD = NODE_CARDS / "d124_node_parallel_runtime_feasibility.md"
EXPECTED_NDIM = 45

FIELDS = [
    "node",
    "config",
    "status",
    "walkers",
    "steps",
    "processes",
    "backend",
    "progress",
    "elapsed_seconds",
    "seconds_per_step",
    "seconds_per_eval",
    "projected_8192_seconds",
    "finite",
    "max_abs_diff_vs_serial",
    "acceptance_fraction",
    "accepted_moves",
    "log_prob_min",
    "log_prob_max",
    "backend_path",
    "detail",
]

GLOBAL_WRAPPER: Any | None = None


def install_global_wrapper(wrapper: Any) -> None:
    """Install wrapper for forked worker processes without pickling the DSGE object."""
    global GLOBAL_WRAPPER
    GLOBAL_WRAPPER = wrapper


def pool_target_value(point: np.ndarray) -> float:
    if GLOBAL_WRAPPER is None:
        raise RuntimeError("GLOBAL_WRAPPER is not installed in worker process")
    return float(GLOBAL_WRAPPER.target(point))


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def write_rows(rows: list[dict[str, Any]]) -> None:
    SUMMARY_TSV.parent.mkdir(parents=True, exist_ok=True)
    with SUMMARY_TSV.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=FIELDS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def append_row(row: dict[str, Any]) -> None:
    exists = SUMMARY_TSV.exists()
    SUMMARY_TSV.parent.mkdir(parents=True, exist_ok=True)
    with SUMMARY_TSV.open("a", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=FIELDS, extrasaction="ignore")
        if not exists:
            writer.writeheader()
        writer.writerow(row)


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def setup_wrapper(d91, d110):
    d91.LOCAL_YAML = LANE_A_YAML
    d91.LOCAL_DATA = LANE_A_DATA
    d91.LOCAL_MODE = LANE_A_MODE
    d91.COMPAT_PATH = RUN / "d124_compatibility.tsv"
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
    return wrapper, names, loaded, raw_mode, wrapper.raw_to_coord(raw_mode)


def make_test_points(d110, wrapper, center: np.ndarray, *, walkers: int, seed: int) -> np.ndarray:
    starts, start_rows = d110.mode_centered_starts(wrapper, center, target_n=walkers, radius=0.06, seed=seed)
    if len(starts) != walkers:
        raise RuntimeError(f"constructed only {len(starts)} finite starts out of {walkers}")
    return starts


def time_serial_target_map(wrapper, points: np.ndarray) -> tuple[np.ndarray, float]:
    started = time.perf_counter()
    values = np.asarray([float(wrapper.target(point)) for point in points], dtype=float)
    return values, time.perf_counter() - started


def time_pool_target_map(wrapper, points: np.ndarray, *, processes: int, chunksize: int) -> tuple[np.ndarray, float]:
    install_global_wrapper(wrapper)
    started = time.perf_counter()
    with mp.get_context("fork").Pool(processes=processes) as pool:
        values = np.asarray(pool.map(pool_target_value, [point for point in points], chunksize=chunksize), dtype=float)
    return values, time.perf_counter() - started


def run_short_chain(
    d110,
    wrapper,
    center: np.ndarray,
    *,
    label: str,
    walkers: int,
    steps: int,
    seed: int,
    processes: int,
    backend: bool,
) -> dict[str, Any]:
    import emcee
    import emcwrap as ew

    starts = make_test_points(d110, wrapper, center, walkers=walkers, seed=seed)
    backend_obj = None
    backend_path: Path | None = None
    if backend:
        backend_path = OUTPUT / f"{label}_{walkers}w{steps}_{processes}p.h5"
        if backend_path.exists():
            raise RuntimeError(f"artifact overwrite ambiguity: {backend_path}")
        backend_obj = emcee.backends.HDFBackend(str(backend_path))
        backend_obj.reset(walkers, EXPECTED_NDIM)
    moves = ew.DIMEMove(aimh_prob=0.10, live_dangerously=True)
    pool_obj = None
    try:
        target_fn = wrapper.target
        if processes > 1:
            install_global_wrapper(wrapper)
            target_fn = pool_target_value
            pool_obj = mp.get_context("fork").Pool(processes=processes)
        sampler = emcee.EnsembleSampler(
            walkers,
            EXPECTED_NDIM,
            target_fn,
            moves=moves,
            backend=backend_obj,
            pool=pool_obj,
        )
        started = time.perf_counter()
        sampler.run_mcmc(starts, steps, progress=False, skip_initial_state_check=True)
        elapsed = time.perf_counter() - started
    finally:
        if pool_obj is not None:
            pool_obj.close()
            pool_obj.join()

    if backend_path is not None:
        with h5py.File(backend_path, "r") as handle:
            iteration = int(handle["mcmc"].attrs.get("iteration", steps))
            log_prob = np.asarray(handle["mcmc/log_prob"][:iteration])
            accepted = np.asarray(handle["mcmc/accepted"][:iteration])
    else:
        log_prob = np.asarray(sampler.get_log_prob())
        accepted = np.asarray(sampler.acceptance_fraction) * steps
    seconds_per_step = elapsed / max(1, steps)
    return {
        "node": "short_chain",
        "config": label,
        "status": "OK",
        "walkers": walkers,
        "steps": steps,
        "processes": processes,
        "backend": backend,
        "progress": False,
        "elapsed_seconds": elapsed,
        "seconds_per_step": seconds_per_step,
        "seconds_per_eval": elapsed / max(1, steps * walkers),
        "projected_8192_seconds": seconds_per_step * 8192.0,
        "finite": bool(np.isfinite(log_prob).all()),
        "acceptance_fraction": float(np.asarray(accepted).sum() / max(1, steps * walkers)),
        "accepted_moves": float(np.asarray(accepted).sum()),
        "log_prob_min": float(np.nanmin(log_prob)),
        "log_prob_max": float(np.nanmax(log_prob)),
        "backend_path": rel(backend_path),
    }


def main() -> None:
    global RESULT_JSON, SUMMARY_TSV, NODE_CARD
    parser = argparse.ArgumentParser()
    parser.add_argument("--processes", default="2,4,8")
    parser.add_argument("--max-walkers", type=int, default=64)
    parser.add_argument("--short-steps", type=int, default=4)
    parser.add_argument("--run-64", action="store_true")
    parser.add_argument("--artifact-tag", default="")
    parser.add_argument("--walker-list", default="")
    args = parser.parse_args()
    if args.artifact_tag:
        safe_tag = args.artifact_tag.strip().replace("/", "_")
        RESULT_JSON = RUN / f"d124_parallel_runtime_feasibility_probe_{safe_tag}_result.json"
        SUMMARY_TSV = RUN / f"d124_parallel_runtime_feasibility_{safe_tag}_summary.tsv"
        NODE_CARD = NODE_CARDS / f"d124_node_parallel_runtime_feasibility_{safe_tag}.md"
    processes_list = [int(item.strip()) for item in args.processes.split(",") if item.strip()]

    started = time.time()
    for path in (RUN, OUTPUT, NODE_CARDS):
        path.mkdir(parents=True, exist_ok=True)
    if SUMMARY_TSV.exists():
        raise RuntimeError(f"artifact overwrite ambiguity: {SUMMARY_TSV}")

    result: dict[str, Any] = {
        "phase": "D124",
        "objective": "restricted posterior parallel runtime-method feasibility",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "cpu_count": os.cpu_count(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "d123_result_exists": D123_RESULT.exists(),
        "non_claims": [
            "runtime_method_probe_only",
            "no_posterior_validity",
            "no_final_bgs_code_doc",
            "no_active_lamb_cbl_repair",
            "no_full_54_bgs_truth",
            "no_shock_counterfactual",
        ],
    }
    rows: list[dict[str, Any]] = []
    try:
        d91 = load_module(D91_RUNNER, "d124_d91")
        d110 = load_module(D110_RUNNER, "d124_d110")
        setup_started = time.perf_counter()
        wrapper, names, loaded, raw_mode, coord_mode = setup_wrapper(d91, d110)
        setup_elapsed = time.perf_counter() - setup_started
        setup_row = {
            "node": "setup",
            "config": "restricted_wrapper",
            "status": "OK",
            "walkers": 0,
            "steps": 0,
            "processes": 1,
            "elapsed_seconds": setup_elapsed,
            "finite": True,
            "detail": f"ndim={len(names)}",
        }
        rows.append(setup_row)
        append_row(setup_row)

        map_walkers = min(16, args.max_walkers)
        points = make_test_points(d110, wrapper, coord_mode, walkers=map_walkers, seed=12401)
        serial_values, serial_elapsed = time_serial_target_map(wrapper, points)
        serial_row = {
            "node": "target_map",
            "config": f"serial_{map_walkers}",
            "status": "OK",
            "walkers": map_walkers,
            "steps": 1,
            "processes": 1,
            "elapsed_seconds": serial_elapsed,
            "seconds_per_eval": serial_elapsed / max(1, map_walkers),
            "finite": bool(np.isfinite(serial_values).all()),
            "log_prob_min": float(np.nanmin(serial_values)),
            "log_prob_max": float(np.nanmax(serial_values)),
            "detail": "serial reference target map",
        }
        rows.append(serial_row)
        append_row(serial_row)

        pool_ok = False
        for proc_count in processes_list:
            proc_count = max(1, min(proc_count, os.cpu_count() or proc_count))
            pool_values, pool_elapsed = time_pool_target_map(wrapper, points, processes=proc_count, chunksize=1)
            max_abs_diff = float(np.nanmax(np.abs(pool_values - serial_values)))
            status = "OK" if bool(np.allclose(pool_values, serial_values, rtol=1e-10, atol=1e-8, equal_nan=True)) else "DIFF"
            pool_ok = pool_ok or status == "OK"
            pool_row = {
                "node": "target_map",
                "config": f"pool_{proc_count}p_{map_walkers}",
                "status": status,
                "walkers": map_walkers,
                "steps": 1,
                "processes": proc_count,
                "elapsed_seconds": pool_elapsed,
                "seconds_per_eval": pool_elapsed / max(1, map_walkers),
                "finite": bool(np.isfinite(pool_values).all()),
                "max_abs_diff_vs_serial": max_abs_diff,
                "log_prob_min": float(np.nanmin(pool_values)),
                "log_prob_max": float(np.nanmax(pool_values)),
                "detail": "pool target map equality/timing",
            }
            rows.append(pool_row)
            append_row(pool_row)
        if not pool_ok:
            result["verdict"] = "D124_METHOD_FAITHFULNESS_BLOCKED"
            result["next_frontier"] = "D124_INSPECT_POOL_STATE_OR_ALTERNATIVE_RUNTIME"
            return

        if args.walker_list:
            ladder = [
                (int(item.strip()), max(1, min(args.short_steps, 4)))
                for item in args.walker_list.split(",")
                if item.strip()
            ]
        else:
            ladder: list[tuple[int, int]] = [(8, args.short_steps), (16, args.short_steps)]
            if args.run_64 or args.max_walkers >= 64:
                ladder.append((64, max(2, min(args.short_steps, 4))))
        tested_processes = [1] + processes_list
        seen: set[tuple[int, int]] = set()
        for walkers, steps in ladder:
            for proc_count in tested_processes:
                proc_count = max(1, min(proc_count, os.cpu_count() or proc_count))
                key = (walkers, proc_count)
                if key in seen:
                    continue
                seen.add(key)
                if proc_count > walkers:
                    continue
                label = f"{walkers}w{steps}_{proc_count}p_nohdf"
                row = run_short_chain(
                    d110,
                    wrapper,
                    coord_mode,
                    label=label,
                    walkers=walkers,
                    steps=steps,
                    seed=12420 + walkers + proc_count,
                    processes=proc_count,
                    backend=False,
                )
                rows.append(row)
                append_row(row)

        chain_rows = [row for row in rows if row.get("node") == "short_chain" and row.get("finite")]
        if not chain_rows:
            result["verdict"] = "D124_RUNTIME_METHOD_REQUIRES_EVIDENCE_CONTRACT_MODIFICATION"
            result["next_frontier"] = "D124_SHORT_CHAIN_FINITE_REPAIR"
            return
        best64 = [row for row in chain_rows if int(row.get("walkers", 0)) == 64]
        comparison_basis = best64 if best64 else chain_rows
        best = min(comparison_basis, key=lambda row: float(row["seconds_per_step"]))
        projected = float(best["projected_8192_seconds"])
        result["best_runtime_row"] = best
        result["rows"] = rows
        result["artifacts"] = {"summary_tsv": rel(SUMMARY_TSV)}
        result["decision"] = {
            "basis": "64w_short_chain" if best64 else "smaller_walker_proxy",
            "best_config": best["config"],
            "best_processes": best["processes"],
            "best_seconds_per_step": best["seconds_per_step"],
            "projected_64w8192_seconds": projected if best64 else "proxy_only",
            "projected_64w8192_hours": projected / 3600.0 if best64 else "proxy_only",
        }
        if best64 and projected <= 8.0 * 3600.0:
            result["verdict"] = "D124_PARALLEL_METHOD_NOMINATES_D122_RELAUNCH"
            result["next_frontier"] = "PATCH_AND_LAUNCH_PARALLEL_D122_OR_D125_LONG_RUNNER"
        elif best64 and projected <= 16.0 * 3600.0:
            result["verdict"] = "D124_RUNTIME_METHOD_REQUIRES_EVIDENCE_CONTRACT_MODIFICATION"
            result["next_frontier"] = "REVIEW_ONE_REPLICATE_OR_CONTINUATION_CONTRACT_BEFORE_LONG_RUN"
        else:
            result["verdict"] = "D124_RUNTIME_RESOURCE_BLOCKER_AFTER_METHOD_REPAIR"
            result["next_frontier"] = "CLOSE_WITH_COMPUTE_NEED_OR_TEST_ALTERNATIVE_SAMPLER_CONTRACT"
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D124_RUNTIME_METHOD_BLOCKED_WITH_EXACT_REASON"
        result["next_frontier"] = "D124_REPAIR_OR_TRUE_BOUNDARY_REVIEW"
        result["error_type"] = type(exc).__name__
        result["error"] = str(exc)
        result["traceback_tail"] = traceback.format_exc().splitlines()[-100:]
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=str) + "\n", encoding="utf-8")
        NODE_CARD.write_text(
            "# D124 Node: Parallel Runtime Feasibility\n\n"
            f"Verdict: `{result.get('verdict', 'UNKNOWN')}`.\n\n"
            f"Next frontier: `{result.get('next_frontier', 'UNKNOWN')}`.\n\n"
            "This node tests runtime method feasibility only. It does not certify posterior validity or final BGS truth.\n",
            encoding="utf-8",
        )


if __name__ == "__main__":
    main()
