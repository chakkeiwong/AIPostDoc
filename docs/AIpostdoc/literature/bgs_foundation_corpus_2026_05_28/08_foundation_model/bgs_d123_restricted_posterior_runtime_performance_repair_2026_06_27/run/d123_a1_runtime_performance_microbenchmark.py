#!/usr/bin/env python3
"""D123-A1 runtime-performance microbenchmark for the restricted DIME path."""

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
OUTPUT = RUN / "output"
NODE_CARDS = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D91 = FOUNDATION / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26"
D110 = FOUNDATION / "bgs_d110_d107_confirmatory_longer_protocol_2026_06_26"
D115 = FOUNDATION / "bgs_d115_dual_lane_restricted_posterior_and_full54_repair_2026_06_26"
D91_RUNNER = D91 / "run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
D110_RUNNER = D110 / "run/d110_d107_confirmatory_longer_protocol.py"

LANE_A_YAML = D115 / "local_inputs/bgs_rnk_exo_l68a_d75d_restricted_d115_lane_a.yaml"
LANE_A_DATA = D115 / "local_inputs/BGS_est_data_d115_lane_a.csv"
LANE_A_MODE = D115 / "local_inputs/d115_lane_a_d75d_mode.mat"

RESULT_JSON = RUN / "d123_a1_runtime_performance_microbenchmark_result.json"
SUMMARY_TSV = RUN / "d123_a1_runtime_performance_summary.tsv"
NODE_CARD = NODE_CARDS / "d123_node_a1_runtime_performance_microbenchmark.md"

EXPECTED_NDIM = 45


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


def setup_wrapper(d91, d110):
    d91.LOCAL_YAML = LANE_A_YAML
    d91.LOCAL_DATA = LANE_A_DATA
    d91.LOCAL_MODE = LANE_A_MODE
    d91.COMPAT_PATH = RUN / "d123_a1_compatibility.tsv"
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
    coord_mode = wrapper.raw_to_coord(raw_mode)
    return wrapper, names, loaded, raw_mode, coord_mode


def time_target(wrapper, point: np.ndarray, n: int) -> dict[str, Any]:
    started = time.perf_counter()
    vals = [float(wrapper.target(point)) for _ in range(n)]
    elapsed = time.perf_counter() - started
    return {
        "node": "target_eval",
        "config": f"{n}_evals",
        "steps": n,
        "walkers": 1,
        "elapsed_seconds": elapsed,
        "seconds_per_eval": elapsed / max(1, n),
        "finite": bool(np.isfinite(vals).all()),
        "value_min": min(vals),
        "value_max": max(vals),
    }


def run_short_chain(d110, wrapper, center: np.ndarray, *, label: str, seed: int, walkers: int, steps: int, backend: bool, progress: bool) -> dict[str, Any]:
    import emcee
    import emcwrap as ew

    starts, start_rows = d110.mode_centered_starts(wrapper, center, target_n=walkers, radius=0.06, seed=seed)
    if len(starts) != walkers:
        raise RuntimeError(f"{label} constructed only {len(starts)} finite starts")
    backend_obj = None
    backend_path = None
    if backend:
        backend_path = OUTPUT / f"{label}_{walkers}w{steps}.h5"
        if backend_path.exists():
            raise RuntimeError(f"artifact overwrite ambiguity: {backend_path}")
        backend_obj = emcee.backends.HDFBackend(str(backend_path))
        backend_obj.reset(walkers, EXPECTED_NDIM)
    sampler = emcee.EnsembleSampler(walkers, EXPECTED_NDIM, wrapper.target, moves=ew.DIMEMove(aimh_prob=0.10, live_dangerously=True), backend=backend_obj)
    started = time.perf_counter()
    sampler.run_mcmc(starts, steps, progress=progress, skip_initial_state_check=True)
    elapsed = time.perf_counter() - started
    if backend_path:
        with h5py.File(backend_path, "r") as handle:
            log_prob = np.asarray(handle["mcmc/log_prob"][: int(handle["mcmc"].attrs.get("iteration", steps))])
            accepted = np.asarray(handle["mcmc/accepted"][: int(handle["mcmc"].attrs.get("iteration", steps))])
    else:
        log_prob = np.asarray(sampler.get_log_prob())
        accepted = np.asarray(sampler.acceptance_fraction) * steps
    return {
        "node": "short_chain",
        "config": label,
        "steps": steps,
        "walkers": walkers,
        "backend": backend,
        "progress": progress,
        "backend_path": rel(backend_path) if backend_path else "none",
        "elapsed_seconds": elapsed,
        "seconds_per_step": elapsed / max(1, steps),
        "seconds_per_target_eval_implied": elapsed / max(1, steps * walkers),
        "log_prob_all_finite": bool(np.isfinite(log_prob).all()),
        "accepted_moves": float(np.asarray(accepted).sum()),
        "acceptance_fraction": float(np.asarray(accepted).sum() / max(1, steps * walkers)),
        "log_prob_min": float(np.nanmin(log_prob)),
        "log_prob_max": float(np.nanmax(log_prob)),
    }


def main() -> None:
    started = time.time()
    for path in (RUN, OUTPUT, NODE_CARDS):
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D123-A1",
        "objective": "restricted posterior runtime-performance microbenchmark",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "non_claims": [
            "runtime_diagnostic_only",
            "no_posterior_validity",
            "no_final_bgs_code_doc",
            "no_active_lamb_cbl_repair",
            "no_full_54_bgs_truth",
        ],
    }
    try:
        d91 = load_module(D91_RUNNER, "d123_a1_d91")
        d110 = load_module(D110_RUNNER, "d123_a1_d110")
        setup_started = time.perf_counter()
        wrapper, names, loaded, raw_mode, coord_mode = setup_wrapper(d91, d110)
        setup_elapsed = time.perf_counter() - setup_started
        rows: list[dict[str, Any]] = [
            {
                "node": "setup",
                "config": "restricted_wrapper",
                "steps": 0,
                "walkers": 0,
                "elapsed_seconds": setup_elapsed,
                "seconds_per_step": math.nan,
                "seconds_per_target_eval_implied": math.nan,
                "backend": "NA",
                "progress": "NA",
                "backend_path": "none",
                "log_prob_all_finite": True,
                "accepted_moves": math.nan,
                "acceptance_fraction": math.nan,
                "log_prob_min": float(wrapper.target(coord_mode)),
                "log_prob_max": float(wrapper.target(coord_mode)),
            }
        ]
        rows.append(time_target(wrapper, coord_mode, 20))
        rows.append(run_short_chain(d110, wrapper, coord_mode, label="no_backend_no_progress_64w16", seed=12311, walkers=64, steps=16, backend=False, progress=False))
        rows.append(run_short_chain(d110, wrapper, coord_mode, label="hdf_no_progress_64w16", seed=12312, walkers=64, steps=16, backend=True, progress=False))
        rows.append(run_short_chain(d110, wrapper, coord_mode, label="hdf_progress_64w16", seed=12313, walkers=64, steps=16, backend=True, progress=True))
        write_tsv(
            SUMMARY_TSV,
            rows,
            [
                "node",
                "config",
                "steps",
                "walkers",
                "backend",
                "progress",
                "backend_path",
                "elapsed_seconds",
                "seconds_per_step",
                "seconds_per_eval",
                "seconds_per_target_eval_implied",
                "finite",
                "log_prob_all_finite",
                "accepted_moves",
                "acceptance_fraction",
                "log_prob_min",
                "log_prob_max",
                "value_min",
                "value_max",
            ],
        )
        chain_rows = [row for row in rows if row.get("node") == "short_chain"]
        best = min(chain_rows, key=lambda row: float(row["seconds_per_step"]))
        worst = max(chain_rows, key=lambda row: float(row["seconds_per_step"]))
        result["rows"] = rows
        result["artifacts"] = {"summary_tsv": rel(SUMMARY_TSV)}
        result["decision"] = {
            "best_short_chain_config": best["config"],
            "best_seconds_per_step": best["seconds_per_step"],
            "worst_short_chain_config": worst["config"],
            "worst_seconds_per_step": worst["seconds_per_step"],
            "hdf_progress_overhead_vs_no_backend": (
                next(row for row in rows if row.get("config") == "hdf_progress_64w16")["seconds_per_step"]
                / max(1e-12, next(row for row in rows if row.get("config") == "no_backend_no_progress_64w16")["seconds_per_step"])
            ),
        }
        if float(best["seconds_per_step"]) <= 4.0:
            result["verdict"] = "D123_A1_RUNTIME_MECHANISM_PLAUSIBLE_WITH_BEST_CONFIG"
            result["next_frontier"] = "D123_A2_PATCH_LONG_RUNNER_TO_BEST_CONFIG"
        else:
            result["verdict"] = "D123_A1_RUNTIME_BLOCKED_BY_TARGET_OR_ENVIRONMENT_COST"
            result["next_frontier"] = "D123_A2_TARGET_EVAL_OR_ENVIRONMENT_REPAIR"
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "d123_a1", exc)
        result["verdict"] = "D123_A1_RUNTIME_BLOCKED_WITH_EXACT_REASON"
        result["next_frontier"] = "D123_A1_REPAIR_OR_TRUE_BOUNDARY_REVIEW"
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=str) + "\n", encoding="utf-8")
        NODE_CARD.write_text(
            "# D123 Node A1: Runtime Performance Microbenchmark\n\n"
            f"Verdict: `{result.get('verdict', 'UNKNOWN')}`.\n\n"
            f"Next frontier: `{result.get('next_frontier', 'UNKNOWN')}`.\n\n"
            "This node is a runtime diagnostic only. It does not certify posterior validity or final BGS truth.\n",
            encoding="utf-8",
        )


if __name__ == "__main__":
    main()
