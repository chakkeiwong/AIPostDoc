#!/usr/bin/env python3
"""D40 prior-start finite-loglike diagnostic for local BGS pydsge assets."""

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

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[7]
PKG_DIR = Path(__file__).resolve().parents[1]
RUN_DIR = Path(__file__).resolve().parent
SRC_DIR = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources"
YAML_PATH = SRC_DIR / "bgs_rnk_exo.yaml"
DATA_PATH = SRC_DIR / "BGS_est_data.csv"

RESULT_PATH = RUN_DIR / "d40_prior_loglike_diagnostic_result.json"
STARTS_PATH = RUN_DIR / "d40_prior_start_logprob_table.tsv"
NONFINITE_PATH = RUN_DIR / "d40_nonfinite_start_summary.tsv"
COMPAT_PATH = RUN_DIR / "d40_compatibility_shim_report.tsv"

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
        COMPAT_ROWS.append({"shim": "numba.cache_false_for_import_preflight", "status": "INSTALLED_IN_PROCESS", "reason": "consistent D37-D39 compatibility"})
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


def row_summary(start: np.ndarray) -> dict[str, float]:
    return {
        "min": float(np.nanmin(start)),
        "max": float(np.nanmax(start)),
        "mean": float(np.nanmean(start)),
        "std": float(np.nanstd(start)),
        "abs_max": float(np.nanmax(np.abs(start))),
    }


def main() -> None:
    started = time.time()
    result: dict[str, object] = {
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "yaml_path": str(YAML_PATH),
        "data_path": str(DATA_PATH),
        "n_starts": 216,
        "seed": 0,
        "non_claims": [
            "no_mcmc",
            "no_posterior",
            "no_convergence",
            "no_branch_truth",
            "no_final_bgs_model",
        ],
    }

    install_numba_cache_shim()
    install_compat_shims()
    install_pydsge_symbol_shim()
    write_compat_report()

    try:
        from pydsge import DSGE
        mod = setup_model(DSGE)
        result["setup_status"] = "OK"
        result["ndim"] = int(getattr(mod, "ndim"))
        starts = mod.get_par("prior", nsamples=result["n_starts"], full=False, verbose=False)
        result["prior_start_status"] = "OK"
        result["prior_start_shape"] = list(starts.shape)
    except Exception as exc:  # noqa: BLE001
        result["setup_or_prior_status"] = "ERROR"
        result["setup_or_prior_error_type"] = type(exc).__name__
        result["setup_or_prior_error"] = str(exc)
        result["setup_or_prior_traceback_tail"] = traceback.format_exc().splitlines()[-40:]
        RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return

    rows: list[dict[str, object]] = []
    nonfinite_rows: list[dict[str, object]] = []
    lprob_values: list[float] = []
    eval_started = time.time()

    for idx, start in enumerate(starts):
        row: dict[str, object] = {"index": idx}
        row.update({f"start_{key}": value for key, value in row_summary(start).items()})
        st = time.time()
        try:
            value = mod.lprob(start, linear=None, verbose=False, lprob_seed="set")
            row["status"] = "OK"
            row["log_prob"] = float(value)
            row["finite"] = bool(math.isfinite(float(value)))
            row["seconds"] = round(time.time() - st, 6)
            if not row["finite"]:
                nonfinite_rows.append(row.copy())
            lprob_values.append(float(value))
        except Exception as exc:  # noqa: BLE001
            row["status"] = "ERROR"
            row["finite"] = False
            row["log_prob"] = "NA"
            row["error_type"] = type(exc).__name__
            row["error"] = str(exc)
            row["seconds"] = round(time.time() - st, 6)
            row["traceback_tail"] = " | ".join(traceback.format_exc().splitlines()[-8:])
            nonfinite_rows.append(row.copy())
        rows.append(row)

    fieldnames = [
        "index", "status", "finite", "log_prob", "seconds",
        "start_min", "start_max", "start_mean", "start_std", "start_abs_max",
        "error_type", "error", "traceback_tail",
    ]
    with STARTS_PATH.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    with NONFINITE_PATH.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(nonfinite_rows)

    finite_values = np.array([v for v in lprob_values if math.isfinite(v)], dtype=float)
    result["eval_seconds"] = round(time.time() - eval_started, 6)
    result["finite_count"] = int(len(finite_values))
    result["nonfinite_count"] = int(len(rows) - len(finite_values))
    result["finite_fraction"] = float(len(finite_values) / len(rows))
    result["error_count"] = int(sum(1 for row in rows if row["status"] == "ERROR"))
    result["negative_infinity_count"] = int(sum(1 for row in rows if row.get("log_prob") == float("-inf")))
    if len(finite_values):
        result["finite_logprob_min"] = float(np.min(finite_values))
        result["finite_logprob_median"] = float(np.median(finite_values))
        result["finite_logprob_max"] = float(np.max(finite_values))
        result["finite_logprob_q05"] = float(np.quantile(finite_values, 0.05))
        result["finite_logprob_q95"] = float(np.quantile(finite_values, 0.95))
    result["nonfinite_indices_first20"] = [int(row["index"]) for row in nonfinite_rows[:20]]
    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
