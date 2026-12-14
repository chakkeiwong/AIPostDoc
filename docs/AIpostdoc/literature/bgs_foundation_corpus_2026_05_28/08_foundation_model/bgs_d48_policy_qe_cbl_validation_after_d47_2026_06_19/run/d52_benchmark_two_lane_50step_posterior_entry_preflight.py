#!/usr/bin/env python3
"""D52 two-lane benchmark pydsge 50-step posterior-entry preflight."""

from __future__ import annotations

import csv
import importlib.util
import json
import math
import os
import subprocess
import sys
import time
from pathlib import Path

import h5py
import numpy as np


RUN_DIR = Path(__file__).resolve().parent
PKG_DIR = RUN_DIR.parent
BASE_PATH = RUN_DIR / "d48b_activated_qe_pydsge_bounded_runtime.py"
PLAN_PATH = (
    Path(__file__).resolve().parents[7]
    / "docs/plans/bgs_d52_benchmark_two_lane_50step_posterior_entry_preflight_plan_2026_06_19.md"
)


def load_base():
    spec = importlib.util.spec_from_file_location("d48b_runtime_base", BASE_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load base runner from {BASE_PATH}")
    module = importlib.util.module_from_spec(spec)
    sys.modules["d48b_runtime_base"] = module
    spec.loader.exec_module(module)
    return module


def git_commit(root: Path) -> str:
    try:
        proc = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=str(root),
            check=True,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        return proc.stdout.strip()
    except Exception as exc:  # noqa: BLE001
        return f"UNKNOWN:{type(exc).__name__}:{exc}"


def write_tsv(path: Path, rows: list[dict[str, object]], fieldnames: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def window_stats(values: np.ndarray, prefix: str) -> dict[str, object]:
    finite = values[np.isfinite(values)]
    if finite.size == 0:
        return {
            f"{prefix}_count": 0,
            f"{prefix}_min": "NA",
            f"{prefix}_median": "NA",
            f"{prefix}_max": "NA",
            f"{prefix}_mean": "NA",
        }
    return {
        f"{prefix}_count": int(finite.size),
        f"{prefix}_min": float(np.min(finite)),
        f"{prefix}_median": float(np.median(finite)),
        f"{prefix}_max": float(np.max(finite)),
        f"{prefix}_mean": float(np.mean(finite)),
    }


def diagnostic_row(branch_id: str, chain: np.ndarray, log_prob: np.ndarray, accepted: np.ndarray) -> dict[str, object]:
    first_window = log_prob[: min(10, log_prob.shape[0]), :]
    last_window = log_prob[max(0, log_prob.shape[0] - 10):, :]
    accepted_sum = int(np.sum(accepted)) if accepted.size else 0
    accepted_fraction = accepted_sum / float(log_prob.size) if log_prob.size else math.nan
    walker_zero_accept = int(np.sum(accepted == 0)) if accepted.size else "NA"
    first_mean = np.nanmean(chain[: min(10, chain.shape[0]), :, :], axis=(0, 1))
    last_mean = np.nanmean(chain[max(0, chain.shape[0] - 10):, :, :], axis=(0, 1))
    drift = np.abs(last_mean - first_mean)
    row: dict[str, object] = {
        "branch_id": branch_id,
        "accepted_sum": accepted_sum,
        "accepted_fraction": accepted_fraction,
        "walker_zero_accept_count": walker_zero_accept,
        "walker_zero_accept_fraction": (walker_zero_accept / float(accepted.size)) if accepted.size else "NA",
        "rough_param_abs_drift_median": float(np.median(drift)),
        "rough_param_abs_drift_p95": float(np.quantile(drift, 0.95)),
        "rough_param_abs_drift_max": float(np.max(drift)),
        "diagnostic_status": "EXPLANATORY_ONLY_NOT_CONVERGENCE",
    }
    row.update(window_stats(first_window, "logprob_first10"))
    row.update(window_stats(last_window, "logprob_last10"))
    if row["logprob_first10_count"] and row["logprob_last10_count"]:
        row["logprob_last10_minus_first10_mean"] = row["logprob_last10_mean"] - row["logprob_first10_mean"]
    else:
        row["logprob_last10_minus_first10_mean"] = "NA"
    return row


def main() -> None:
    started = time.time()
    base = load_base()
    base.NSTEPS = 50
    base.BRANCH_PATHS = {
        "l68b_benchmark": base.LOCAL_L68B_BENCHMARK,
        "l68a_benchmark": base.LOCAL_L68A_BENCHMARK,
    }
    base.RESULT_PATH = RUN_DIR / "d52_benchmark_two_lane_50step_result.json"
    base.COMMON_START_TABLE_PATH = RUN_DIR / "d52_common_finite_start_table.tsv"
    base.REJECTED_START_TABLE_PATH = RUN_DIR / "d52_rejected_start_table.tsv"
    base.BACKEND_SUMMARY_PATH = RUN_DIR / "d52_branch_backend_summary.tsv"
    base.SOURCE_AUDIT_PATH = PKG_DIR / "d52_source_copy_hash_audit.tsv"
    base.VARIANT_DIFF_PATH = PKG_DIR / "d52_declared_variant_diffs.md"
    base.COMPAT_PATH = RUN_DIR / "d52_compatibility_shim_report.tsv"
    base.COMPAT_ROWS = []

    diagnostic_path = RUN_DIR / "d52_posterior_entry_diagnostics.tsv"

    result: dict[str, object] = {
        "d52_role": "posterior_entry_preflight_not_convergence",
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "git_commit": git_commit(base.ROOT),
        "plan_path": str(PLAN_PATH),
        "package_dir": str(PKG_DIR),
        "command": "timeout 7200 conda run -n bgs-pydsge-py38 python " + str(Path(__file__)),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "cuda_visible_devices": os.environ.get("CUDA_VISIBLE_DEVICES", "NA"),
        "cpu_gpu_status": "CPU_OR_DEFAULT_PYDSGE_ENV; no GPU requested",
        "data_version": str(base.SRC_DATA_PATH),
        "random_seed_policy": "pydsge prep_estim seed=0; prior draws from accepted D48-B helper",
        "target_starts": base.TARGET_STARTS,
        "nsteps": base.NSTEPS,
        "max_attempts": base.MAX_ATTEMPTS,
        "branch_ids": list(base.BRANCH_PATHS.keys()),
        "excluded_lanes": ["l68b_activated", "l68a_activated"],
        "non_claims": [
            "no_posterior_validity",
            "no_convergence",
            "no_parameter_estimate",
            "no_shock_extraction",
            "no_counterfactual",
            "no_benchmark_endogenous_qe_validation",
            "no_qe_transmission_validation",
            "no_pydsge_dynare_equivalence",
            "no_branch_truth",
            "no_final_bgs_model",
            "no_headline_qe_claim",
        ],
    }

    try:
        result["local_input_audit"] = base.ensure_local_inputs()
        text = base.VARIANT_DIFF_PATH.read_text(encoding="utf-8")
        base.VARIANT_DIFF_PATH.write_text(
            text.replace("D48-B Declared", "D52 Declared", 1)
            + "\nD52 primary runtime uses benchmark lanes only; activated variants are excluded from the sampler rung.\n",
            encoding="utf-8",
        )
        result["local_input_status"] = "OK"
    except Exception as exc:  # noqa: BLE001
        base.fail_result(result, "local_input", exc)
        base.RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return

    base.install_numba_cache_shim()
    base.install_compat_shims()
    base.install_pydsge_symbol_shim()
    base.write_compat_report()

    try:
        from pydsge import DSGE

        mods = {}
        summaries = {}
        for branch_id, path in base.BRANCH_PATHS.items():
            setup_started = time.time()
            mod = base.setup_model(DSGE, path)
            mods[branch_id] = mod
            summaries[branch_id] = base.summarize_mod(mod)
            summaries[branch_id]["setup_seconds"] = round(time.time() - setup_started, 6)
        result["setup_status"] = "OK"
        result["setup_summaries"] = summaries
        result["setup_contract_same_ndim"] = all(summary["ndim"] == base.NDIM_EXPECTED for summary in summaries.values())
        result["setup_contract_same_npriors"] = len({summary["npriors"] for summary in summaries.values()}) == 1
        result["setup_contract_same_observables"] = len({tuple(summary["observables"]) for summary in summaries.values()}) == 1
        result["benchmark_phi_contract_pass"] = (
            summaries["l68b_benchmark"]["phi_qeb"] == 0.0
            and summaries["l68b_benchmark"]["phi_qek"] == 0.0
            and summaries["l68a_benchmark"]["phi_qeb"] == 0.0
            and summaries["l68a_benchmark"]["phi_qek"] == 0.0
        )
    except Exception as exc:  # noqa: BLE001
        base.fail_result(result, "setup", exc)
        result["wall_seconds"] = round(time.time() - started, 6)
        base.RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return

    branch_ids = list(base.BRANCH_PATHS.keys())
    try:
        collect_started = time.time()
        common_starts, accepted_rows, rejected_rows = base.collect_common_finite_starts(mods, mods["l68b_benchmark"])
        base.write_common_start_tables(accepted_rows, rejected_rows, branch_ids)
        result["common_start_collection_status"] = "OK"
        result["common_start_collection_seconds"] = round(time.time() - collect_started, 6)
        result["common_start_shape"] = list(common_starts.shape)
        result["common_start_attempts"] = int(len(accepted_rows) + len(rejected_rows))
        result["common_start_rejected_count"] = int(len(rejected_rows))
        result["common_start_table_path"] = str(base.COMMON_START_TABLE_PATH)
        result["rejected_start_table_path"] = str(base.REJECTED_START_TABLE_PATH)
        result["common_start_gate_pass"] = common_starts.shape == (base.TARGET_STARTS, base.NDIM_EXPECTED)
        result["common_start_logprob_summaries"] = {
            branch_id: base.summarize_values([float(row[f"{branch_id}_log_prob"]) for row in accepted_rows])
            for branch_id in branch_ids
        }
    except Exception as exc:  # noqa: BLE001
        base.fail_result(result, "common_start_collection", exc)
        result["wall_seconds"] = round(time.time() - started, 6)
        base.RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return

    backend_rows: list[dict[str, object]] = []
    diagnostic_rows: list[dict[str, object]] = []
    if result.get("common_start_gate_pass"):
        import emcee
        import emcwrap as ew

        base.OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        for branch_id in branch_ids:
            try:
                backend_path = base.OUTPUT_DIR / f"d52_{branch_id}_50step_sampler.h5"
                if backend_path.exists():
                    backend_path.unlink()
                moves = ew.DIMEMove(aimh_prob=0.1, live_dangerously=True)
                mod = mods[branch_id]
                mod.path = str(base.OUTPUT_DIR)
                mod.name = f"d52_{branch_id}_50step"
                mod.description = "D52 two-lane benchmark 50-step posterior-entry preflight only"
                branch_started = time.time()
                mod.mcmc(
                    common_starts,
                    moves=moves,
                    nsteps=base.NSTEPS,
                    tune=1,
                    backend=str(backend_path),
                    update_freq=False,
                    verbose=False,
                    debug=False,
                    skip_initial_state_check=True,
                )
                seconds = time.time() - branch_started
                backend = emcee.backends.HDFBackend(str(backend_path), read_only=True)
                chain = backend.get_chain()
                log_prob_arr = backend.get_log_prob()
                accepted = base.read_accepted_from_hdf(backend_path)
                backend_row = base.summarize_backend(branch_id, backend_path, chain, log_prob_arr, accepted, seconds)
                backend_row["posterior_entry_acceptance_veto_pass"] = (
                    float(backend_row["accepted_fraction_over_steps_walkers"]) > 0.005
                )
                backend_rows.append(backend_row)
                diagnostic_rows.append(diagnostic_row(branch_id, chain, log_prob_arr, accepted))
            except Exception as exc:  # noqa: BLE001
                base.fail_result(result, f"{branch_id}_mcmc", exc)
                backend_rows.append({
                    "branch_id": branch_id,
                    "mechanics_gate_pass": False,
                    "posterior_entry_acceptance_veto_pass": False,
                    "mcmc_status": f"ERROR:{type(exc).__name__}",
                    "error": str(exc),
                })
        base.write_backend_summary(backend_rows)
        write_tsv(
            diagnostic_path,
            diagnostic_rows,
            [
                "branch_id",
                "accepted_sum",
                "accepted_fraction",
                "walker_zero_accept_count",
                "walker_zero_accept_fraction",
                "logprob_first10_count",
                "logprob_first10_min",
                "logprob_first10_median",
                "logprob_first10_max",
                "logprob_first10_mean",
                "logprob_last10_count",
                "logprob_last10_min",
                "logprob_last10_median",
                "logprob_last10_max",
                "logprob_last10_mean",
                "logprob_last10_minus_first10_mean",
                "rough_param_abs_drift_median",
                "rough_param_abs_drift_p95",
                "rough_param_abs_drift_max",
                "diagnostic_status",
            ],
        )
        result["backend_summary_path"] = str(base.BACKEND_SUMMARY_PATH)
        result["posterior_entry_diagnostics_path"] = str(diagnostic_path)
        result["backend_rows"] = backend_rows
        result["posterior_entry_diagnostic_rows"] = diagnostic_rows
        result["bounded_runtime_gate_pass"] = bool(
            len(backend_rows) == len(branch_ids)
            and all(bool(row.get("mechanics_gate_pass")) for row in backend_rows)
            and all(bool(row.get("posterior_entry_acceptance_veto_pass")) for row in backend_rows)
        )
    else:
        result["bounded_runtime_gate_pass"] = False
        result["bounded_runtime_skip_reason"] = "common start gate failed"

    result["source_yaml_hash_final"] = base.sha256(base.SRC_YAML_PATH)
    result["source_data_hash_final"] = base.sha256(base.SRC_DATA_PATH)
    result["source_yaml_unchanged"] = (
        result["source_yaml_hash_final"] == result["local_input_audit"]["source_yaml_hash_initial"]
    )
    result["source_data_unchanged"] = (
        result["source_data_hash_final"] == result["local_input_audit"]["source_data_hash_initial"]
    )
    result["contract_pass"] = bool(
        result["local_input_audit"].get("all_declared_diffs_only")
        and result.get("setup_contract_same_ndim")
        and result.get("setup_contract_same_npriors")
        and result.get("setup_contract_same_observables")
        and result.get("benchmark_phi_contract_pass")
        and result.get("common_start_gate_pass")
        and result.get("bounded_runtime_gate_pass")
        and result.get("source_yaml_unchanged")
        and result.get("source_data_unchanged")
        and set(result.get("branch_ids", [])) == {"l68b_benchmark", "l68a_benchmark"}
    )
    result["wall_seconds"] = round(time.time() - started, 6)
    base.RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
