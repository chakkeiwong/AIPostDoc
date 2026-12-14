#!/usr/bin/env python3
"""D73 D64-specific state-space and measurement-accounting diagnostics."""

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
D72_DIR = FOUNDATION / "bgs_d72_objective_accounting_measurement_error_bridge_2026_06_22"
SRC_DATA_PATH = SRC_DIR / "BGS_est_data.csv"
LOCAL_DATA_PATH = LOCAL_INPUT_DIR / "BGS_est_data_d73_copy.csv"

RESULT_PATH = RUN_DIR / "d73_state_space_accounting_result.json"
SOURCE_AUDIT_PATH = PKG_DIR / "d73_source_artifact_audit.tsv"
SURFACE_DELTA_PATH = RUN_DIR / "d73_candidate_surface_delta.tsv"
KEY_PARAMETER_DELTA_PATH = RUN_DIR / "d73_key_parameter_delta.tsv"
PYDSGE_STATE_PATH = RUN_DIR / "d73_pydsge_state_space_signature.tsv"
DYNARE_STRUCTURE_PATH = RUN_DIR / "d73_dynare_structure_signature.tsv"
LIKINIT_PATH = RUN_DIR / "d73_likinit_accounting.tsv"
CLASSIFICATION_PATH = RUN_DIR / "d73_mismatch_classification.tsv"
MEASUREMENT_EQUATION_PATH = RUN_DIR / "d73_measurement_equation_delta.tsv"

CANDIDATES = {
    "D63": {
        "pydsge_yaml": D68_DIR / "local_inputs/bgs_rnk_exo_l68a_d63_restricted.yaml",
        "dynare_data": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/BGS_est_data_d63.csv",
        "dynare_mod": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mh40.mod",
        "dynare_results": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mh40/Output/d63_candidate_mh40_results.mat",
        "dynare_mode": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mode.mat",
        "dynare_mh_mode": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mh40/Output/d63_candidate_mh40_mh_mode.mat",
        "dynare_chain": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mh40/metropolis/d63_candidate_mh40_mh1_blck1.mat",
    },
    "D64": {
        "pydsge_yaml": D68_DIR / "local_inputs/bgs_rnk_exo_l68a_d64_restricted.yaml",
        "dynare_data": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/BGS_est_data_d64.csv",
        "dynare_mod": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64i_integrated_candidate_mh40.mod",
        "dynare_results": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64i_integrated_candidate_mh40/Output/d64i_integrated_candidate_mh40_results.mat",
        "dynare_mode": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64h_pac_theta_phiy_levfix/Output/d64h_pac_theta_phiy_levfix_mode.mat",
        "dynare_mh_mode": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64i_integrated_candidate_mh40/Output/d64i_integrated_candidate_mh40_mh_mode.mat",
        "dynare_chain": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64i_integrated_candidate_mh40/metropolis/d64i_integrated_candidate_mh40_mh1_blck1.mat",
    },
}

D72_TABLES = {
    "component": D72_DIR / "run/d72_best_frontier_component_recompute.tsv",
    "likinit": D72_DIR / "run/d72_likinit_variant_summary.tsv",
    "prior": D72_DIR / "run/d72_dynare_prior_probe.tsv",
}

KEY_PARAMETERS = [
    "pac",
    "theta",
    "phi_y",
    "LEV",
    "lamb_cbl",
    "rho_g",
    "rho_i",
    "rho_w",
    "rho_z",
    "sig_u",
    "sig_lk",
    "sig_cbl",
    "sig_qe_b",
    "sig_qe_k",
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
    iterable = arr if arr.ndim == 1 else arr[:, 0]
    names: list[str] = []
    for item in iterable:
        if isinstance(item, np.ndarray):
            flat = item.reshape(-1)
            names.append(str(flat[0]) if flat.size else "")
        else:
            names.append(str(item))
    return names


def load_mode_map(path: Path, d68) -> dict[str, float]:
    data = sio.loadmat(path)
    dynare_names = mat_names(data["parameter_names"])
    values = np.asarray(data["xparam1"]).reshape(-1)
    mapped: dict[str, float] = {}
    for name, value in zip(dynare_names, values):
        mapped[d68.SHOCK_NAME_MAP.get(name, name)] = float(value)
    return mapped


def parse_varobs(text: str) -> list[str]:
    match = re.search(r"\bvarobs\s+(.*?);", text, re.S)
    if not match:
        return []
    return [tok for tok in re.split(r"\s+", match.group(1).strip()) if tok]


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


def clean_row(row: str) -> str:
    return row.split("//", 1)[0].strip().rstrip(";").strip()


def parse_estimated_params(text: str, varobs: list[str], d68) -> dict[str, dict[str, Any]]:
    rows: dict[str, dict[str, Any]] = {}
    for raw in parse_block(text, "estimated_params").splitlines():
        row = clean_row(raw)
        if not row:
            continue
        parts = [part.strip() for part in row.split(",")]
        raw_name = parts[0]
        if raw_name.startswith("stderr"):
            lhs = raw_name.replace("stderr", "", 1).strip()
            mapped = d68.SHOCK_NAME_MAP.get(lhs, lhs)
            role = "measurement_error" if lhs in varobs else "structural_shock_stderr"
        else:
            mapped = raw_name
            role = "estimated_parameter"
        rows[mapped] = {
            "raw_name": raw_name,
            "mapped_name": mapped,
            "role": role,
            "raw_row": row,
            "dist": parts[4] if len(parts) > 4 else "",
            "start_or_mean": parts[1] if len(parts) > 1 else "",
            "lower": parts[2] if len(parts) > 2 else "",
            "upper": parts[3] if len(parts) > 3 else "",
            "prior_mean": parts[5] if len(parts) > 5 else "",
            "prior_sd": parts[6] if len(parts) > 6 else "",
        }
    return rows


def fixed_parameter_comments(text: str) -> dict[str, str]:
    fixed: dict[str, str] = {}
    for line in text.splitlines():
        if "removed from estimated_params" not in line and "fixed row" not in line:
            continue
        clean = line.split(":", 1)[-1].strip()
        name = clean.split(",", 1)[0].strip()
        if name.startswith("stderr"):
            name = name.replace("stderr", "", 1).strip()
        if name:
            fixed[name] = line.strip()
    return fixed


def measurement_equations(text: str) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    in_model = False
    for line_no, line in enumerate(text.splitlines(), 1):
        stripped = line.strip()
        if stripped.startswith("model(") or stripped == "model;":
            in_model = True
            continue
        if in_model and stripped == "end;":
            in_model = False
        if not in_model:
            continue
        if any(lhs in stripped for lhs in ["GDP_obs", "Cons_obs", "Inv_obs", "Lab_obs", "Infl_obs", "Wage_obs", "FFR_obs", "CB_Bonds_10Y_obs", "CBL_obs", "CB_Loans_obs", "GZSpread_obs"]):
            rows.append({"line_no": str(line_no), "equation": stripped})
    return rows


def author_qe_covariance(mod) -> np.ndarray:
    obs_cov = mod.create_obs_cov(1e-1)
    for obs in ["FFR", "CB_Bonds_10Y", "CB_Loans", "CBL"]:
        obs_cov[mod.observables.index(obs), mod.observables.index(obs)] /= 1e1
    return obs_cov


def matrix_stats(value: Any) -> dict[str, Any]:
    if value is None:
        return {"exists": False, "shape": "", "finite": "", "norm_fro": "", "diag_head": "", "rank": ""}
    try:
        arr = np.asarray(value, dtype=float)
    except Exception:  # noqa: BLE001
        return {"exists": True, "shape": str(np.asarray(value).shape), "finite": "non_numeric", "norm_fro": "", "diag_head": "", "rank": ""}
    finite = np.isfinite(arr)
    out: dict[str, Any] = {
        "exists": True,
        "shape": list(arr.shape),
        "finite": f"{int(finite.sum())}/{int(arr.size)}",
        "norm_fro": float(np.linalg.norm(np.nan_to_num(arr))) if arr.size else 0.0,
        "rank": int(np.linalg.matrix_rank(np.nan_to_num(arr))) if arr.ndim == 2 and arr.size else "",
        "diag_head": "",
        "min": float(np.nanmin(arr)) if finite.any() else "",
        "max": float(np.nanmax(arr)) if finite.any() else "",
    }
    if arr.ndim == 2 and arr.shape[0] == arr.shape[1]:
        out["diag_head"] = ",".join(f"{float(x):.12g}" for x in np.diag(arr)[:20])
    return out


def struct_fields(obj: Any) -> list[str]:
    if hasattr(obj, "_fieldnames") and obj._fieldnames is not None:
        return list(obj._fieldnames)
    return []


def get_field(obj: Any, name: str) -> Any:
    return getattr(obj, name) if hasattr(obj, name) else None


def pydsge_signature(candidate: str, mod, vector: np.ndarray, lprob: float, llike: float, lprior: float) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    filt = getattr(mod, "filter", None)
    items = {
        "mod_Z": getattr(mod, "Z", None),
        "filter_R": getattr(filt, "R", None),
        "filter_Q": getattr(filt, "Q", None),
        "filter_P": getattr(filt, "P", None),
        "filter_init_cov": getattr(filt, "init_cov", None),
    }
    for name, value in items.items():
        stats = matrix_stats(value)
        rows.append({
            "candidate": candidate,
            "object": name,
            "exists": stats.get("exists"),
            "shape": stats.get("shape"),
            "finite": stats.get("finite"),
            "norm_fro": stats.get("norm_fro"),
            "rank": stats.get("rank"),
            "diag_head": stats.get("diag_head"),
            "min": stats.get("min", ""),
            "max": stats.get("max", ""),
            "notes": "",
        })
    rows.append({
        "candidate": candidate,
        "object": "pydsge_components",
        "exists": True,
        "shape": "",
        "finite": bool(np.isfinite([lprior, llike, lprob]).all()),
        "norm_fro": "",
        "rank": "",
        "diag_head": "",
        "min": "",
        "max": "",
        "notes": f"lprior={lprior}; llike={llike}; lprob={lprob}; vector_norm={float(np.linalg.norm(vector))}",
    })
    return rows


def dynare_structure_rows(candidate: str, paths: dict[str, Path]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for role in ["dynare_results", "dynare_mode", "dynare_mh_mode"]:
        mat = sio.loadmat(paths[role], squeeze_me=True, struct_as_record=False)
        for top_name in ["M_", "oo_", "options_", "bayestopt_", "xparam1", "hh", "fval"]:
            obj = mat.get(top_name)
            if obj is None:
                rows.append({"candidate": candidate, "artifact_role": role, "object": top_name, "field": "", "exists": False})
                continue
            stats = matrix_stats(obj)
            rows.append({
                "candidate": candidate,
                "artifact_role": role,
                "object": top_name,
                "field": "",
                "exists": stats.get("exists"),
                "shape": stats.get("shape"),
                "finite": stats.get("finite"),
                "norm_fro": stats.get("norm_fro"),
                "rank": stats.get("rank"),
                "diag_head": stats.get("diag_head"),
                "min": stats.get("min", ""),
                "max": stats.get("max", ""),
            })
            for field in struct_fields(obj):
                if field not in ["Sigma_e", "H", "endo_names", "exo_names", "params", "dr", "ghx", "ghu", "state_var", "ys", "order_var", "inv_order_var", "lik_init", "nobs", "first_obs", "prefilter", "kalman_algo", "filter_covariance"]:
                    continue
                child = get_field(obj, field)
                if field == "dr":
                    for dr_field in ["ghx", "ghu", "state_var", "ys", "order_var", "inv_order_var"]:
                        dr_child = get_field(child, dr_field) if child is not None else None
                        dr_stats = matrix_stats(dr_child)
                        rows.append({
                            "candidate": candidate,
                            "artifact_role": role,
                            "object": top_name,
                            "field": f"dr.{dr_field}",
                            "exists": dr_stats.get("exists"),
                            "shape": dr_stats.get("shape"),
                            "finite": dr_stats.get("finite"),
                            "norm_fro": dr_stats.get("norm_fro"),
                            "rank": dr_stats.get("rank"),
                            "diag_head": dr_stats.get("diag_head"),
                            "min": dr_stats.get("min", ""),
                            "max": dr_stats.get("max", ""),
                        })
                    continue
                child_stats = matrix_stats(child)
                rows.append({
                    "candidate": candidate,
                    "artifact_role": role,
                    "object": top_name,
                    "field": field,
                    "exists": child_stats.get("exists"),
                    "shape": child_stats.get("shape"),
                    "finite": child_stats.get("finite"),
                    "norm_fro": child_stats.get("norm_fro"),
                    "rank": child_stats.get("rank"),
                    "diag_head": child_stats.get("diag_head"),
                    "min": child_stats.get("min", ""),
                    "max": child_stats.get("max", ""),
                })
    return rows


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def main() -> None:
    started = time.time()
    result: dict[str, Any] = {
        "phase": "D73",
        "role": "bounded_no_mcmc_d64_state_space_measurement_accounting_diagnostic",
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
    ]
    for role, path in D72_TABLES.items():
        source_rows.append({"candidate": "ALL", "role": f"d72_{role}", "path": rel(path), "exists": path.exists(), "sha256": sha256(path)})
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
        d68.COMPAT_PATH = RUN_DIR / "d73_compatibility_shim_report.tsv"
        d68.COMPAT_ROWS = []
        d68.install_numba_cache_shim()
        d68.install_compat_shims()
        d68.install_pydsge_symbol_shim()
        d68.write_compat_report()
        from pydsge import DSGE
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "setup_import", exc)
        RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        return

    data0 = corrected_data()
    mode_maps: dict[str, dict[str, float]] = {}
    estimated_rows: dict[str, dict[str, dict[str, Any]]] = {}
    fixed_rows: dict[str, dict[str, str]] = {}
    pydsge_components: dict[str, dict[str, float]] = {}

    surface_rows: list[dict[str, Any]] = []
    key_rows: list[dict[str, Any]] = []
    measurement_rows: list[dict[str, Any]] = []
    pydsge_rows: list[dict[str, Any]] = []
    dynare_rows: list[dict[str, Any]] = []

    for candidate, paths in CANDIDATES.items():
        try:
            text = paths["dynare_mod"].read_text(encoding="utf-8", errors="replace")
            varobs = parse_varobs(text)
            estimated_rows[candidate] = parse_estimated_params(text, varobs, d68)
            fixed_rows[candidate] = fixed_parameter_comments(text)
            mode_maps[candidate] = load_mode_map(paths["dynare_mode"], d68)
            for item in measurement_equations(text):
                measurement_rows.append({"candidate": candidate, **item})

            mod = DSGE.read(str(paths["pydsge_yaml"]))
            zlb = float(mod.get_par("elb_level"))
            data = data0.copy()
            data["FFR"] = np.maximum(data["FFR"], zlb)
            loaded = mod.load_data(data, start="1973-04-01", end="2019-10-01")
            mod.prep_estim(N=350, seed=0, verbose=False, linear=True, ncores=0)
            mod.filter.R = author_qe_covariance(mod)
            prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
            vector = np.asarray([mode_maps[candidate][name] for name in prior_names], dtype=float)
            lprior = float(mod.lprior(vector))
            llike = float(mod.llike(vector, mod.par_fix.copy(), True, False, mod.fdict["seed"]))
            lprob = float(mod.lprob(vector, linear=True, verbose=False, lprob_seed="set"))
            pydsge_components[candidate] = {"lprior": lprior, "llike": llike, "lprob": lprob, "rows": float(loaded.shape[0])}
            pydsge_rows.extend(pydsge_signature(candidate, mod, vector, lprob, llike, lprior))
            dynare_rows.extend(dynare_structure_rows(candidate, paths))
        except Exception as exc:  # noqa: BLE001
            fail_result(result, f"{candidate}_diagnostic", exc)

    all_names = sorted(set().union(*(set(rows.keys()) for rows in estimated_rows.values()), *(set(rows.keys()) for rows in fixed_rows.values()), *(set(rows.keys()) for rows in mode_maps.values())))
    for name in all_names:
        d63_est = estimated_rows.get("D63", {}).get(name)
        d64_est = estimated_rows.get("D64", {}).get(name)
        d63_value = mode_maps.get("D63", {}).get(name, "")
        d64_value = mode_maps.get("D64", {}).get(name, "")
        if d63_est and d64_est:
            status = "estimated_both"
        elif d63_est and not d64_est:
            status = "estimated_D63_only"
        elif d64_est and not d63_est:
            status = "estimated_D64_only"
        else:
            status = "fixed_or_calibrated_both"
        surface_rows.append({
            "parameter": name,
            "D63_status": "estimated" if d63_est else ("fixed_comment" if name in fixed_rows.get("D63", {}) else "mode_or_calibration"),
            "D64_status": "estimated" if d64_est else ("fixed_comment" if name in fixed_rows.get("D64", {}) else "mode_or_calibration"),
            "delta_status": status,
            "D63_mode_value": d63_value,
            "D64_mode_value": d64_value,
            "D64_minus_D63": (float(d64_value) - float(d63_value)) if isinstance(d63_value, float) and isinstance(d64_value, float) else "",
            "D63_raw_row": d63_est.get("raw_row", fixed_rows.get("D63", {}).get(name, "")) if d63_est else fixed_rows.get("D63", {}).get(name, ""),
            "D64_raw_row": d64_est.get("raw_row", fixed_rows.get("D64", {}).get(name, "")) if d64_est else fixed_rows.get("D64", {}).get(name, ""),
        })

    for name in KEY_PARAMETERS:
        surface = next((row for row in surface_rows if row["parameter"] == name), {})
        key_rows.append({
            "parameter": name,
            "D63_status": surface.get("D63_status", "missing"),
            "D64_status": surface.get("D64_status", "missing"),
            "delta_status": surface.get("delta_status", "missing"),
            "D63_mode_value": surface.get("D63_mode_value", ""),
            "D64_mode_value": surface.get("D64_mode_value", ""),
            "D64_minus_D63": surface.get("D64_minus_D63", ""),
            "interpretation": "",
        })

    d72_lik_rows = read_tsv(D72_TABLES["likinit"])
    d72_comp_rows = {row["candidate"]: row for row in read_tsv(D72_TABLES["component"])}
    likinit_rows: list[dict[str, Any]] = []
    lik_by_candidate: dict[str, dict[str, float]] = {}
    for row in d72_lik_rows:
        cand = row["candidate"]
        lik_by_candidate.setdefault(cand, {})[str(row["lik_init"])] = float(row["initial_log_posterior_or_likelihood"])
    for cand in ["D63", "D64"]:
        pyd_lprob = float(d72_comp_rows[cand]["pydsge_lprob"])
        init1 = lik_by_candidate[cand]["1"]
        init2 = lik_by_candidate[cand]["2"]
        init3 = lik_by_candidate[cand]["3"]
        likinit_rows.append({
            "candidate": cand,
            "pydsge_lprob": pyd_lprob,
            "dynare_lik_init_1": init1,
            "dynare_lik_init_2": init2,
            "dynare_lik_init_3": init3,
            "spread_likinit1_minus_2": init1 - init2,
            "pydsge_minus_likinit1": pyd_lprob - init1,
            "pydsge_minus_likinit2": pyd_lprob - init2,
            "bridge_status": "near_match" if abs(pyd_lprob - init1) < 1.0 else "unresolved",
        })

    classification_rows: list[dict[str, Any]] = []
    d63_spread = lik_by_candidate["D63"]["1"] - lik_by_candidate["D63"]["2"]
    d64_spread = lik_by_candidate["D64"]["1"] - lik_by_candidate["D64"]["2"]
    d63_resid = float(d72_comp_rows["D63"]["pydsge_lprob"]) - lik_by_candidate["D63"]["1"]
    d64_resid = float(d72_comp_rows["D64"]["pydsge_lprob"]) - lik_by_candidate["D64"]["1"]
    classification_rows.append({
        "node": "D73-NODE-001",
        "hypothesis": "D64 failure is tied to candidate-specific Kalman initialization/state covariance geometry",
        "evidence": f"D63 lik_init spread={d63_spread:.6f}, D64 spread={d64_spread:.6f}; D63 pydsge-minus-likinit1={d63_resid:.6f}, D64 pydsge-minus-likinit1={d64_resid:.6f}",
        "status": "SUPPORTED_AS_NEXT_NODE" if d64_spread > 2 * d63_spread and abs(d64_resid) > 10 else "WEAK",
        "next_action": "inspect process/state covariance and active pac/theta surface before any runtime variant",
    })
    classification_rows.append({
        "node": "D73-NODE-002",
        "hypothesis": "D64 failure is likely driven by prior-density translation",
        "evidence": "D72 Dynare-pydsge prior differences are about two log units for both candidates",
        "status": "RULED_OUT_AS_PRIMARY",
        "next_action": "no prior-only repair",
    })
    classification_rows.append({
        "node": "D73-NODE-003",
        "hypothesis": "D64 failure is associated with active pac/theta and fixed phi_y/LEV candidate-surface switch",
        "evidence": "D63 estimates phi_y and LEV while fixing pac/theta; D64 estimates pac/theta while fixing phi_y/LEV, and D64's lik_init bridge fails",
        "status": "PLAUSIBLE_SOURCE_BACKED_NODE",
        "next_action": "compare state/process covariance signatures and consider a bounded cross-surface no-MCMC bridge only after matrix evidence",
    })

    write_tsv(SURFACE_DELTA_PATH, surface_rows, ["parameter", "D63_status", "D64_status", "delta_status", "D63_mode_value", "D64_mode_value", "D64_minus_D63", "D63_raw_row", "D64_raw_row"])
    write_tsv(KEY_PARAMETER_DELTA_PATH, key_rows, ["parameter", "D63_status", "D64_status", "delta_status", "D63_mode_value", "D64_mode_value", "D64_minus_D63", "interpretation"])
    write_tsv(MEASUREMENT_EQUATION_PATH, measurement_rows, ["candidate", "line_no", "equation"])
    write_tsv(PYDSGE_STATE_PATH, pydsge_rows, ["candidate", "object", "exists", "shape", "finite", "norm_fro", "rank", "diag_head", "min", "max", "notes"])
    write_tsv(DYNARE_STRUCTURE_PATH, dynare_rows, ["candidate", "artifact_role", "object", "field", "exists", "shape", "finite", "norm_fro", "rank", "diag_head", "min", "max"])
    write_tsv(LIKINIT_PATH, likinit_rows, ["candidate", "pydsge_lprob", "dynare_lik_init_1", "dynare_lik_init_2", "dynare_lik_init_3", "spread_likinit1_minus_2", "pydsge_minus_likinit1", "pydsge_minus_likinit2", "bridge_status"])
    write_tsv(CLASSIFICATION_PATH, classification_rows, ["node", "hypothesis", "evidence", "status", "next_action"])

    result.update({
        "verdict": "D73_DIAGNOSTIC_COMPLETE_CLASSIFICATION_PENDING_REVIEW",
        "surface_delta_path": str(SURFACE_DELTA_PATH),
        "key_parameter_delta_path": str(KEY_PARAMETER_DELTA_PATH),
        "pydsge_state_path": str(PYDSGE_STATE_PATH),
        "dynare_structure_path": str(DYNARE_STRUCTURE_PATH),
        "likinit_path": str(LIKINIT_PATH),
        "classification_path": str(CLASSIFICATION_PATH),
        "pydsge_components": pydsge_components,
        "likinit_spreads": {
            "D63": d63_spread,
            "D64": d64_spread,
            "D64_minus_D63": d64_spread - d63_spread,
        },
        "wall_seconds": round(time.time() - started, 6),
    })
    RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
