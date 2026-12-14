#!/usr/bin/env python3
"""D70 pydsge/Dynare data-window and filter alignment diagnostics."""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import math
import os
import platform
import re
import shutil
import subprocess
import sys
import time
import traceback
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PKG_DIR = Path(__file__).resolve().parents[1]
RUN_DIR = Path(__file__).resolve().parent
LOCAL_INPUT_DIR = PKG_DIR / "local_inputs"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
SRC_DIR = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources"

D68_DIR = FOUNDATION / "bgs_d68_pydsge_setup_loglike_parity_preflight_2026_06_22"
D68_RUNNER = D68_DIR / "run/d68_pydsge_setup_loglike_preflight.py"
SRC_DATA_PATH = SRC_DIR / "BGS_est_data.csv"
LOCAL_DATA_PATH = LOCAL_INPUT_DIR / "BGS_est_data_d70_copy.csv"
AUTHOR_SCRIPT_PATH = SRC_DIR / "projectlib_bgs_estimation_script_raw.py"
AUTHOR_QE_SCRIPT_PATH = FOUNDATION / "bgs_historical_predecessor_baseline_2026_06_07/bgs_line64_external_source_erratum_retrieval_2026_06_10/downloads/projectlib_qe_bgs_estimation.py"

RESULT_PATH = RUN_DIR / "d70_data_window_filter_alignment_result.json"
SOURCE_AUDIT_PATH = PKG_DIR / "d70_source_artifact_audit.tsv"
RAW_DATE_TABLE_PATH = RUN_DIR / "d70_raw_date_parse_table.tsv"
WINDOW_SWEEP_PATH = RUN_DIR / "d70_pydsge_window_sweep.tsv"
FILTER_CONTRACT_PATH = RUN_DIR / "d70_filter_contract.tsv"
COMPONENT_TABLE_PATH = RUN_DIR / "d70_component_by_window.tsv"
DYNA_OPTIONS_PATH = RUN_DIR / "d70_dynare_options.tsv"
EXCLUDED_ROWS_PATH = RUN_DIR / "d70_window_excluded_rows.tsv"

CANDIDATES = {
    "D63": {
        "pydsge_yaml": D68_DIR / "local_inputs/bgs_rnk_exo_l68a_d63_restricted.yaml",
        "pydsge_data": D68_DIR / "local_inputs/BGS_est_data_d68_copy.csv",
        "dynare_data": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/BGS_est_data_d63.csv",
        "dynare_mod": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mh40.mod",
        "dynare_mode": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mode.mat",
        "dynare_mh_mode": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mh40/Output/d63_candidate_mh40_mh_mode.mat",
        "dynare_chain": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mh40/metropolis/d63_candidate_mh40_mh1_blck1.mat",
    },
    "D64": {
        "pydsge_yaml": D68_DIR / "local_inputs/bgs_rnk_exo_l68a_d64_restricted.yaml",
        "pydsge_data": D68_DIR / "local_inputs/BGS_est_data_d68_copy.csv",
        "dynare_data": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/BGS_est_data_d64.csv",
        "dynare_mod": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64i_integrated_candidate_mh40.mod",
        "dynare_mode": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64h_pac_theta_phiy_levfix/Output/d64h_pac_theta_phiy_levfix_mode.mat",
        "dynare_mh_mode": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64i_integrated_candidate_mh40/Output/d64i_integrated_candidate_mh40_mh_mode.mat",
        "dynare_chain": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64i_integrated_candidate_mh40/metropolis/d64i_integrated_candidate_mh40_mh1_blck1.mat",
    },
}

WINDOWS = [
    ("author_1973Q1_2019Q4", "1973Q1", "2019Q4", "author full-sample script window; modern pandas timestamp slicing drops 2019-10-01"),
    ("author_start_plus_year_end", "1973Q1", "2019", "same start, calendar-year end; includes 2019Q4 on timestamp index"),
    ("explicit_timestamp_bounds", "1973-04-01", "2019-10-01", "explicit source-data first and last timestamps"),
    ("exclusive_next_quarter_end", "1973Q1", "2020Q1", "quarter-string end moved one quarter forward to include 2019Q4"),
    ("data_start_next_year_end", "1973-04-01", "2020-01-01", "explicit first timestamp and next-quarter timestamp"),
    ("no_window", None, None, "all corrected data rows"),
    ("qe_author_1998Q1_no_end", "1998Q1", None, "downloaded QE script window, not a D63/D64 full-sample comparator"),
]

COMPONENT_WINDOWS = [
    ("author_186", "1973Q1", "2019Q4"),
    ("repaired_187_explicit", "1973-04-01", "2019-10-01"),
    ("repaired_187_year_end", "1973Q1", "2019"),
]


def load_d68():
    spec = importlib.util.spec_from_file_location("d68_runner", D68_RUNNER)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load D68 runner from {D68_RUNNER}")
    module = importlib.util.module_from_spec(spec)
    sys.modules["d68_runner"] = module
    spec.loader.exec_module(module)
    return module


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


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


def write_tsv(path: Path, rows: list[dict[str, Any]], fieldnames: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def fail_result(result: dict[str, Any], step: str, exc: BaseException) -> None:
    result[f"{step}_status"] = "ERROR"
    result[f"{step}_error_type"] = type(exc).__name__
    result[f"{step}_error"] = str(exc)
    result[f"{step}_traceback_tail"] = traceback.format_exc().splitlines()[-40:]


def csv_row_count(path: Path) -> int:
    first = path.read_text(encoding="utf-8").splitlines()[0]
    delimiter = ";" if first.count(";") > first.count(",") else ","
    with path.open(newline="", encoding="utf-8") as handle:
        return sum(1 for _ in csv.reader(handle, delimiter=delimiter)) - 1


def parse_dynare_estimation_options(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    match = re.search(r"estimation\s*\((.*?)\)\s*;", text, re.S)
    if not match:
        return {"estimation_command_found": False}
    body = match.group(1)
    options: dict[str, Any] = {"estimation_command_found": True}
    for raw in re.split(r",", body):
        part = raw.strip()
        if not part:
            continue
        if "=" in part:
            key, value = part.split("=", 1)
            key = key.strip()
            value = value.strip().strip("'\"")
            if re.fullmatch(r"-?\d+", value):
                options[key] = int(value)
            elif re.fullmatch(r"-?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?", value):
                options[key] = float(value)
            else:
                options[key] = value
        else:
            options[part] = True
    return options


def author_style_parse() -> pd.DataFrame:
    return pd.read_csv(LOCAL_DATA_PATH, sep=";", index_col="date", parse_dates=True)


def corrected_parse() -> tuple[pd.DataFrame, pd.Series, pd.Series]:
    raw = pd.read_csv(LOCAL_DATA_PATH, sep=";")
    author_parsed = pd.to_datetime(raw["date"], dayfirst=True)
    corrected = author_parsed.copy()
    future_mask = corrected.dt.year > 2026
    corrected.loc[future_mask] = corrected.loc[future_mask] - pd.DateOffset(years=100)
    data = raw.drop(columns=["date"])
    data.index = pd.PeriodIndex(corrected.dt.to_period("Q"), freq="Q").to_timestamp(how="start")
    data.index.name = "date"
    return data, author_parsed, corrected


def date_parse_rows() -> tuple[pd.DataFrame, list[dict[str, Any]], dict[str, Any]]:
    raw = pd.read_csv(LOCAL_DATA_PATH, sep=";")
    corrected_data, author_parsed, corrected = corrected_parse()
    rows: list[dict[str, Any]] = []
    for idx, raw_date in enumerate(raw["date"].tolist()):
        rows.append({
            "row_index_1based": idx + 1,
            "raw_date": raw_date,
            "author_style_parse": str(author_parsed.iloc[idx]),
            "century_corrected_parse": str(corrected.iloc[idx]),
            "corrected_timestamp_index": str(corrected_data.index[idx]),
            "quarter": str(corrected_data.index[idx].to_period("Q")),
            "author_parse_year_gt_2026": bool(author_parsed.iloc[idx].year > 2026),
        })
    summary = {
        "raw_rows": int(len(raw)),
        "author_style_first_index": str(author_style_parse().index[0]),
        "author_style_last_index": str(author_style_parse().index[-1]),
        "century_corrected_first_index": str(corrected_data.index[0]),
        "century_corrected_last_index": str(corrected_data.index[-1]),
        "author_style_year_gt_2026_count": int((author_parsed.dt.year > 2026).sum()),
        "corrected_missing_total": int(corrected_data.isna().sum().sum()),
        "corrected_index_unique": bool(corrected_data.index.is_unique),
        "corrected_index_monotonic_increasing": bool(corrected_data.index.is_monotonic_increasing),
    }
    return corrected_data, rows, summary


def mat_names(values: np.ndarray) -> list[str]:
    names: list[str] = []
    for item in values[:, 0]:
        if isinstance(item, np.ndarray):
            names.append(str(item[0]))
        else:
            names.append(str(item))
    return names


def read_mode_vector(path: Path, d68, prior_names: list[str]) -> tuple[np.ndarray, bool, list[str]]:
    data = sio.loadmat(path)
    dynare_names = mat_names(data["parameter_names"])
    values = data["xparam1"].reshape(-1)
    mapped = {
        d68.SHOCK_NAME_MAP.get(name, name): float(value)
        for name, value in zip(dynare_names, values)
    }
    vector: list[float] = []
    missing: list[str] = []
    for name in prior_names:
        if name in mapped:
            vector.append(float(mapped[name]))
        else:
            missing.append(name)
    return np.asarray(vector, dtype=float), not missing, missing


def dynare_logpo2_max(path: Path) -> float:
    chain = sio.loadmat(path)
    return float(np.max(chain["logpo2"].reshape(-1)))


def dynare_mode_fval(path: Path) -> float:
    data = sio.loadmat(path)
    return float(data["fval"].reshape(-1)[0])


def load_with_window(mod, data: pd.DataFrame, start: str | None, end: str | None):
    kwargs: dict[str, Any] = {}
    if start is not None:
        kwargs["start"] = start
    if end is not None:
        kwargs["end"] = end
    return mod.load_data(data.copy(), **kwargs)


def index_summary(df: pd.DataFrame) -> dict[str, Any]:
    return {
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "first_index": str(df.index[0]) if len(df.index) else "NA",
        "last_index": str(df.index[-1]) if len(df.index) else "NA",
        "first_quarter": str(df.index[0].to_period("Q")) if len(df.index) else "NA",
        "last_quarter": str(df.index[-1].to_period("Q")) if len(df.index) else "NA",
    }


def inspect_filter_attrs(mod) -> dict[str, Any]:
    filt = getattr(mod, "filter", None)
    attrs: dict[str, Any] = {
        "mod_data_shape": list(getattr(mod, "data").shape) if hasattr(mod, "data") else "NA",
        "mod_Z_shape": list(getattr(mod, "Z").shape) if hasattr(mod, "Z") else "NA",
        "filter_name": getattr(filt, "name", "NA"),
        "filter_N": getattr(filt, "N", "NA"),
        "filter_reduced_form": getattr(filt, "reduced_form", "NA"),
        "filter_R_shape": list(getattr(filt, "R").shape) if hasattr(filt, "R") else "NA",
        "filter_Q_shape": list(getattr(filt, "Q").shape) if hasattr(filt, "Q") else "NA",
        "filter_P_shape": list(getattr(filt, "P").shape) if hasattr(filt, "P") else "NA",
        "filter_init_cov_is_none": getattr(filt, "init_cov", "NA") is None if filt is not None else "NA",
        "fdict_seed": mod.fdict.get("seed", "NA") if hasattr(mod, "fdict") else "NA",
        "fdict_filter_n": mod.fdict.get("filter_n", "NA") if hasattr(mod, "fdict") else "NA",
        "fdict_linear": mod.fdict.get("linear", "NA") if hasattr(mod, "fdict") else "NA",
    }
    return attrs


def source_window_evidence() -> dict[str, Any]:
    evidence: dict[str, Any] = {}
    for key, path in [
        ("full_sample_author_script", AUTHOR_SCRIPT_PATH),
        ("downloaded_qe_author_script", AUTHOR_QE_SCRIPT_PATH),
    ]:
        if not path.exists():
            evidence[key] = {"exists": False}
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        evidence[key] = {
            "exists": True,
            "path": str(path),
            "sha256": sha256(path),
            "load_data_lines": [line.strip() for line in text.splitlines() if "load_data" in line],
            "read_csv_lines": [line.strip() for line in text.splitlines() if "read_csv" in line],
        }
    return evidence


def main() -> None:
    started = time.time()
    result: dict[str, Any] = {
        "phase": "D70",
        "role": "bounded_no_mcmc_data_window_filter_alignment_repair",
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "git_commit": git_commit(ROOT),
        "command": "timeout 1800 conda run -n bgs-pydsge-py38 python " + str(Path(__file__)),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "non_claims": [
            "no_source_edit",
            "no_mcmc",
            "no_posterior_validity",
            "no_convergence",
            "no_pydsge_dynare_equivalence",
            "no_final_bgs_truth",
            "no_shock_extraction",
            "no_counterfactual",
        ],
    }

    LOCAL_INPUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copy2(SRC_DATA_PATH, LOCAL_DATA_PATH)

    try:
        d68 = load_d68()
        d68.LOCAL_DATA_PATH = LOCAL_DATA_PATH
        d68.COMPAT_PATH = RUN_DIR / "d70_compatibility_shim_report.tsv"
        d68.COMPAT_ROWS = []
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "load_d68_runner", exc)
        RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return

    source_rows: list[dict[str, Any]] = [
        {"candidate": "ALL", "role": "source_data", "path": str(SRC_DATA_PATH), "exists": SRC_DATA_PATH.exists(), "sha256": sha256(SRC_DATA_PATH)},
        {"candidate": "ALL", "role": "local_data_copy", "path": str(LOCAL_DATA_PATH), "exists": LOCAL_DATA_PATH.exists(), "sha256": sha256(LOCAL_DATA_PATH)},
    ]
    for candidate, paths in CANDIDATES.items():
        for role, path in paths.items():
            source_rows.append({
                "candidate": candidate,
                "role": role,
                "path": str(path),
                "exists": path.exists(),
                "sha256": sha256(path) if path.exists() and path.is_file() else "NA",
            })
    write_tsv(SOURCE_AUDIT_PATH, source_rows, ["candidate", "role", "path", "exists", "sha256"])
    missing = [row for row in source_rows if not row["exists"]]
    if missing:
        result["source_artifact_status"] = "MISSING"
        result["missing_artifacts"] = missing
        RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return
    result["source_artifact_status"] = "OK"
    result["source_window_evidence"] = source_window_evidence()

    try:
        corrected_data, raw_rows, parse_summary = date_parse_rows()
        write_tsv(
            RAW_DATE_TABLE_PATH,
            raw_rows,
            [
                "row_index_1based",
                "raw_date",
                "author_style_parse",
                "century_corrected_parse",
                "corrected_timestamp_index",
                "quarter",
                "author_parse_year_gt_2026",
            ],
        )
        result["date_parse_summary"] = parse_summary
        result["raw_date_table_path"] = str(RAW_DATE_TABLE_PATH)
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "date_parse", exc)
        RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return

    d68.install_numba_cache_shim()
    d68.install_compat_shims()
    d68.install_pydsge_symbol_shim()
    d68.write_compat_report()

    try:
        from pydsge import DSGE
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "pydsge_import", exc)
        RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return
    result["pydsge_import_status"] = "OK"

    window_rows: list[dict[str, Any]] = []
    excluded_rows: list[dict[str, Any]] = []
    filter_rows: list[dict[str, Any]] = []
    component_rows: list[dict[str, Any]] = []
    dynare_rows: list[dict[str, Any]] = []
    candidate_results: dict[str, Any] = {}

    try:
        for candidate, paths in CANDIDATES.items():
            dynare_options = parse_dynare_estimation_options(paths["dynare_mod"])
            dynare_data_rows = csv_row_count(paths["dynare_data"])
            dynare_rows.append({
                "candidate": candidate,
                "dynare_data_rows": dynare_data_rows,
                "first_obs": dynare_options.get("first_obs", "NA"),
                "nobs": dynare_options.get("nobs", "NA"),
                "lik_init": dynare_options.get("lik_init", "NA"),
                "prefilter": dynare_options.get("prefilter", "NA"),
                "presample": dynare_options.get("presample", "NA"),
                "datafile": dynare_options.get("datafile", "NA"),
                "mode_file": dynare_options.get("mode_file", "NA"),
            })

            mod_for_windows = DSGE.read(str(paths["pydsge_yaml"]))
            zlb = float(mod_for_windows.get_par("elb_level"))
            data = corrected_data.copy()
            ffr_raw_below_elb = int((data["FFR"] < zlb).sum())
            data["FFR"] = np.maximum(data["FFR"], zlb)
            all_index = pd.Index(data.index)

            for window_id, start_value, end_value, rationale in WINDOWS:
                try:
                    manual = data.loc[str(start_value) if start_value is not None else None : str(end_value) if end_value is not None else None]
                    loaded = load_with_window(mod_for_windows, data, start_value, end_value)
                    included = pd.Index(loaded.index)
                    excluded = all_index.difference(included)
                    row = {
                        "candidate": candidate,
                        "window_id": window_id,
                        "start": start_value if start_value is not None else "None",
                        "end": end_value if end_value is not None else "None",
                        "rationale": rationale,
                        "status": "OK",
                        "manual_pandas_rows": int(manual.shape[0]),
                        "pydsge_loaded_rows": int(loaded.shape[0]),
                        "manual_first_index": str(manual.index[0]) if len(manual.index) else "NA",
                        "manual_last_index": str(manual.index[-1]) if len(manual.index) else "NA",
                        "pydsge_first_index": str(loaded.index[0]) if len(loaded.index) else "NA",
                        "pydsge_last_index": str(loaded.index[-1]) if len(loaded.index) else "NA",
                        "pydsge_last_quarter": str(loaded.index[-1].to_period("Q")) if len(loaded.index) else "NA",
                        "excluded_count_from_full_corrected": int(len(excluded)),
                        "excludes_2019Q4": bool(pd.Timestamp("2019-10-01") in excluded),
                        "ffr_raw_below_elb_count": ffr_raw_below_elb,
                        "ffr_min_after_elb": float(data["FFR"].min()),
                    }
                    window_rows.append(row)
                    for excluded_index in excluded:
                        excluded_rows.append({
                            "candidate": candidate,
                            "window_id": window_id,
                            "excluded_index": str(excluded_index),
                            "excluded_quarter": str(excluded_index.to_period("Q")),
                        })
                except Exception as exc:  # noqa: BLE001
                    window_rows.append({
                        "candidate": candidate,
                        "window_id": window_id,
                        "start": start_value if start_value is not None else "None",
                        "end": end_value if end_value is not None else "None",
                        "rationale": rationale,
                        "status": f"ERROR:{type(exc).__name__}:{exc}",
                    })

            prior_names_cache: list[str] | None = None
            vector_cache: np.ndarray | None = None
            vector_complete = False
            vector_missing: list[str] = []
            dynare_chain_max = dynare_logpo2_max(paths["dynare_chain"])
            dynare_mode_value = dynare_mode_fval(paths["dynare_mode"])
            dynare_mh_mode_value = dynare_mode_fval(paths["dynare_mh_mode"])

            candidate_results[candidate] = {
                "dynare_data_rows": dynare_data_rows,
                "dynare_options": dynare_options,
                "component_windows": {},
            }

            for window_id, start_value, end_value in COMPONENT_WINDOWS:
                row: dict[str, Any] = {
                    "candidate": candidate,
                    "window_id": window_id,
                    "start": start_value,
                    "end": end_value,
                    "dynare_data_rows": dynare_data_rows,
                    "dynare_estimation_nobs": dynare_options.get("nobs", "NA"),
                    "dynare_estimation_lik_init": dynare_options.get("lik_init", "NA"),
                    "dynare_estimation_prefilter": dynare_options.get("prefilter", "NA"),
                    "dynare_chain_logpo2_max": dynare_chain_max,
                    "dynare_mode_fval": dynare_mode_value,
                    "dynare_mh_mode_fval": dynare_mh_mode_value,
                }
                try:
                    mod = DSGE.read(str(paths["pydsge_yaml"]))
                    zlb = float(mod.get_par("elb_level"))
                    data_for_window = corrected_data.copy()
                    data_for_window["FFR"] = np.maximum(data_for_window["FFR"], zlb)
                    loaded = load_with_window(mod, data_for_window, start_value, end_value)
                    mod.prep_estim(N=350, seed=0, verbose=False)
                    obs_cov = mod.create_obs_cov(1e-1)
                    ffr_index = mod.observables.index("FFR")
                    obs_cov[ffr_index, ffr_index] /= 1e1
                    mod.filter.R = obs_cov

                    prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
                    if prior_names_cache is None:
                        prior_names_cache = prior_names
                        vector_cache, vector_complete, vector_missing = read_mode_vector(paths["dynare_mode"], d68, prior_names)
                    if prior_names != prior_names_cache:
                        vector_cache, vector_complete, vector_missing = read_mode_vector(paths["dynare_mode"], d68, prior_names)
                        prior_names_cache = prior_names
                    if vector_cache is None:
                        raise RuntimeError("mode vector cache not initialized")

                    lprior = float(mod.lprior(vector_cache)) if vector_complete else math.nan
                    llike = float(mod.llike(vector_cache, mod.par_fix.copy(), None, False, mod.fdict["seed"])) if vector_complete else math.nan
                    lprob = float(mod.lprob(vector_cache, linear=None, verbose=False, lprob_seed="set")) if vector_complete else math.nan
                    get_ll_value = float(mod.get_ll(seed=mod.fdict["seed"]))
                    row.update({
                        "status": "OK",
                        "pydsge_loaded_rows": int(loaded.shape[0]),
                        "pydsge_first_index": str(loaded.index[0]) if len(loaded.index) else "NA",
                        "pydsge_last_index": str(loaded.index[-1]) if len(loaded.index) else "NA",
                        "pydsge_last_quarter": str(loaded.index[-1].to_period("Q")) if len(loaded.index) else "NA",
                        "projection_complete": vector_complete,
                        "projection_missing": ",".join(vector_missing),
                        "pydsge_lprior": lprior,
                        "pydsge_llike": llike,
                        "pydsge_lprob": lprob,
                        "pydsge_get_ll_after_obs_cov": get_ll_value,
                        "pydsge_lprob_minus_dynare_logpo2_max": lprob - dynare_chain_max,
                        "pydsge_llike_minus_dynare_logpo2_max": llike - dynare_chain_max,
                        "abs_lprob_gap_to_dynare_logpo2_max": abs(lprob - dynare_chain_max),
                        "abs_llike_gap_to_dynare_logpo2_max": abs(llike - dynare_chain_max),
                        "components_all_finite": bool(np.isfinite([lprior, llike, lprob, get_ll_value]).all()),
                    })
                    filter_row = {
                        "candidate": candidate,
                        "window_id": window_id,
                        "start": start_value,
                        "end": end_value,
                        "pydsge_loaded_rows": int(loaded.shape[0]),
                        "pydsge_first_index": str(loaded.index[0]) if len(loaded.index) else "NA",
                        "pydsge_last_index": str(loaded.index[-1]) if len(loaded.index) else "NA",
                        "dynare_data_rows": dynare_data_rows,
                        "dynare_estimation_nobs": dynare_options.get("nobs", "NA"),
                        "dynare_lik_init": dynare_options.get("lik_init", "NA"),
                        "dynare_prefilter": dynare_options.get("prefilter", "NA"),
                    }
                    filter_row.update(inspect_filter_attrs(mod))
                    filter_rows.append(filter_row)
                    candidate_results[candidate]["component_windows"][window_id] = row
                except Exception as exc:  # noqa: BLE001
                    row.update({
                        "status": f"ERROR:{type(exc).__name__}",
                        "error": str(exc),
                        "traceback_tail": " | ".join(traceback.format_exc().splitlines()[-12:]),
                    })
                    candidate_results[candidate]["component_windows"][window_id] = row
                component_rows.append(row)

    except Exception as exc:  # noqa: BLE001
        fail_result(result, "diagnostics", exc)

    write_tsv(
        WINDOW_SWEEP_PATH,
        window_rows,
        [
            "candidate",
            "window_id",
            "start",
            "end",
            "rationale",
            "status",
            "manual_pandas_rows",
            "pydsge_loaded_rows",
            "manual_first_index",
            "manual_last_index",
            "pydsge_first_index",
            "pydsge_last_index",
            "pydsge_last_quarter",
            "excluded_count_from_full_corrected",
            "excludes_2019Q4",
            "ffr_raw_below_elb_count",
            "ffr_min_after_elb",
        ],
    )
    write_tsv(EXCLUDED_ROWS_PATH, excluded_rows, ["candidate", "window_id", "excluded_index", "excluded_quarter"])
    write_tsv(
        FILTER_CONTRACT_PATH,
        filter_rows,
        [
            "candidate",
            "window_id",
            "start",
            "end",
            "pydsge_loaded_rows",
            "pydsge_first_index",
            "pydsge_last_index",
            "dynare_data_rows",
            "dynare_estimation_nobs",
            "dynare_lik_init",
            "dynare_prefilter",
            "mod_data_shape",
            "mod_Z_shape",
            "filter_name",
            "filter_N",
            "filter_reduced_form",
            "filter_R_shape",
            "filter_Q_shape",
            "filter_P_shape",
            "filter_init_cov_is_none",
            "fdict_seed",
            "fdict_filter_n",
            "fdict_linear",
        ],
    )
    write_tsv(
        COMPONENT_TABLE_PATH,
        component_rows,
        [
            "candidate",
            "window_id",
            "start",
            "end",
            "status",
            "pydsge_loaded_rows",
            "pydsge_first_index",
            "pydsge_last_index",
            "pydsge_last_quarter",
            "dynare_data_rows",
            "dynare_estimation_nobs",
            "dynare_estimation_lik_init",
            "dynare_estimation_prefilter",
            "projection_complete",
            "projection_missing",
            "pydsge_lprior",
            "pydsge_llike",
            "pydsge_lprob",
            "pydsge_get_ll_after_obs_cov",
            "components_all_finite",
            "dynare_chain_logpo2_max",
            "dynare_mode_fval",
            "dynare_mh_mode_fval",
            "pydsge_lprob_minus_dynare_logpo2_max",
            "pydsge_llike_minus_dynare_logpo2_max",
            "abs_lprob_gap_to_dynare_logpo2_max",
            "abs_llike_gap_to_dynare_logpo2_max",
            "error",
            "traceback_tail",
        ],
    )
    write_tsv(DYNA_OPTIONS_PATH, dynare_rows, ["candidate", "dynare_data_rows", "first_obs", "nobs", "lik_init", "prefilter", "presample", "datafile", "mode_file"])

    result["candidate_results"] = candidate_results
    result["source_audit_path"] = str(SOURCE_AUDIT_PATH)
    result["window_sweep_path"] = str(WINDOW_SWEEP_PATH)
    result["excluded_rows_path"] = str(EXCLUDED_ROWS_PATH)
    result["filter_contract_path"] = str(FILTER_CONTRACT_PATH)
    result["component_table_path"] = str(COMPONENT_TABLE_PATH)
    result["dynare_options_path"] = str(DYNA_OPTIONS_PATH)
    result["local_data_hash"] = sha256(LOCAL_DATA_PATH)
    result["source_data_hash_final"] = sha256(SRC_DATA_PATH)
    result["source_data_unchanged"] = result["source_data_hash_final"] == sha256(SRC_DATA_PATH)

    repaired_rows = [
        row for row in component_rows
        if row.get("window_id") == "repaired_187_explicit"
        and row.get("status") == "OK"
        and row.get("pydsge_loaded_rows") == 187
        and row.get("components_all_finite") is True
    ]
    author_rows = [
        row for row in component_rows
        if row.get("window_id") == "author_186"
        and row.get("status") == "OK"
        and row.get("pydsge_loaded_rows") == 186
    ]
    result["author_186_window_reproduced_for_all_candidates"] = len(author_rows) == len(CANDIDATES)
    result["repaired_187_window_finite_for_all_candidates"] = len(repaired_rows) == len(CANDIDATES)

    if result["repaired_187_window_finite_for_all_candidates"]:
        result["verdict"] = "D70_SAMPLE_WINDOW_REPAIR_PASS_REMAINING_KERNEL_GAP_NEEDS_D71"
    elif result["author_186_window_reproduced_for_all_candidates"]:
        result["verdict"] = "D70_AUTHOR_WINDOW_186_REPRODUCED_REPAIR_BLOCKED"
    else:
        result["verdict"] = "D70_DATA_WINDOW_FILTER_ALIGNMENT_BLOCKED"

    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
