#!/usr/bin/env python3
"""D43 finite-start filtered 10-step MCMC pilot for local BGS pydsge assets."""

from __future__ import annotations

import csv
import json
import math
import platform
import sys
import time
import traceback
import types
from pathlib import Path

import h5py
import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[7]
RUN_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = RUN_DIR / "output"
SRC_DIR = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources"
YAML_PATH = SRC_DIR / "bgs_rnk_exo.yaml"
DATA_PATH = SRC_DIR / "BGS_est_data.csv"
BACKEND_PATH = OUTPUT_DIR / "d43_10step_sampler.h5"

RESULT_PATH = RUN_DIR / "d43_10step_mcmc_result.json"
REJECTED_PATH = RUN_DIR / "d43_rejected_start_table.tsv"
COMPAT_PATH = RUN_DIR / "d43_compatibility_shim_report.tsv"
STEP_LOGPROB_PATH = RUN_DIR / "d43_step_logprob_summary.tsv"

TARGET_FINITE_STARTS = 108
NSTEPS = 10
NDIM_EXPECTED = 54

COMPAT_ROWS: list[dict[str, str]] = []


def install_numba_cache_shim() -> None:
    try:
        import numba

        original_njit = numba.njit
        original_vectorize = numba.vectorize

        def njit_no_cache(*args, **kwargs):
            kwargs.pop("cache", None)
            return original_njit(*args, **kwargs)

        def vectorize_no_cache(*args, **kwargs):
            kwargs.pop("cache", None)
            return original_vectorize(*args, **kwargs)

        numba.njit = njit_no_cache
        numba.vectorize = vectorize_no_cache
        COMPAT_ROWS.append({"shim": "numba.cache_false_for_import_preflight", "status": "INSTALLED_IN_PROCESS", "reason": "consistent D37-D41 compatibility"})
    except Exception as exc:  # noqa: BLE001
        COMPAT_ROWS.append({"shim": "numba.cache_false_for_import_preflight", "status": f"ERROR:{type(exc).__name__}", "reason": str(exc)})


def install_compat_shims() -> None:
    try:
        import grgrlib.generic as generic

        core = types.ModuleType("grgrlib.core")
        for name in ["map2arr", "timeprint"]:
            if hasattr(generic, name):
                setattr(core, name, getattr(generic, name))
        sys.modules.setdefault("grgrlib.core", core)
        COMPAT_ROWS.append({"shim": "grgrlib.core", "status": "INSTALLED_IN_PROCESS", "reason": "historical pydsge import compatibility"})
    except Exception as exc:  # noqa: BLE001
        COMPAT_ROWS.append({"shim": "grgrlib.core", "status": f"ERROR:{type(exc).__name__}", "reason": str(exc)})

    try:
        import scipy.stats as ss
        import grgrlib.njitted as njitted

        if not hasattr(njitted, "mvn_logpdf"):
            def mvn_logpdf(x, mean, cov):
                return ss.multivariate_normal(mean=mean, cov=cov).logpdf(np.asarray(x))

            njitted.mvn_logpdf = mvn_logpdf
        COMPAT_ROWS.append({"shim": "grgrlib.njitted.mvn_logpdf", "status": "INSTALLED_OR_PRESENT", "reason": "emcwrap compatibility"})
    except Exception as exc:  # noqa: BLE001
        COMPAT_ROWS.append({"shim": "grgrlib.njitted.mvn_logpdf", "status": f"ERROR:{type(exc).__name__}", "reason": str(exc)})


def install_pydsge_symbol_shim() -> None:
    try:
        import pydsge.symbols as symbols

        def date(self):
            return self.assumptions0.get("date", getattr(self, "_assumptions", {}).get("date", 0))

        def exp_date(self):
            return self.assumptions0.get("exp_date", getattr(self, "_assumptions", {}).get("exp_date", 0))

        symbols.TSymbol.date = property(date)
        symbols.TSymbol.exp_date = property(exp_date)
        COMPAT_ROWS.append({"shim": "pydsge.symbols.TSymbol.date_defaults", "status": "INSTALLED_IN_PROCESS", "reason": "SymPy assumption compatibility"})
    except Exception as exc:  # noqa: BLE001
        COMPAT_ROWS.append({"shim": "pydsge.symbols.TSymbol.date_defaults", "status": f"ERROR:{type(exc).__name__}", "reason": str(exc)})


def write_compat_report() -> None:
    with COMPAT_PATH.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=["shim", "status", "reason"])
        writer.writeheader()
        writer.writerows(COMPAT_ROWS)


def read_bgs_data() -> pd.DataFrame:
    data = pd.read_csv(DATA_PATH, sep=";")
    parsed = pd.to_datetime(data["date"], dayfirst=True)
    future_mask = parsed.dt.year > 2026
    if future_mask.any():
        parsed.loc[future_mask] = parsed.loc[future_mask] - pd.DateOffset(years=100)
    data = data.drop(columns=["date"])
    data.index = pd.PeriodIndex(parsed.dt.to_period("Q"), freq="Q").to_timestamp(how="start")
    data.index.name = "date"
    return data


def setup_model(DSGE):
    mod = DSGE.read(str(YAML_PATH))
    data = read_bgs_data()
    zlb = float(mod.get_par("elb_level"))
    data = data.copy()
    data["FFR"] = np.maximum(data["FFR"], zlb)
    mod.load_data(data, start="1973Q1", end="2019Q4")
    mod.prep_estim(N=350, seed=0, verbose=False)
    obs_cov = mod.create_obs_cov(1e-1)
    ffr_index = mod.observables.index("FFR")
    obs_cov[ffr_index, ffr_index] /= 1e1
    mod.filter.R = obs_cov
    return mod


def fail_step(result: dict[str, object], step: str, exc: BaseException) -> None:
    result[f"{step}_status"] = "ERROR"
    result[f"{step}_error_type"] = type(exc).__name__
    result[f"{step}_error"] = str(exc)
    result[f"{step}_traceback_tail"] = traceback.format_exc().splitlines()[-40:]


def start_summary(start: np.ndarray) -> dict[str, float]:
    return {
        "start_min": float(np.nanmin(start)),
        "start_max": float(np.nanmax(start)),
        "start_mean": float(np.nanmean(start)),
        "start_std": float(np.nanstd(start)),
        "start_abs_max": float(np.nanmax(np.abs(start))),
    }


def collect_finite_starts(mod, target_n: int, batch_n: int = 128, max_attempts: int = 512):
    finite = []
    rejected = []
    attempted = 0
    while len(finite) < target_n and attempted < max_attempts:
        need = min(batch_n, max_attempts - attempted)
        draws = mod.get_par("prior", nsamples=need, full=False, verbose=False)
        for draw in draws:
            idx = attempted
            attempted += 1
            row = {"attempt_index": idx}
            row.update(start_summary(draw))
            try:
                lp = mod.lprob(draw, linear=None, verbose=False, lprob_seed="set")
                row["log_prob"] = float(lp)
                row["finite"] = bool(math.isfinite(float(lp)))
                row["status"] = "OK"
            except Exception as exc:  # noqa: BLE001
                row["log_prob"] = "NA"
                row["finite"] = False
                row["status"] = f"ERROR:{type(exc).__name__}"
                row["error"] = str(exc)
            if row["finite"] and len(finite) < target_n:
                finite.append(draw)
            else:
                rejected.append(row)
            if len(finite) >= target_n:
                break
    return np.asarray(finite), rejected, attempted


def write_rejected_table(rejected: list[dict[str, object]]) -> None:
    with REJECTED_PATH.open("w", encoding="utf-8", newline="") as handle:
        fieldnames = ["attempt_index", "status", "finite", "log_prob", "start_min", "start_max", "start_mean", "start_std", "start_abs_max", "error"]
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rejected)


def write_step_logprob_summary(log_prob: np.ndarray) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    with STEP_LOGPROB_PATH.open("w", encoding="utf-8", newline="") as handle:
        fieldnames = ["step_index", "finite_count", "total_count", "min", "median", "max"]
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fieldnames)
        writer.writeheader()
        for step_index, step_values in enumerate(log_prob):
            finite_values = step_values[np.isfinite(step_values)]
            row: dict[str, object] = {
                "step_index": step_index,
                "finite_count": int(finite_values.size),
                "total_count": int(step_values.size),
                "min": float(np.min(finite_values)) if finite_values.size else "NA",
                "median": float(np.median(finite_values)) if finite_values.size else "NA",
                "max": float(np.max(finite_values)) if finite_values.size else "NA",
            }
            writer.writerow(row)
            rows.append(row)
    return rows


def read_accepted_from_hdf(path: Path) -> np.ndarray:
    with h5py.File(path, "r") as handle:
        return np.asarray(handle["mcmc"]["accepted"])


def main() -> None:
    started = time.time()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    result: dict[str, object] = {
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "yaml_path": str(YAML_PATH),
        "data_path": str(DATA_PATH),
        "backend_path": str(BACKEND_PATH),
        "target_finite_starts": TARGET_FINITE_STARTS,
        "nsteps": NSTEPS,
        "non_claims": [
            "no_posterior",
            "no_convergence",
            "no_counterfactual",
            "no_shock_extraction",
            "no_branch_truth",
            "no_final_bgs_model",
            "no_headline_qe_claim",
        ],
    }

    install_numba_cache_shim()
    install_compat_shims()
    install_pydsge_symbol_shim()
    write_compat_report()

    try:
        import emcee
        import emcwrap as ew
        from pydsge import DSGE

        setup_started = time.time()
        mod = setup_model(DSGE)
        result["setup_status"] = "OK"
        result["setup_seconds"] = round(time.time() - setup_started, 6)
        result["ndim"] = int(getattr(mod, "ndim"))
        result["observables"] = list(getattr(mod, "observables", []))
        result["npriors"] = len(getattr(mod, "priors", []))
    except Exception as exc:  # noqa: BLE001
        fail_step(result, "setup", exc)
        RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return

    try:
        collect_started = time.time()
        starts, rejected, attempted = collect_finite_starts(mod, target_n=TARGET_FINITE_STARTS)
        result["finite_start_collection_status"] = "OK"
        result["finite_start_collection_seconds"] = round(time.time() - collect_started, 6)
        result["starts_attempted"] = int(attempted)
        result["rejected_start_count"] = int(len(rejected))
        result["finite_start_shape"] = list(starts.shape)
        write_rejected_table(rejected)
        if starts.shape != (TARGET_FINITE_STARTS, NDIM_EXPECTED):
            result["finite_start_collection_status"] = "ERROR_UNEXPECTED_FINITE_START_SHAPE"
            RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
            return
    except Exception as exc:  # noqa: BLE001
        fail_step(result, "finite_start_collection", exc)
        RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return

    try:
        if BACKEND_PATH.exists():
            BACKEND_PATH.unlink()
        moves = ew.DIMEMove(aimh_prob=0.1, live_dangerously=True)
        mod.path = str(OUTPUT_DIR)
        mod.name = "d43_10step"
        mod.description = "D43 10-step mechanics pilot only"
        run_started = time.time()
        mod.mcmc(
            starts,
            moves=moves,
            nsteps=NSTEPS,
            tune=1,
            backend=str(BACKEND_PATH),
            update_freq=False,
            verbose=False,
            debug=False,
            skip_initial_state_check=True,
        )
        result["mcmc_status"] = "OK"
        result["mcmc_seconds"] = round(time.time() - run_started, 6)
        result["mcmc_seconds_per_step"] = round(result["mcmc_seconds"] / NSTEPS, 6)
    except Exception as exc:  # noqa: BLE001
        fail_step(result, "mcmc", exc)
        RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return

    try:
        backend = emcee.backends.HDFBackend(str(BACKEND_PATH), read_only=True)
        chain = backend.get_chain()
        log_prob = backend.get_log_prob()
        accepted = read_accepted_from_hdf(BACKEND_PATH)
        step_rows = write_step_logprob_summary(log_prob)
        finite_count = int(np.isfinite(log_prob).sum())
        total_count = int(log_prob.size)
        result["backend_read_status"] = "OK"
        result["backend_exists"] = BACKEND_PATH.exists()
        result["backend_size_bytes"] = BACKEND_PATH.stat().st_size if BACKEND_PATH.exists() else 0
        result["backend_chain_shape"] = list(chain.shape)
        result["backend_log_prob_shape"] = list(log_prob.shape)
        result["backend_log_prob_finite_count"] = finite_count
        result["backend_log_prob_total_count"] = total_count
        result["backend_log_prob_all_finite"] = finite_count == total_count
        result["backend_log_prob_min"] = float(np.nanmin(log_prob))
        result["backend_log_prob_median"] = float(np.nanmedian(log_prob))
        result["backend_log_prob_max"] = float(np.nanmax(log_prob))
        result["step_logprob_summary_path"] = str(STEP_LOGPROB_PATH)
        result["step_logprob_rows"] = step_rows
        if accepted.size:
            accepted_sum = int(np.sum(accepted))
            result["accepted_shape"] = list(accepted.shape)
            result["accepted_sum"] = accepted_sum
            result["accepted_fraction_over_steps_walkers"] = round(accepted_sum / (NSTEPS * TARGET_FINITE_STARTS), 8)
        result["contract_pass"] = bool(
            result["backend_chain_shape"] == [NSTEPS, TARGET_FINITE_STARTS, NDIM_EXPECTED]
            and result["backend_log_prob_shape"] == [NSTEPS, TARGET_FINITE_STARTS]
            and result["backend_log_prob_all_finite"]
            and int(result.get("accepted_sum", 0)) > 0
        )
    except Exception as exc:  # noqa: BLE001
        fail_step(result, "backend_read", exc)

    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
