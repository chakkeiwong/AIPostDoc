#!/usr/bin/env python3
"""D38 bounded pydsge pre-MCMC setup gate for local BGS assets."""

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
SRC_DIR = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources"
YAML_PATH = SRC_DIR / "bgs_rnk_exo.yaml"
DATA_PATH = SRC_DIR / "BGS_est_data.csv"

RESULT_PATH = RUN_DIR / "d38_pre_mcmc_setup_result.json"
IMPORTS_PATH = RUN_DIR / "d38_import_version_report.tsv"
COMPAT_PATH = RUN_DIR / "d38_compatibility_shim_report.tsv"
OBS_COV_PATH = RUN_DIR / "d38_observation_covariance_diag.tsv"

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
            "reason": "old grgrlib import-time cache=True decorators fail under conda-run; D38 is bounded setup evidence, not cache/performance evidence",
        })
    except Exception as exc:  # noqa: BLE001
        COMPAT_ROWS.append({
            "shim": "numba.cache_false_for_import_preflight",
            "status": f"ERROR:{type(exc).__name__}",
            "reason": str(exc),
        })


def install_compat_shims() -> None:
    try:
        import grgrlib.generic as generic

        core = types.ModuleType("grgrlib.core")
        for name in ["map2arr", "timeprint"]:
            if hasattr(generic, name):
                setattr(core, name, getattr(generic, name))
        sys.modules.setdefault("grgrlib.core", core)
        COMPAT_ROWS.append({
            "shim": "grgrlib.core",
            "status": "INSTALLED_IN_PROCESS",
            "reason": "BGS-tagged pydsge imports historical grgrlib.core; BGS-tagged grgrlib exposes helpers in generic.py",
        })
    except Exception as exc:  # noqa: BLE001
        COMPAT_ROWS.append({
            "shim": "grgrlib.core",
            "status": f"ERROR:{type(exc).__name__}",
            "reason": str(exc),
        })

    try:
        import scipy.stats as ss
        import grgrlib.njitted as njitted

        if not hasattr(njitted, "mvn_logpdf"):
            def mvn_logpdf(x, mean, cov):
                return ss.multivariate_normal(mean=mean, cov=cov).logpdf(np.asarray(x))

            njitted.mvn_logpdf = mvn_logpdf
            COMPAT_ROWS.append({
                "shim": "grgrlib.njitted.mvn_logpdf",
                "status": "INSTALLED_IN_PROCESS",
                "reason": "emcwrap imports mvn_logpdf directly; BGS-tagged grgrlib lacks it",
            })
        else:
            COMPAT_ROWS.append({
                "shim": "grgrlib.njitted.mvn_logpdf",
                "status": "NOT_NEEDED",
                "reason": "attribute already present",
            })
    except Exception as exc:  # noqa: BLE001
        COMPAT_ROWS.append({
            "shim": "grgrlib.njitted.mvn_logpdf",
            "status": f"ERROR:{type(exc).__name__}",
            "reason": str(exc),
        })


def install_pydsge_symbol_shim() -> None:
    try:
        import pydsge.symbols as symbols

        def date(self):
            return self.assumptions0.get("date", getattr(self, "_assumptions", {}).get("date", 0))

        def exp_date(self):
            return self.assumptions0.get("exp_date", getattr(self, "_assumptions", {}).get("exp_date", 0))

        symbols.TSymbol.date = property(date)
        symbols.TSymbol.exp_date = property(exp_date)
        COMPAT_ROWS.append({
            "shim": "pydsge.symbols.TSymbol.date_defaults",
            "status": "INSTALLED_IN_PROCESS",
            "reason": "BGS-tagged pydsge assumes SymPy assumptions0 has date/exp_date during early hashing",
        })
    except Exception as exc:  # noqa: BLE001
        COMPAT_ROWS.append({
            "shim": "pydsge.symbols.TSymbol.date_defaults",
            "status": f"ERROR:{type(exc).__name__}",
            "reason": str(exc),
        })


def module_version(name: str) -> str:
    try:
        module = __import__(name)
    except Exception as exc:  # noqa: BLE001
        return f"IMPORT_ERROR:{type(exc).__name__}:{exc}"
    return str(getattr(module, "__version__", "UNKNOWN"))


def write_reports() -> None:
    with COMPAT_PATH.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=["shim", "status", "reason"])
        writer.writeheader()
        writer.writerows(COMPAT_ROWS)
    rows = [
        {"item": "python", "value": sys.version.replace("\n", " ")},
        {"item": "executable", "value": sys.executable},
        {"item": "platform", "value": platform.platform()},
    ]
    for name in ["pydsge", "grgrlib", "econsieve", "emcwrap", "pandas", "numpy", "scipy", "numba"]:
        rows.append({"item": f"module:{name}", "value": module_version(name)})
    with IMPORTS_PATH.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=["item", "value"])
        writer.writeheader()
        writer.writerows(rows)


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
    result[f"{step}_traceback_tail"] = traceback.format_exc().splitlines()[-30:]


def read_model_and_load_data(DSGE):
    mod = DSGE.read(str(YAML_PATH))
    data = read_bgs_data()
    zlb = float(mod.get_par("elb_level"))
    data = data.copy()
    data["FFR"] = np.maximum(data["FFR"], zlb)
    loaded = mod.load_data(data, start="1973Q1", end="2019Q4")
    return mod, data, loaded, zlb


def main() -> None:
    started = time.time()
    result: dict[str, object] = {
        "yaml_path": str(YAML_PATH),
        "data_path": str(DATA_PATH),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "non_claims": [
            "no_mcmc",
            "no_posterior",
            "no_counterfactual",
            "no_shock_extraction",
            "no_branch_truth",
            "no_final_bgs_model",
        ],
    }

    install_numba_cache_shim()
    install_compat_shims()
    install_pydsge_symbol_shim()
    write_reports()
    result["compatibility_shims"] = COMPAT_ROWS

    try:
        from pydsge import DSGE
    except Exception as exc:  # noqa: BLE001
        fail_step(result, "pydsge_import", exc)
        RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return
    result["pydsge_import_status"] = "OK"

    try:
        mod = DSGE.read(str(YAML_PATH))
        result["dsge_read_status"] = "OK"
        result["model_name"] = getattr(mod, "name", None)
        result["observables"] = list(getattr(mod, "observables", []) or [])
        result["n_observables"] = len(result["observables"])
        data = read_bgs_data()
        result["data_read_status"] = "OK"
        result["data_shape"] = list(data.shape)
        result["data_first_index"] = str(data.index[0])
        result["data_last_index"] = str(data.index[-1])
        result["data_missing_total"] = int(data.isna().sum().sum())
        result["data_index_monotonic_increasing"] = bool(data.index.is_monotonic_increasing)
        result["data_index_unique"] = bool(data.index.is_unique)
        zlb = float(mod.get_par("elb_level"))
        result["elb_level"] = zlb
        result["ffr_min_raw"] = float(data["FFR"].min())
        result["ffr_values_below_elb_raw"] = int((data["FFR"] < zlb).sum())
        data = data.copy()
        data["FFR"] = np.maximum(data["FFR"], zlb)
        result["ffr_min_after_elb"] = float(data["FFR"].min())
        loaded = mod.load_data(data, start="1973Q1", end="2019Q4")
        result["load_data_status"] = "OK"
        result["loaded_data_shape"] = list(loaded.shape)
    except Exception as exc:  # noqa: BLE001
        fail_step(result, "read_or_load_data", exc)
        RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return

    try:
        prep_start = time.time()
        result["prep_estim_attempt"] = "author_script_use_prior_transform"
        mod.prep_estim(N=350, seed=0, verbose=False, use_prior_transform=True)
        result["prep_estim_status"] = "OK"
        result["prep_estim_effective_call"] = "prep_estim(N=350, seed=0, verbose=False, use_prior_transform=True)"
        result["prep_estim_seconds"] = round(time.time() - prep_start, 6)
    except TypeError as exc:
        result["prep_estim_author_script_status"] = "ERROR"
        result["prep_estim_author_script_error"] = str(exc)
        result["prep_estim_author_script_traceback_tail"] = traceback.format_exc().splitlines()[-30:]
        if "use_prior_transform" not in str(exc):
            fail_step(result, "prep_estim", exc)
            RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
            return
        try:
            mod, data, loaded, _zlb = read_model_and_load_data(DSGE)
            prep_start = time.time()
            result["prep_estim_attempt"] = "compatibility_without_use_prior_transform"
            mod.prep_estim(N=350, seed=0, verbose=False)
            result["prep_estim_status"] = "OK"
            result["prep_estim_effective_call"] = "prep_estim(N=350, seed=0, verbose=False)"
            result["prep_estim_seconds"] = round(time.time() - prep_start, 6)
            result["prep_estim_compatibility_repair"] = "DROPPED_UNSUPPORTED_USE_PRIOR_TRANSFORM_FILTERARG"
        except Exception as inner_exc:  # noqa: BLE001
            fail_step(result, "prep_estim_compatibility_retry", inner_exc)
            RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
            return
    except Exception as exc:  # noqa: BLE001
        fail_step(result, "prep_estim", exc)
        RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return

    try:
        result["filter_name"] = getattr(getattr(mod, "filter", None), "name", None)
        result["n_states"] = int(len(getattr(mod, "vv", [])))
        result["n_shocks"] = int(len(getattr(mod, "shocks", [])))
        result["n_priors"] = int(getattr(mod, "ndim", -1))
        result["has_lprob"] = bool(hasattr(mod, "lprob"))
        try:
            ll_value = mod.get_ll(verbose=False)
            result["post_prep_get_ll_status"] = "OK"
            result["post_prep_get_ll_value"] = float(ll_value)
        except Exception as exc:  # noqa: BLE001
            fail_step(result, "post_prep_get_ll", exc)
    except Exception as exc:  # noqa: BLE001
        fail_step(result, "post_prep_metadata", exc)
        RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return

    try:
        obs_cov = mod.create_obs_cov(1e-1)
        ffr_index = mod.observables.index("FFR")
        obs_cov_adjusted = obs_cov.copy()
        obs_cov_adjusted[ffr_index, ffr_index] /= 1e1
        mod.filter.R = obs_cov_adjusted
        result["obs_cov_status"] = "OK"
        result["obs_cov_shape"] = list(obs_cov_adjusted.shape)
        result["ffr_observable_index"] = int(ffr_index)
        result["ffr_obs_cov_before_adjustment"] = float(obs_cov[ffr_index, ffr_index])
        result["ffr_obs_cov_after_adjustment"] = float(obs_cov_adjusted[ffr_index, ffr_index])
        with OBS_COV_PATH.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, delimiter="\t", fieldnames=["observable", "diag_before", "diag_after"])
            writer.writeheader()
            for i, obs in enumerate(mod.observables):
                writer.writerow({
                    "observable": obs,
                    "diag_before": float(obs_cov[i, i]),
                    "diag_after": float(obs_cov_adjusted[i, i]),
                })
    except Exception as exc:  # noqa: BLE001
        fail_step(result, "obs_cov", exc)

    try:
        draw_start = time.time()
        draws = mod.get_par("prior", nsamples=4, full=False, verbose=False)
        result["tiny_prior_sampler_status"] = "OK"
        result["tiny_prior_sampler_route"] = "mod.get_par('prior', nsamples=4, full=False, verbose=False)"
        result["tiny_prior_sampler_seconds"] = round(time.time() - draw_start, 6)
        result["tiny_prior_sampler_shape"] = list(draws.shape)
    except Exception as exc:  # noqa: BLE001
        fail_step(result, "tiny_prior_sampler", exc)

    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
