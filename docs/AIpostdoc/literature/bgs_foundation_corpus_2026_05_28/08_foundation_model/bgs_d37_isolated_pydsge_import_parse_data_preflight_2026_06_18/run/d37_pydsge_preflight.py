#!/usr/bin/env python3
"""D37 pydsge import/parse/data preflight for the local BGS assets."""

from __future__ import annotations

import csv
import argparse
import importlib
import json
import platform
import sys
import traceback
import types
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[7]
PKG_DIR = Path(__file__).resolve().parents[1]
RUN_DIR = Path(__file__).resolve().parent
SRC_DIR = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources"
YAML_PATH = SRC_DIR / "bgs_rnk_exo.yaml"
DATA_PATH = SRC_DIR / "BGS_est_data.csv"

IMPORTS_PATH = RUN_DIR / "import_version_report.tsv"
PREFLIGHT_PATH = RUN_DIR / "pydsge_parse_data_preflight.json"
OBS_PATH = RUN_DIR / "observable_contract.tsv"
COMPAT_PATH = RUN_DIR / "compatibility_shim_report.tsv"


COMPAT_ROWS: list[dict[str, str]] = []


def configure_output_paths(tag: str) -> None:
    """Optionally tag outputs so env-comparator runs do not overwrite evidence."""
    global IMPORTS_PATH, PREFLIGHT_PATH, OBS_PATH, COMPAT_PATH
    safe_tag = "".join(ch if ch.isalnum() or ch in {"_", "-"} else "_" for ch in tag.strip())
    if not safe_tag:
        return
    IMPORTS_PATH = RUN_DIR / f"{safe_tag}_import_version_report.tsv"
    PREFLIGHT_PATH = RUN_DIR / f"{safe_tag}_pydsge_parse_data_preflight.json"
    OBS_PATH = RUN_DIR / f"{safe_tag}_observable_contract.tsv"
    COMPAT_PATH = RUN_DIR / f"{safe_tag}_compatibility_shim_report.tsv"


def install_numba_cache_shim() -> None:
    """Disable import-time Numba cache requests for package-installed grgrlib.

    The old BGS-tagged grgrlib decorates functions with `cache=True` at import
    time. In the current conda-run context Numba may not find a cache locator
    for those installed files, so pydsge can fail before parsing starts. This
    parse-only preflight does not use numerical performance evidence, so the
    local diagnostic can safely convert those decorators to `cache=False`.
    """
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
            "reason": "old grgrlib import-time cache=True decorators fail under conda-run; parse preflight does not depend on compiled-cache performance",
        })
    except Exception as exc:  # noqa: BLE001
        COMPAT_ROWS.append({
            "shim": "numba.cache_false_for_import_preflight",
            "status": f"ERROR:{type(exc).__name__}",
            "reason": str(exc),
        })


def install_compat_shims() -> None:
    """Install in-process shims for known BGS-tag package API drift.

    The BGS-tagged pydsge imports `grgrlib.core`, but the BGS-tagged grgrlib
    wheel exposes the same helpers from `grgrlib.generic`. The BGS-tagged
    grgrlib also lacks `njitted.mvn_logpdf`, while emcwrap imports it directly.
    These shims are in-memory only and are recorded as compatibility evidence.
    """
    try:
        import grgrlib
        import grgrlib.generic as generic

        core = types.ModuleType("grgrlib.core")
        for name in ["map2arr", "timeprint"]:
            if hasattr(generic, name):
                setattr(core, name, getattr(generic, name))
        sys.modules.setdefault("grgrlib.core", core)
        COMPAT_ROWS.append({
            "shim": "grgrlib.core",
            "status": "INSTALLED_IN_PROCESS",
            "reason": "pydsge bgs_version imports historical grgrlib.core; grgrlib bgs_version exposes helpers in generic.py",
        })
    except Exception as exc:  # noqa: BLE001
        COMPAT_ROWS.append({
            "shim": "grgrlib.core",
            "status": f"ERROR:{type(exc).__name__}",
            "reason": str(exc),
        })

    try:
        import numpy as np
        import scipy.stats as ss
        import grgrlib.njitted as njitted

        if not hasattr(njitted, "mvn_logpdf"):
            def mvn_logpdf(x, mean, cov):
                return ss.multivariate_normal(mean=mean, cov=cov).logpdf(np.asarray(x))

            njitted.mvn_logpdf = mvn_logpdf
            COMPAT_ROWS.append({
                "shim": "grgrlib.njitted.mvn_logpdf",
                "status": "INSTALLED_IN_PROCESS",
                "reason": "emcwrap imports mvn_logpdf directly; grgrlib bgs_version lacks it",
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


def write_compat_report() -> None:
    with COMPAT_PATH.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=["shim", "status", "reason"])
        writer.writeheader()
        writer.writerows(COMPAT_ROWS)


def install_pydsge_symbol_shim() -> None:
    """Patch pydsge TSymbol date access for modern SymPy during this process."""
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
            "reason": "pydsge bgs_version assumes SymPy assumptions0 has date/exp_date during early hashing",
        })
    except Exception as exc:  # noqa: BLE001
        COMPAT_ROWS.append({
            "shim": "pydsge.symbols.TSymbol.date_defaults",
            "status": f"ERROR:{type(exc).__name__}",
            "reason": str(exc),
        })


def module_version(name: str) -> str:
    try:
        module = importlib.import_module(name)
    except Exception as exc:  # noqa: BLE001
        return f"IMPORT_ERROR:{type(exc).__name__}:{exc}"
    return str(getattr(module, "__version__", "UNKNOWN"))


def write_import_report() -> None:
    modules = ["pydsge", "grgrlib", "econsieve", "emcwrap", "pandas", "numpy", "scipy", "numba"]
    rows = [
        {"item": "python", "value": sys.version.replace("\n", " ")},
        {"item": "executable", "value": sys.executable},
        {"item": "platform", "value": platform.platform()},
    ]
    rows.extend({"item": f"module:{name}", "value": module_version(name)} for name in modules)
    with IMPORTS_PATH.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=["item", "value"])
        writer.writeheader()
        writer.writerows(rows)


def safe_get_par(mod, name: str):
    try:
        value = mod.get_par(name)
    except Exception as exc:  # noqa: BLE001
        return {"status": f"ERROR:{type(exc).__name__}", "value": str(exc)}
    try:
        return {"status": "OK", "value": float(value)}
    except Exception:  # noqa: BLE001
        return {"status": "OK", "value": str(value)}


def read_bgs_data() -> pd.DataFrame:
    """Read BGS CSV with explicit quarter-start dates.

    The author script uses `parse_dates=True`, but modern pandas/dateutil can
    interpret strings like `1-apr-73` as 2073. For a preflight contract, record
    the intended 1973-2019 quarterly index explicitly.
    """
    data = pd.read_csv(DATA_PATH, sep=";")
    parsed = pd.to_datetime(data["date"], dayfirst=True)
    future_mask = parsed.dt.year > 2026
    if future_mask.any():
        parsed.loc[future_mask] = parsed.loc[future_mask] - pd.DateOffset(years=100)
    data = data.drop(columns=["date"])
    data.index = pd.PeriodIndex(parsed.dt.to_period("Q"), freq="Q").to_timestamp(how="start")
    data.index.name = "date"
    return data


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--tag", default="", help="optional output filename prefix for env-comparator runs")
    args = parser.parse_args()
    configure_output_paths(args.tag)

    install_numba_cache_shim()
    install_compat_shims()
    install_pydsge_symbol_shim()
    write_compat_report()
    write_import_report()
    result: dict[str, object] = {
        "yaml_path": str(YAML_PATH),
        "data_path": str(DATA_PATH),
        "yaml_exists": YAML_PATH.exists(),
        "data_exists": DATA_PATH.exists(),
        "compatibility_shims": COMPAT_ROWS,
        "run_tag": args.tag,
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
    }

    try:
        from pydsge import DSGE
    except Exception as exc:  # noqa: BLE001
        result.update({
            "pydsge_import_status": "ERROR",
            "pydsge_import_error": "".join(traceback.format_exception_only(type(exc), exc)).strip(),
        })
        PREFLIGHT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return

    result["pydsge_import_status"] = "OK"

    mod = None
    try:
        mod = DSGE.read(str(YAML_PATH))
        result["dsge_read_status"] = "OK"
        result["model_name"] = getattr(mod, "name", None)
        result["observables"] = list(getattr(mod, "observables", []) or [])
        result["n_observables"] = len(result["observables"])
        result["elb_level"] = safe_get_par(mod, "elb_level")
    except Exception as exc:  # noqa: BLE001
        result["dsge_read_status"] = "ERROR"
        result["dsge_read_error_type"] = type(exc).__name__
        result["dsge_read_error"] = str(exc)
        result["dsge_read_traceback_tail"] = traceback.format_exc().splitlines()[-20:]

    try:
        data = read_bgs_data()
        result["data_read_status"] = "OK"
        result["data_shape"] = list(data.shape)
        result["data_columns"] = list(data.columns)
        result["data_first_index"] = str(data.index[0])
        result["data_last_index"] = str(data.index[-1])
        result["data_index_monotonic_increasing"] = bool(data.index.is_monotonic_increasing)
        result["data_index_unique"] = bool(data.index.is_unique)
        result["data_missing_total"] = int(data.isna().sum().sum())
        if "FFR" in data.columns:
            result["ffr_min_raw"] = float(data["FFR"].min())
            result["ffr_max_raw"] = float(data["FFR"].max())
            elb_info = result.get("elb_level")
            elb = None
            if isinstance(elb_info, dict) and elb_info.get("status") == "OK":
                try:
                    elb = float(elb_info.get("value"))
                except Exception:  # noqa: BLE001
                    elb = None
            if elb is not None:
                adjusted = data["FFR"].clip(lower=elb)
                result["ffr_min_adjusted_to_elb"] = float(adjusted.min())
                result["ffr_values_below_elb_raw"] = int((data["FFR"] < elb).sum())
                data_for_model = data.copy()
                data_for_model["FFR"] = adjusted
                if mod is not None:
                    try:
                        mod.load_data(data_for_model, start="1973Q1", end="2019Q4")
                        result["model_load_data_status"] = "OK"
                        loaded_data = getattr(mod, "data", None)
                        if loaded_data is not None:
                            result["model_loaded_data_shape"] = list(getattr(loaded_data, "shape", []))
                    except Exception as exc:  # noqa: BLE001
                        result["model_load_data_status"] = "ERROR"
                        result["model_load_data_error_type"] = type(exc).__name__
                        result["model_load_data_error"] = str(exc)
                        result["model_load_data_traceback_tail"] = traceback.format_exc().splitlines()[-20:]
        if mod is not None:
            observables = list(getattr(mod, "observables", []) or [])
            with OBS_PATH.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(
                    handle,
                    delimiter="\t",
                    fieldnames=["observable", "in_data_columns", "data_missing_count"],
                )
                writer.writeheader()
                for obs in observables:
                    writer.writerow({
                        "observable": obs,
                        "in_data_columns": "YES" if obs in data.columns else "NO",
                        "data_missing_count": int(data[obs].isna().sum()) if obs in data.columns else "NA",
                    })
    except Exception as exc:  # noqa: BLE001
        result["data_read_status"] = "ERROR"
        result["data_read_error_type"] = type(exc).__name__
        result["data_read_error"] = str(exc)
        result["data_read_traceback_tail"] = traceback.format_exc().splitlines()[-20:]

    PREFLIGHT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
