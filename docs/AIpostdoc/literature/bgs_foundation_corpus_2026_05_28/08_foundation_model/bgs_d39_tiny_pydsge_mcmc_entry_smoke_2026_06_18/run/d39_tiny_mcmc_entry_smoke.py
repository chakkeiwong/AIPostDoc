#!/usr/bin/env python3
"""D39 tiny pydsge MCMC API/storage entry smoke for local BGS assets."""

from __future__ import annotations

import csv
import json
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
OUTPUT_DIR = RUN_DIR / "output"
SRC_DIR = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources"
YAML_PATH = SRC_DIR / "bgs_rnk_exo.yaml"
DATA_PATH = SRC_DIR / "BGS_est_data.csv"
BACKEND_PATH = OUTPUT_DIR / "d39_tiny_sampler.h5"

RESULT_PATH = RUN_DIR / "d39_tiny_mcmc_entry_result.json"
COMPAT_PATH = RUN_DIR / "d39_compatibility_shim_report.tsv"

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
        COMPAT_ROWS.append({
            "shim": "numba.cache_false_for_import_preflight",
            "status": "INSTALLED_IN_PROCESS",
            "reason": "old grgrlib import-time cache=True decorators fail under conda-run; D39 is API/storage smoke evidence",
        })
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


def fail_step(result: dict[str, object], step: str, exc: BaseException) -> None:
    result[f"{step}_status"] = "ERROR"
    result[f"{step}_error_type"] = type(exc).__name__
    result[f"{step}_error"] = str(exc)
    result[f"{step}_traceback_tail"] = traceback.format_exc().splitlines()[-40:]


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
        "smoke_contract": "one_step_api_storage_only",
        "non_claims": [
            "no_posterior",
            "no_convergence",
            "no_counterfactual",
            "no_shock_extraction",
            "no_branch_truth",
            "no_final_bgs_model",
        ],
    }

    install_numba_cache_shim()
    install_compat_shims()
    install_pydsge_symbol_shim()
    write_compat_report()
    result["compatibility_shims"] = COMPAT_ROWS

    try:
        import emcee
        import emcwrap as ew
        from pydsge import DSGE
    except Exception as exc:  # noqa: BLE001
        fail_step(result, "imports", exc)
        RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return

    result["emcee_version"] = getattr(emcee, "__version__", "UNKNOWN")
    result["emcwrap_version"] = getattr(ew, "__version__", "UNKNOWN")

    try:
        mod = setup_model(DSGE)
        result["setup_status"] = "OK"
        result["ndim"] = int(getattr(mod, "ndim"))
        result["nobs"] = int(getattr(mod, "nobs"))
        result["nwalks"] = max(108, 2 * int(getattr(mod, "ndim")))
        result["nsteps"] = 1
        result["live_dangerously"] = True
    except Exception as exc:  # noqa: BLE001
        fail_step(result, "setup", exc)
        RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return

    try:
        starts = mod.get_par("prior", nsamples=result["nwalks"], full=False, verbose=False)
        result["prior_start_status"] = "OK"
        result["prior_start_shape"] = list(starts.shape)
    except Exception as exc:  # noqa: BLE001
        fail_step(result, "prior_start", exc)
        RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return

    try:
        moves = ew.DIMEMove(aimh_prob=0.1, live_dangerously=True)
        result["move_status"] = "OK"
        result["move_class"] = type(moves).__name__
    except Exception as exc:  # noqa: BLE001
        fail_step(result, "move", exc)
        RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return

    try:
        if BACKEND_PATH.exists():
            BACKEND_PATH.unlink()
        mcmc_start = time.time()
        mod.path = str(OUTPUT_DIR)
        mod.name = "d39_tiny"
        mod.description = "D39 one-step API/storage smoke only"
        mod.mcmc(
            starts,
            moves=moves,
            nsteps=1,
            tune=1,
            backend=str(BACKEND_PATH),
            update_freq=False,
            verbose=False,
            debug=False,
            skip_initial_state_check=True,
        )
        result["mcmc_entry_status"] = "OK"
        result["mcmc_entry_seconds"] = round(time.time() - mcmc_start, 6)
    except Exception as exc:  # noqa: BLE001
        fail_step(result, "mcmc_entry", exc)
        RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return

    try:
        backend = emcee.backends.HDFBackend(str(BACKEND_PATH), read_only=True)
        chain = backend.get_chain()
        log_prob = backend.get_log_prob()
        result["backend_read_status"] = "OK"
        result["backend_exists"] = BACKEND_PATH.exists()
        result["backend_size_bytes"] = BACKEND_PATH.stat().st_size if BACKEND_PATH.exists() else 0
        result["backend_chain_shape"] = list(chain.shape)
        result["backend_log_prob_shape"] = list(log_prob.shape)
        result["backend_log_prob_finite_count"] = int(np.isfinite(log_prob).sum())
    except Exception as exc:  # noqa: BLE001
        fail_step(result, "backend_read", exc)

    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
