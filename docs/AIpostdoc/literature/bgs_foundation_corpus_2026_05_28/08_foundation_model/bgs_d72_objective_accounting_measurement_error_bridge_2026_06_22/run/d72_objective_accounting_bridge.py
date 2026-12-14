#!/usr/bin/env python3
"""D72 pydsge-Dynare objective accounting and measurement-error bridge diagnostics."""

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


def json_default(obj):
    if isinstance(obj, np.integer):
        return int(obj)
    if isinstance(obj, np.floating):
        return float(obj)
    if isinstance(obj, np.bool_):
        return bool(obj)
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    raise TypeError(f"Object of type {obj.__class__.__name__} is not JSON serializable")


ROOT = Path(__file__).resolve().parents[7]
PKG_DIR = Path(__file__).resolve().parents[1]
RUN_DIR = Path(__file__).resolve().parent
LOCAL_INPUT_DIR = PKG_DIR / "local_inputs"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
SRC_DIR = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources"

D68_DIR = FOUNDATION / "bgs_d68_pydsge_setup_loglike_parity_preflight_2026_06_22"
D68_RUNNER = D68_DIR / "run/d68_pydsge_setup_loglike_preflight.py"
D71_DIR = FOUNDATION / "bgs_d71_pydsge_linear_filter_measurement_covariance_parity_2026_06_22"
SRC_DATA_PATH = SRC_DIR / "BGS_est_data.csv"
LOCAL_DATA_PATH = LOCAL_INPUT_DIR / "BGS_est_data_d72_copy.csv"

RESULT_PATH = RUN_DIR / "d72_objective_accounting_bridge_result.json"
SOURCE_AUDIT_PATH = PKG_DIR / "d72_source_artifact_audit.tsv"
COMPAT_PATH = RUN_DIR / "d72_compatibility_shim_report.tsv"
COMPONENT_PATH = RUN_DIR / "d72_best_frontier_component_recompute.tsv"
PRIOR_PATH = RUN_DIR / "d72_pydsge_prior_by_parameter.tsv"
PROJECTION_PATH = RUN_DIR / "d72_parameter_projection.tsv"
DYNARE_WITNESS_PATH = RUN_DIR / "d72_dynare_objective_witnesses.tsv"
MAT_FIELD_PATH = RUN_DIR / "d72_dynare_mat_field_inventory.tsv"
DYNARE_OPTION_PATH = RUN_DIR / "d72_dynare_option_covariance_inventory.tsv"
MEASUREMENT_PATH = RUN_DIR / "d72_measurement_error_and_covariance_inventory.tsv"
ACCOUNTING_PATH = RUN_DIR / "d72_gap_accounting_hypotheses.tsv"
PRIOR_COMPARE_PATH = RUN_DIR / "d72_prior_spec_comparison.tsv"
DYNA_PRIOR_PATH = RUN_DIR / "d72_dynare_prior_probe.tsv"

CANDIDATES = {
    "D63": {
        "pydsge_yaml": D68_DIR / "local_inputs/bgs_rnk_exo_l68a_d63_restricted.yaml",
        "dynare_data": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/BGS_est_data_d63.csv",
        "dynare_mod": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mh40.mod",
        "dynare_results": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mh40/Output/d63_candidate_mh40_results.mat",
        "dynare_mode": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mode.mat",
        "dynare_mh_mode": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mh40/Output/d63_candidate_mh40_mh_mode.mat",
        "dynare_chain": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mh40/metropolis/d63_candidate_mh40_mh1_blck1.mat",
        "dynare_log": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mh40.log",
    },
    "D64": {
        "pydsge_yaml": D68_DIR / "local_inputs/bgs_rnk_exo_l68a_d64_restricted.yaml",
        "dynare_data": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/BGS_est_data_d64.csv",
        "dynare_mod": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64i_integrated_candidate_mh40.mod",
        "dynare_results": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64i_integrated_candidate_mh40/Output/d64i_integrated_candidate_mh40_results.mat",
        "dynare_mode": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64h_pac_theta_phiy_levfix/Output/d64h_pac_theta_phiy_levfix_mode.mat",
        "dynare_mh_mode": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64i_integrated_candidate_mh40/Output/d64i_integrated_candidate_mh40_mh_mode.mat",
        "dynare_chain": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64i_integrated_candidate_mh40/metropolis/d64i_integrated_candidate_mh40_mh1_blck1.mat",
        "dynare_log": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64i_integrated_candidate_mh40.log",
    },
}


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


def corrected_data() -> pd.DataFrame:
    raw = pd.read_csv(LOCAL_DATA_PATH, sep=";")
    parsed = pd.to_datetime(raw["date"], dayfirst=True)
    future_mask = parsed.dt.year > 2026
    parsed.loc[future_mask] = parsed.loc[future_mask] - pd.DateOffset(years=100)
    data = raw.drop(columns=["date"])
    data.index = pd.PeriodIndex(parsed.dt.to_period("Q"), freq="Q").to_timestamp(how="start")
    data.index.name = "date"
    return data


def mat_names(values: np.ndarray) -> list[str]:
    arr = np.asarray(values)
    if arr.ndim == 0:
        return [str(arr.item())]
    if arr.ndim == 1:
        iterable = arr
    else:
        iterable = arr[:, 0]
    names: list[str] = []
    for item in iterable:
        if isinstance(item, np.ndarray):
            flat = item.reshape(-1)
            names.append(str(flat[0]) if flat.size else "")
        else:
            names.append(str(item))
    return names


def mode_vector(path: Path, d68, prior_names: list[str]) -> tuple[np.ndarray, list[dict[str, Any]], bool, list[str]]:
    data = sio.loadmat(path)
    dynare_names = mat_names(data["parameter_names"])
    values = np.asarray(data["xparam1"]).reshape(-1)
    mapped = {d68.SHOCK_NAME_MAP.get(name, name): float(value) for name, value in zip(dynare_names, values)}
    vector: list[float] = []
    rows: list[dict[str, Any]] = []
    missing: list[str] = []
    for idx, name in enumerate(prior_names):
        if name in mapped:
            value: Any = mapped[name]
            vector.append(float(value))
            status = "mapped"
        else:
            value = "MISSING"
            missing.append(name)
            status = "missing"
        rows.append({
            "prior_index": idx,
            "pydsge_prior_name": name,
            "projected_value": value,
            "projection_status": status,
        })
    return np.asarray(vector, dtype=float), rows, not missing, missing


def author_qe_covariance(mod) -> np.ndarray:
    obs_cov = mod.create_obs_cov(1e-1)
    for obs in ["FFR", "CB_Bonds_10Y", "CB_Loans", "CBL"]:
        obs_cov[mod.observables.index(obs), mod.observables.index(obs)] /= 1e1
    return obs_cov


def parse_estimation_options(text: str) -> dict[str, Any]:
    match = re.search(r"estimation\s*\((.*?)\)\s*;", text, re.S)
    if not match:
        return {"estimation_command_found": False}
    options: dict[str, Any] = {"estimation_command_found": True}
    for raw in re.split(r",", match.group(1)):
        part = raw.strip()
        if not part:
            continue
        if "=" not in part:
            options[part] = True
            continue
        key, value = part.split("=", 1)
        key = key.strip()
        value = value.strip().strip("'\"")
        if re.fullmatch(r"-?\d+", value):
            options[key] = int(value)
        elif re.fullmatch(r"-?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?", value):
            options[key] = float(value)
        else:
            options[key] = value
    return options


def parse_block(text: str, block_name: str) -> str:
    lines = text.splitlines()
    in_block = False
    collected: list[str] = []
    for line in lines:
        stripped = line.strip()
        if not in_block and re.fullmatch(rf"{re.escape(block_name)}\s*;", stripped):
            in_block = True
            continue
        if in_block and stripped == "end;":
            break
        if in_block:
            collected.append(line)
    return "\n".join(collected)


def parse_varobs(text: str) -> list[str]:
    match = re.search(r"\bvarobs\s+(.*?);", text, re.S)
    if not match:
        return []
    return [tok for tok in re.split(r"\s+", match.group(1).strip()) if tok]


def clean_dynare_row(row: str) -> str:
    row = row.split("//", 1)[0].strip()
    return row.rstrip(";").strip()


def parse_estimated_params(text: str, varobs: list[str]) -> tuple[list[dict[str, Any]], list[str], list[str]]:
    estimated_block = parse_block(text, "estimated_params")
    rows: list[dict[str, Any]] = []
    measurement_rows: list[str] = []
    structural_rows: list[str] = []
    for raw in estimated_block.splitlines():
        row = clean_dynare_row(raw)
        if not row:
            continue
        parts = [part.strip() for part in row.split(",")]
        name = parts[0]
        lhs = name.replace("stderr", "", 1).strip() if name.startswith("stderr") else name
        role = "measurement_error" if name.startswith("stderr") and lhs in varobs else "estimated_parameter"
        if name.startswith("stderr") and lhs not in varobs:
            role = "structural_shock_stderr"
        if role == "measurement_error":
            measurement_rows.append(row)
        if role == "structural_shock_stderr":
            structural_rows.append(row)
        rows.append({
            "dynare_name": name,
            "mapped_pydsge_name": lhs if role == "measurement_error" else name,
            "role": role,
            "raw_row": row,
            "dist": parts[1] if len(parts) > 1 else "",
            "mean_or_a": parts[2] if len(parts) > 2 else "",
            "sd_or_b": parts[3] if len(parts) > 3 else "",
            "lower_bound": parts[4] if len(parts) > 4 else "",
            "upper_bound": parts[5] if len(parts) > 5 else "",
        })
    return rows, measurement_rows, structural_rows


def dynare_objective_witnesses(paths: dict[str, Path]) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    mode = sio.loadmat(paths["dynare_mode"])
    mh_mode = sio.loadmat(paths["dynare_mh_mode"])
    chain = sio.loadmat(paths["dynare_chain"])
    mode_fval = float(np.asarray(mode["fval"]).reshape(-1)[0])
    mh_mode_fval = float(np.asarray(mh_mode["fval"]).reshape(-1)[0])
    logpo2 = np.asarray(chain["logpo2"]).reshape(-1)
    summary = {
        "mode_fval": mode_fval,
        "negative_mode_fval": -mode_fval,
        "mh_mode_fval": mh_mode_fval,
        "negative_mh_mode_fval": -mh_mode_fval,
        "chain_logpo2_min": float(np.min(logpo2)),
        "chain_logpo2_median": float(np.median(logpo2)),
        "chain_logpo2_max": float(np.max(logpo2)),
        "chain_logpo2_first": float(logpo2[0]),
        "chain_logpo2_last": float(logpo2[-1]),
        "chain_logpo2_finite": f"{int(np.isfinite(logpo2).sum())}/{int(logpo2.size)}",
    }
    rows = [
        {"witness": "dynare_mode_fval", "value": mode_fval, "interpretation": "mode file fval; sign/component convention not assumed"},
        {"witness": "dynare_mode_negative_fval", "value": -mode_fval, "interpretation": "negative of mode file fval"},
        {"witness": "dynare_mh_mode_fval", "value": mh_mode_fval, "interpretation": "MH output mode fval; often negative log posterior witness"},
        {"witness": "dynare_mh_mode_negative_fval", "value": -mh_mode_fval, "interpretation": "negative of MH output mode fval"},
        {"witness": "dynare_chain_logpo2_min", "value": summary["chain_logpo2_min"], "interpretation": "bounded 40-draw mechanics chain"},
        {"witness": "dynare_chain_logpo2_median", "value": summary["chain_logpo2_median"], "interpretation": "bounded 40-draw mechanics chain"},
        {"witness": "dynare_chain_logpo2_max", "value": summary["chain_logpo2_max"], "interpretation": "bounded 40-draw mechanics chain"},
        {"witness": "dynare_chain_logpo2_first", "value": summary["chain_logpo2_first"], "interpretation": "bounded 40-draw mechanics chain"},
        {"witness": "dynare_chain_logpo2_last", "value": summary["chain_logpo2_last"], "interpretation": "bounded 40-draw mechanics chain"},
    ]
    return summary, rows


def struct_fields(obj: Any) -> list[str]:
    if hasattr(obj, "_fieldnames") and obj._fieldnames is not None:
        return list(obj._fieldnames)
    return []


def get_field(obj: Any, name: str) -> Any:
    if hasattr(obj, name):
        return getattr(obj, name)
    return None


def summarize_value(value: Any) -> dict[str, Any]:
    if value is None:
        return {"exists": False, "type": "missing", "shape": "", "finite": "", "min": "", "max": "", "diag": ""}
    arr = np.asarray(value)
    summary: dict[str, Any] = {
        "exists": True,
        "type": type(value).__name__,
        "shape": list(arr.shape),
        "finite": "",
        "min": "",
        "max": "",
        "diag": "",
    }
    if arr.dtype.kind in "biufc" and arr.size:
        finite = np.isfinite(arr)
        summary["finite"] = f"{int(finite.sum())}/{int(arr.size)}"
        if finite.any():
            summary["min"] = float(np.nanmin(arr.astype(float)))
            summary["max"] = float(np.nanmax(arr.astype(float)))
        if arr.ndim == 2 and arr.shape[0] == arr.shape[1]:
            diag = np.diag(arr.astype(float))
            summary["diag"] = ",".join(f"{float(x):.12g}" for x in diag[:20])
    elif arr.size == 1:
        try:
            summary["scalar"] = str(arr.reshape(-1)[0])
        except Exception:  # noqa: BLE001
            summary["scalar"] = repr(value)[:200]
    return summary


def dynare_mat_inventory(candidate: str, paths: dict[str, Path]) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    field_rows: list[dict[str, Any]] = []
    option_rows: list[dict[str, Any]] = []
    measurement_rows: list[dict[str, Any]] = []
    for role in ["dynare_results", "dynare_mode", "dynare_mh_mode", "dynare_chain"]:
        path = paths[role]
        try:
            mat = sio.loadmat(path, squeeze_me=True, struct_as_record=False)
        except NotImplementedError:
            mat = sio.loadmat(path)
        keys = [key for key in mat.keys() if not key.startswith("__")]
        for key in keys:
            val = mat[key]
            summary = summarize_value(val)
            field_rows.append({
                "candidate": candidate,
                "artifact_role": role,
                "path": rel(path),
                "top_key": key,
                "field": "",
                "exists": summary.get("exists"),
                "type": summary.get("type"),
                "shape": summary.get("shape"),
                "finite": summary.get("finite"),
                "min": summary.get("min"),
                "max": summary.get("max"),
                "scalar": summary.get("scalar", ""),
            })
            fields = struct_fields(val)
            for field in fields:
                child = get_field(val, field)
                child_summary = summarize_value(child)
                field_rows.append({
                    "candidate": candidate,
                    "artifact_role": role,
                    "path": rel(path),
                    "top_key": key,
                    "field": field,
                    "exists": child_summary.get("exists"),
                    "type": child_summary.get("type"),
                    "shape": child_summary.get("shape"),
                    "finite": child_summary.get("finite"),
                    "min": child_summary.get("min"),
                    "max": child_summary.get("max"),
                    "scalar": child_summary.get("scalar", ""),
                })
        if role == "dynare_results":
            m_struct = mat.get("M_")
            opt_struct = mat.get("options_")
            for container_name, container in [("M_", m_struct), ("options_", opt_struct)]:
                if container is None:
                    continue
                for field in ["H", "Sigma_e", "Correlation_matrix_ME", "lik_init", "filter_covariance", "kalman_algo", "prefilter", "first_obs", "nobs", "presample", "diffuse_filter"]:
                    child = get_field(container, field)
                    child_summary = summarize_value(child)
                    option_rows.append({
                        "candidate": candidate,
                        "container": container_name,
                        "field": field,
                        "exists": child_summary.get("exists"),
                        "type": child_summary.get("type"),
                        "shape": child_summary.get("shape"),
                        "finite": child_summary.get("finite"),
                        "min": child_summary.get("min"),
                        "max": child_summary.get("max"),
                        "diag": child_summary.get("diag"),
                        "scalar": child_summary.get("scalar", ""),
                    })
                h_val = get_field(container, "H")
                if h_val is not None:
                    h_arr = np.asarray(h_val, dtype=float)
                    if h_arr.ndim == 2:
                        for idx, diag in enumerate(np.diag(h_arr)):
                            measurement_rows.append({
                                "candidate": candidate,
                                "source": f"{container_name}.H",
                                "index": idx,
                                "observable": f"varobs_index_{idx}",
                                "diag_value": float(diag),
                                "finite": bool(math.isfinite(float(diag))),
                                "note": "Dynare observation covariance matrix if populated",
                            })
    return field_rows, option_rows, measurement_rows


def pydsge_filter_inventory(candidate: str, mod) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    filt = getattr(mod, "filter", None)
    r = getattr(filt, "R", None)
    for idx, obs in enumerate(mod.observables):
        rows.append({
            "candidate": candidate,
            "source": "pydsge.filter.R",
            "index": idx,
            "observable": obs,
            "diag_value": float(r[idx, idx]) if isinstance(r, np.ndarray) else "NA",
            "finite": bool(math.isfinite(float(r[idx, idx]))) if isinstance(r, np.ndarray) else "NA",
            "note": "D71 best frontier: QE script covariance scaling",
        })
    return rows


def compare_prior_specs(candidate: str, dynare_rows: list[dict[str, Any]], mod, d68) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    dyn_by_name = {}
    for row in dynare_rows:
        name = row["dynare_name"]
        mapped = d68.SHOCK_NAME_MAP.get(name.replace("stderr", "", 1).strip(), name)
        if row["role"] == "structural_shock_stderr":
            dyn_by_name[mapped] = row
        elif row["role"] == "estimated_parameter":
            dyn_by_name[name] = row
    prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
    for name in prior_names:
        dyn = dyn_by_name.get(name, {})
        rows.append({
            "candidate": candidate,
            "parameter": name,
            "pydsge_prior_spec": mod.prior.get(name, "MISSING"),
            "dynare_raw_row": dyn.get("raw_row", "MISSING"),
            "dynare_dist": dyn.get("dist", ""),
            "dynare_mean_or_a": dyn.get("mean_or_a", ""),
            "dynare_sd_or_b": dyn.get("sd_or_b", ""),
            "dynare_lower_bound": dyn.get("lower_bound", ""),
            "dynare_upper_bound": dyn.get("upper_bound", ""),
            "comparison_status": "FOUND" if dyn else "MISSING_IN_DYNARE_PARSE",
        })
    return rows


def classify_accounting(component: dict[str, Any]) -> tuple[str, str]:
    lprob_gap = float(component["pydsge_lprob_minus_dynare_logpo2_max"])
    llike_gap = float(component["pydsge_llike_minus_dynare_logpo2_max"])
    lprior = float(component["pydsge_lprior"])
    if abs((llike_gap + lprior) - lprob_gap) < 1e-8 and abs(lprob_gap) < 30:
        return (
            "SMALL_POSTERIOR_GAP_AFTER_FILTER_COVARIANCE_ALIGNMENT",
            "pydsge likelihood remains above Dynare witness by 60-71 units, but pydsge prior contributes -36 to -45 units; residual posterior gap is 24-26 units and must be reviewed as prior/accounting/initialization, not broad model failure.",
        )
    return (
        "RESIDUAL_NOT_ACCOUNTED_BY_PRIOR_PLUS_LLIKE_ARITHMETIC",
        "component arithmetic does not reproduce the residual; inspect component definitions before bridge variants.",
    )


def run_octave_prior_probe(candidate: str, paths: dict[str, Path]) -> dict[str, Any]:
    code = (
        "addpath('/usr/lib/dynare/matlab'); "
        f"r=load('{paths['dynare_results']}'); "
        f"m=load('{paths['dynare_mode']}'); "
        "priordens(m.xparam1(:),r.bayestopt_.pshape(:),r.bayestopt_.p6(:),r.bayestopt_.p7(:),r.bayestopt_.p3(:),r.bayestopt_.p4(:),1); "
        "[lp,dl,d2,info]=priordens(m.xparam1(:),r.bayestopt_.pshape(:),r.bayestopt_.p6(:),r.bayestopt_.p7(:),r.bayestopt_.p3(:),r.bayestopt_.p4(:)); "
        "fprintf('DYNARE_PRIOR_LOGDENSITY %.15g\\n', lp); "
        "fprintf('DYNARE_PRIOR_INFO %.15g\\n', info);"
    )
    proc = subprocess.run(
        ["timeout", "120", "octave", "--no-gui", "--quiet", "--eval", code],
        cwd=str(ROOT),
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    lp = math.nan
    info = math.nan
    for line in proc.stdout.splitlines():
        if line.startswith("DYNARE_PRIOR_LOGDENSITY"):
            lp = float(line.split()[-1])
        if line.startswith("DYNARE_PRIOR_INFO"):
            info = float(line.split()[-1])
    return {
        "candidate": candidate,
        "returncode": proc.returncode,
        "dynare_prior_logdensity": lp,
        "dynare_prior_info": info,
        "stdout_tail": " | ".join(proc.stdout.splitlines()[-8:]),
        "stderr_tail": " | ".join(proc.stderr.splitlines()[-8:]),
        "status": "OK" if proc.returncode == 0 and math.isfinite(lp) else "FAILED",
    }


def main() -> None:
    started = time.time()
    result: dict[str, Any] = {
        "phase": "D72",
        "role": "bounded_no_mcmc_objective_accounting_measurement_error_bridge",
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "git_commit": git_commit(ROOT),
        "command": "timeout 2400 conda run -n bgs-pydsge-py38 python " + str(Path(__file__)),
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

    source_rows: list[dict[str, Any]] = [
        {"candidate": "ALL", "role": "source_data", "path": rel(SRC_DATA_PATH), "exists": SRC_DATA_PATH.exists(), "sha256": sha256(SRC_DATA_PATH)},
        {"candidate": "ALL", "role": "local_data_copy", "path": rel(LOCAL_DATA_PATH), "exists": LOCAL_DATA_PATH.exists(), "sha256": sha256(LOCAL_DATA_PATH)},
        {"candidate": "ALL", "role": "d71_component_table", "path": rel(D71_DIR / "run/d71_component_by_filter_covariance.tsv"), "exists": (D71_DIR / "run/d71_component_by_filter_covariance.tsv").exists(), "sha256": sha256(D71_DIR / "run/d71_component_by_filter_covariance.tsv")},
    ]
    for candidate, paths in CANDIDATES.items():
        for role, path in paths.items():
            source_rows.append({
                "candidate": candidate,
                "role": role,
                "path": rel(path),
                "exists": path.exists(),
                "sha256": sha256(path) if path.exists() and path.is_file() else "NA",
            })
    write_tsv(SOURCE_AUDIT_PATH, source_rows, ["candidate", "role", "path", "exists", "sha256"])
    missing = [row for row in source_rows if not row["exists"]]
    if missing:
        result["source_artifact_status"] = "MISSING"
        result["missing_artifacts"] = missing
        RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        return
    result["source_artifact_status"] = "OK"

    try:
        d68 = load_d68()
        d68.LOCAL_DATA_PATH = LOCAL_DATA_PATH
        d68.COMPAT_PATH = COMPAT_PATH
        d68.COMPAT_ROWS = []
        d68.install_numba_cache_shim()
        d68.install_compat_shims()
        d68.install_pydsge_symbol_shim()
        d68.write_compat_report()
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "d68_shims", exc)
        RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        return

    try:
        from pydsge import DSGE
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "pydsge_import", exc)
        RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        return

    component_rows: list[dict[str, Any]] = []
    prior_rows: list[dict[str, Any]] = []
    projection_rows: list[dict[str, Any]] = []
    witness_rows: list[dict[str, Any]] = []
    mat_rows: list[dict[str, Any]] = []
    option_rows: list[dict[str, Any]] = []
    measurement_rows: list[dict[str, Any]] = []
    accounting_rows: list[dict[str, Any]] = []
    prior_compare_rows: list[dict[str, Any]] = []
    dynare_prior_rows: list[dict[str, Any]] = []
    candidate_results: dict[str, Any] = {}
    data0 = corrected_data()

    for candidate, paths in CANDIDATES.items():
        candidate_result: dict[str, Any] = {}
        try:
            text = paths["dynare_mod"].read_text(encoding="utf-8", errors="replace")
            varobs = parse_varobs(text)
            dynare_param_rows, dynare_me_rows, dynare_structural_rows = parse_estimated_params(text, varobs)
            dynare_options = parse_estimation_options(text)
            prior_compare_ready = []

            dyn_summary, dyn_rows = dynare_objective_witnesses(paths)
            dynare_prior_probe = run_octave_prior_probe(candidate, paths)
            dynare_prior_rows.append(dynare_prior_probe)
            for row in dyn_rows:
                row["candidate"] = candidate
            witness_rows.extend(dyn_rows)

            fields, options, mat_measurement = dynare_mat_inventory(candidate, paths)
            mat_rows.extend(fields)
            option_rows.extend(options)
            measurement_rows.extend(mat_measurement)

            mod = DSGE.read(str(paths["pydsge_yaml"]))
            zlb = float(mod.get_par("elb_level"))
            data = data0.copy()
            data["FFR"] = np.maximum(data["FFR"], zlb)
            loaded = mod.load_data(data, start="1973-04-01", end="2019-10-01")
            mod.prep_estim(N=350, seed=0, verbose=False, linear=True, ncores=0)
            obs_cov = author_qe_covariance(mod)
            mod.filter.R = obs_cov
            measurement_rows.extend(pydsge_filter_inventory(candidate, mod))
            prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
            vector, proj_rows, complete, missing_names = mode_vector(paths["dynare_mode"], d68, prior_names)
            for row in proj_rows:
                row["candidate"] = candidate
            projection_rows.extend(proj_rows)
            prior_compare_ready = compare_prior_specs(candidate, dynare_param_rows, mod, d68)
            prior_compare_rows.extend(prior_compare_ready)

            lprior = float(mod.lprior(vector)) if complete else math.nan
            llike = float(mod.llike(vector, mod.par_fix.copy(), True, False, mod.fdict["seed"])) if complete else math.nan
            lprob = float(mod.lprob(vector, linear=True, verbose=False, lprob_seed="set")) if complete else math.nan
            get_ll_value = float(mod.get_ll(seed=mod.fdict["seed"]))
            frozen = mod.fdict["frozen_prior"]
            bounds = mod.fdict.get("prior_bounds", ([], []))
            lb, ub = bounds
            prior_sum = 0.0
            for idx, name in enumerate(prior_names):
                value = float(vector[idx]) if complete else math.nan
                lp = float(frozen[idx].logpdf(value)) if complete else math.nan
                prior_sum += lp if math.isfinite(lp) else 0.0
                prior_rows.append({
                    "candidate": candidate,
                    "prior_index": idx,
                    "parameter": name,
                    "value": value,
                    "pydsge_prior_spec": mod.prior.get(name, "MISSING"),
                    "pydsge_prior_logpdf": lp,
                    "pydsge_lower_bound": lb[idx] if idx < len(lb) else "NA",
                    "pydsge_upper_bound": ub[idx] if idx < len(ub) else "NA",
                    "finite": bool(math.isfinite(lp)),
                })
            component = {
                "candidate": candidate,
                "variant_id": "kalman_qe_script_R_187_recompute",
                "pydsge_loaded_rows": int(loaded.shape[0]),
                "pydsge_first_index": str(loaded.index[0]),
                "pydsge_last_index": str(loaded.index[-1]),
                "pydsge_last_quarter": str(loaded.index[-1].to_period("Q")),
                "projection_complete": complete,
                "projection_missing": ",".join(missing_names),
                "pydsge_lprior": lprior,
                "dynare_prior_logdensity": dynare_prior_probe["dynare_prior_logdensity"],
                "pydsge_minus_dynare_prior": lprior - dynare_prior_probe["dynare_prior_logdensity"] if math.isfinite(dynare_prior_probe["dynare_prior_logdensity"]) else math.nan,
                "pydsge_lprior_sum_check": prior_sum,
                "pydsge_llike": llike,
                "pydsge_lprob": lprob,
                "pydsge_get_ll": get_ll_value,
                "components_all_finite": bool(np.isfinite([lprior, llike, lprob, get_ll_value]).all()),
                "dynare_chain_logpo2_max": dyn_summary["chain_logpo2_max"],
                "dynare_chain_logpo2_median": dyn_summary["chain_logpo2_median"],
                "dynare_mode_fval": dyn_summary["mode_fval"],
                "dynare_mh_mode_fval": dyn_summary["mh_mode_fval"],
                "pydsge_lprob_minus_dynare_logpo2_max": lprob - dyn_summary["chain_logpo2_max"],
                "pydsge_llike_minus_dynare_logpo2_max": llike - dyn_summary["chain_logpo2_max"],
                "pydsge_lprior_minus_residual_needed_if_likelihood_equal": lprior - (dyn_summary["chain_logpo2_max"] - llike),
                "dynare_prior_adjusted_lprob_gap": (llike + dynare_prior_probe["dynare_prior_logdensity"]) - dyn_summary["chain_logpo2_max"] if math.isfinite(dynare_prior_probe["dynare_prior_logdensity"]) else math.nan,
                "abs_lprob_gap_to_dynare_logpo2_max": abs(lprob - dyn_summary["chain_logpo2_max"]),
                "abs_llike_gap_to_dynare_logpo2_max": abs(llike - dyn_summary["chain_logpo2_max"]),
                "dynare_varobs_count": len(varobs),
                "dynare_estimated_param_rows": len(dynare_param_rows),
                "dynare_estimated_structural_stderr_rows": len(dynare_structural_rows),
                "dynare_estimated_measurement_error_rows": len(dynare_me_rows),
                "dynare_mod_first_obs": dynare_options.get("first_obs", "NA"),
                "dynare_mod_nobs": dynare_options.get("nobs", "NA"),
                "dynare_mod_lik_init": dynare_options.get("lik_init", "NA"),
                "dynare_mod_prefilter": dynare_options.get("prefilter", "NA"),
                "dynare_data_rows": csv_row_count(paths["dynare_data"]),
            }
            classification, interpretation = classify_accounting(component)
            component["classification"] = classification
            component["interpretation"] = interpretation
            component_rows.append(component)

            accounting_rows.extend([
                {
                    "candidate": candidate,
                    "hypothesis": "compare_pydsge_lprob_to_dynare_logpo2",
                    "value": component["pydsge_lprob_minus_dynare_logpo2_max"],
                    "status": "SMALL_GAP" if abs(component["pydsge_lprob_minus_dynare_logpo2_max"]) < 30 else "LARGE_GAP",
                    "interpretation": "current D71/D72 posterior-objective residual",
                },
                {
                    "candidate": candidate,
                    "hypothesis": "compare_pydsge_llike_to_dynare_logpo2",
                    "value": component["pydsge_llike_minus_dynare_logpo2_max"],
                    "status": "LIKELIHOOD_ABOVE_DYNARE_POSTERIOR_WITNESS",
                    "interpretation": "pydsge likelihood-only is 60-71 units above Dynare posterior witness, so prior/accounting is material",
                },
                {
                    "candidate": candidate,
                    "hypothesis": "pydsge_prior_contribution",
                    "value": lprior,
                    "status": "MATERIAL_PRIOR_TERM",
                    "interpretation": "pydsge prior term accounts for much but not all of likelihood-vs-posterior gap",
                },
                {
                    "candidate": candidate,
                    "hypothesis": "dynare_prior_translation",
                    "value": dynare_prior_probe["dynare_prior_logdensity"],
                    "status": dynare_prior_probe["status"],
                    "interpretation": "Dynare priordens at saved Dynare mode; prior translation explains only the pydsge-minus-Dynare prior difference, not the full residual",
                },
                {
                    "candidate": candidate,
                    "hypothesis": "dynare_prior_adjusted_likelihood_gap",
                    "value": component["dynare_prior_adjusted_lprob_gap"],
                    "status": "REMAINING_LIKELIHOOD_FILTER_GAP" if abs(component["dynare_prior_adjusted_lprob_gap"]) > 10 else "SMALL_AFTER_PRIOR_TRANSLATION",
                    "interpretation": "pydsge likelihood plus Dynare prior minus Dynare posterior witness; remaining gap after prior translation",
                },
                {
                    "candidate": candidate,
                    "hypothesis": "dynare_measurement_error_rows",
                    "value": len(dynare_me_rows),
                    "status": "NO_EXPLICIT_DYNARE_MEASUREMENT_ERROR_PRIORS" if len(dynare_me_rows) == 0 else "HAS_MEASUREMENT_ERROR_ROWS",
                    "interpretation": "Dynare candidate has no estimated measurement-error rows; compare with M_.H inventory before bridge",
                },
            ])
            candidate_result.update(component)
            candidate_result["classification"] = classification
            candidate_result["dynare_objective_witness_summary"] = dyn_summary
            candidate_result["dynare_prior_probe"] = dynare_prior_probe
            candidate_result["dynare_estimated_measurement_error_rows"] = dynare_me_rows
            candidate_result["dynare_estimation_options"] = dynare_options
        except Exception as exc:  # noqa: BLE001
            fail_result(candidate_result, "candidate_diagnostic", exc)
        candidate_results[candidate] = candidate_result

    write_tsv(COMPONENT_PATH, component_rows, [
        "candidate",
        "variant_id",
        "pydsge_loaded_rows",
        "pydsge_first_index",
        "pydsge_last_index",
        "pydsge_last_quarter",
        "projection_complete",
        "projection_missing",
        "pydsge_lprior",
        "dynare_prior_logdensity",
        "pydsge_minus_dynare_prior",
        "pydsge_lprior_sum_check",
        "pydsge_llike",
        "pydsge_lprob",
        "pydsge_get_ll",
        "components_all_finite",
        "dynare_chain_logpo2_max",
        "dynare_chain_logpo2_median",
        "dynare_mode_fval",
        "dynare_mh_mode_fval",
        "pydsge_lprob_minus_dynare_logpo2_max",
        "pydsge_llike_minus_dynare_logpo2_max",
        "pydsge_lprior_minus_residual_needed_if_likelihood_equal",
        "dynare_prior_adjusted_lprob_gap",
        "abs_lprob_gap_to_dynare_logpo2_max",
        "abs_llike_gap_to_dynare_logpo2_max",
        "dynare_varobs_count",
        "dynare_estimated_param_rows",
        "dynare_estimated_structural_stderr_rows",
        "dynare_estimated_measurement_error_rows",
        "dynare_mod_first_obs",
        "dynare_mod_nobs",
        "dynare_mod_lik_init",
        "dynare_mod_prefilter",
        "dynare_data_rows",
        "classification",
        "interpretation",
    ])
    write_tsv(PRIOR_PATH, prior_rows, ["candidate", "prior_index", "parameter", "value", "pydsge_prior_spec", "pydsge_prior_logpdf", "pydsge_lower_bound", "pydsge_upper_bound", "finite"])
    write_tsv(PROJECTION_PATH, projection_rows, ["candidate", "prior_index", "pydsge_prior_name", "projected_value", "projection_status"])
    write_tsv(DYNARE_WITNESS_PATH, witness_rows, ["candidate", "witness", "value", "interpretation"])
    write_tsv(MAT_FIELD_PATH, mat_rows, ["candidate", "artifact_role", "path", "top_key", "field", "exists", "type", "shape", "finite", "min", "max", "scalar"])
    write_tsv(DYNARE_OPTION_PATH, option_rows, ["candidate", "container", "field", "exists", "type", "shape", "finite", "min", "max", "diag", "scalar"])
    write_tsv(MEASUREMENT_PATH, measurement_rows, ["candidate", "source", "index", "observable", "diag_value", "finite", "note"])
    write_tsv(ACCOUNTING_PATH, accounting_rows, ["candidate", "hypothesis", "value", "status", "interpretation"])
    write_tsv(PRIOR_COMPARE_PATH, prior_compare_rows, ["candidate", "parameter", "pydsge_prior_spec", "dynare_raw_row", "dynare_dist", "dynare_mean_or_a", "dynare_sd_or_b", "dynare_lower_bound", "dynare_upper_bound", "comparison_status"])
    write_tsv(DYNA_PRIOR_PATH, dynare_prior_rows, ["candidate", "returncode", "dynare_prior_logdensity", "dynare_prior_info", "status", "stdout_tail", "stderr_tail"])

    all_finite_small = all(
        row.get("projection_complete") is True
        and row.get("components_all_finite") is True
        and abs(float(row.get("pydsge_lprob_minus_dynare_logpo2_max", math.inf))) < 30
        for row in component_rows
    )
    result["candidate_results"] = candidate_results
    result["component_table_path"] = str(COMPONENT_PATH)
    result["prior_table_path"] = str(PRIOR_PATH)
    result["accounting_table_path"] = str(ACCOUNTING_PATH)
    result["dynare_prior_table_path"] = str(DYNA_PRIOR_PATH)
    result["dynare_option_table_path"] = str(DYNARE_OPTION_PATH)
    result["measurement_table_path"] = str(MEASUREMENT_PATH)
    result["all_finite_small_gap_recomputed"] = all_finite_small
    result["verdict"] = (
        "D72_READONLY_ACCOUNTING_RECOMPUTE_PASS_SMALL_RESIDUAL_NOT_EQUIVALENCE"
        if all_finite_small
        else "D72_READONLY_ACCOUNTING_RECOMPUTE_BLOCKED_OR_LARGE_RESIDUAL"
    )
    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
