#!/usr/bin/env python3
"""D71 pydsge filter and measurement-covariance parity diagnostics."""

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
D70_DIR = FOUNDATION / "bgs_d70_data_window_filter_alignment_repair_2026_06_22"
SRC_DATA_PATH = SRC_DIR / "BGS_est_data.csv"
LOCAL_DATA_PATH = LOCAL_INPUT_DIR / "BGS_est_data_d71_copy.csv"
AUTHOR_SCRIPT_PATH = SRC_DIR / "projectlib_bgs_estimation_script_raw.py"
AUTHOR_QE_SCRIPT_PATH = FOUNDATION / "bgs_historical_predecessor_baseline_2026_06_07/bgs_line64_external_source_erratum_retrieval_2026_06_10/downloads/projectlib_qe_bgs_estimation.py"

RESULT_PATH = RUN_DIR / "d71_filter_covariance_parity_result.json"
SOURCE_AUDIT_PATH = PKG_DIR / "d71_source_artifact_audit.tsv"
DYNA_MEASUREMENT_AUDIT_PATH = RUN_DIR / "d71_dynare_measurement_audit.tsv"
COMPONENT_TABLE_PATH = RUN_DIR / "d71_component_by_filter_covariance.tsv"
R_DIAG_TABLE_PATH = RUN_DIR / "d71_measurement_covariance_diag.tsv"
FILTER_ATTR_TABLE_PATH = RUN_DIR / "d71_filter_attributes.tsv"
SOURCE_COVARIANCE_EVIDENCE_PATH = RUN_DIR / "d71_source_covariance_evidence.tsv"

CANDIDATES = {
    "D63": {
        "pydsge_yaml": D68_DIR / "local_inputs/bgs_rnk_exo_l68a_d63_restricted.yaml",
        "dynare_data": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/BGS_est_data_d63.csv",
        "dynare_mod": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mh40.mod",
        "dynare_mode": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mode.mat",
        "dynare_mh_mode": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mh40/Output/d63_candidate_mh40_mh_mode.mat",
        "dynare_chain": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mh40/metropolis/d63_candidate_mh40_mh1_blck1.mat",
    },
    "D64": {
        "pydsge_yaml": D68_DIR / "local_inputs/bgs_rnk_exo_l68a_d64_restricted.yaml",
        "dynare_data": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/BGS_est_data_d64.csv",
        "dynare_mod": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64i_integrated_candidate_mh40.mod",
        "dynare_mode": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64h_pac_theta_phiy_levfix/Output/d64h_pac_theta_phiy_levfix_mode.mat",
        "dynare_mh_mode": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64i_integrated_candidate_mh40/Output/d64i_integrated_candidate_mh40_mh_mode.mat",
        "dynare_chain": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64i_integrated_candidate_mh40/metropolis/d64i_integrated_candidate_mh40_mh1_blck1.mat",
    },
}

VARIANTS = [
    {
        "variant_id": "tenkf_author_ffr_R_187",
        "linear": False,
        "r_variant": "author_ffr",
        "start": "1973-04-01",
        "end": "2019-10-01",
        "rationale": "D68/D70 route: TEnKF reduced-form with full-sample author covariance and FFR variance divided by ten",
    },
    {
        "variant_id": "tenkf_qe_script_R_187",
        "linear": False,
        "r_variant": "qe_script",
        "start": "1973-04-01",
        "end": "2019-10-01",
        "rationale": "downloaded QE script covariance: divide FFR, CB_Bonds_10Y, CB_Loans, and CBL variances by ten",
    },
    {
        "variant_id": "kalman_author_ffr_R_187",
        "linear": True,
        "r_variant": "author_ffr",
        "start": "1973-04-01",
        "end": "2019-10-01",
        "rationale": "closest pydsge Kalman analogue to Dynare, retaining D68/D70 author FFR covariance",
    },
    {
        "variant_id": "kalman_qe_script_R_187",
        "linear": True,
        "r_variant": "qe_script",
        "start": "1973-04-01",
        "end": "2019-10-01",
        "rationale": "closest pydsge Kalman analogue using downloaded QE script covariance scaling",
    },
    {
        "variant_id": "kalman_default_R_187",
        "linear": True,
        "r_variant": "default",
        "start": "1973-04-01",
        "end": "2019-10-01",
        "rationale": "pydsge KalmanFilter default R; diagnostic only",
    },
    {
        "variant_id": "kalman_zero_R_187",
        "linear": True,
        "r_variant": "zero",
        "start": "1973-04-01",
        "end": "2019-10-01",
        "rationale": "Dynare no-explicit-measurement-error proxy; may fail if singular",
    },
    {
        "variant_id": "tenkf_zero_R_187",
        "linear": False,
        "r_variant": "zero",
        "start": "1973-04-01",
        "end": "2019-10-01",
        "rationale": "TEnKF no-explicit-measurement-error proxy; diagnostic only",
    },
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


def dynare_measurement_audit(candidate: str, mod_path: Path, data_path: Path) -> dict[str, Any]:
    text = mod_path.read_text(encoding="utf-8", errors="replace")
    varobs = parse_varobs(text)
    shocks_block = parse_block(text, "shocks")
    estimated_block = parse_block(text, "estimated_params")
    shock_stderr_rows = [clean_dynare_row(row) for row in shocks_block.splitlines() if "stderr" in row and clean_dynare_row(row)]
    estimated_rows = [clean_dynare_row(row) for row in estimated_block.splitlines() if clean_dynare_row(row)]
    estimated_stderr_rows = [row for row in estimated_rows if row.startswith("stderr ")]
    measurement_error_rows = []
    structural_stderr_rows = []
    for row in estimated_stderr_rows:
        lhs = row.split(",", 1)[0].replace("stderr", "", 1).strip()
        if lhs in varobs:
            measurement_error_rows.append(row)
        else:
            structural_stderr_rows.append(row)
    options = parse_estimation_options(text)
    return {
        "candidate": candidate,
        "varobs_count": len(varobs),
        "varobs": ",".join(varobs),
        "dynare_data_rows": csv_row_count(data_path),
        "shocks_block_stderr_count": len(shock_stderr_rows),
        "estimated_stderr_count": len(estimated_stderr_rows),
        "estimated_structural_stderr_count": len(structural_stderr_rows),
        "estimated_measurement_error_count": len(measurement_error_rows),
        "estimated_measurement_error_rows": " | ".join(measurement_error_rows) if measurement_error_rows else "NONE",
        "estimated_structural_stderr_rows_head": " | ".join(structural_stderr_rows[:12]),
        "first_obs": options.get("first_obs", "NA"),
        "nobs": options.get("nobs", "NA"),
        "lik_init": options.get("lik_init", "NA"),
        "prefilter": options.get("prefilter", "NA"),
        "presample": options.get("presample", "NA"),
    }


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
    names: list[str] = []
    for item in values[:, 0]:
        if isinstance(item, np.ndarray):
            names.append(str(item[0]))
        else:
            names.append(str(item))
    return names


def mode_vector(path: Path, d68, prior_names: list[str]) -> tuple[np.ndarray, bool, list[str]]:
    data = sio.loadmat(path)
    dynare_names = mat_names(data["parameter_names"])
    values = data["xparam1"].reshape(-1)
    mapped = {d68.SHOCK_NAME_MAP.get(name, name): float(value) for name, value in zip(dynare_names, values)}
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


def load_window(mod, data: pd.DataFrame, start: str, end: str) -> pd.DataFrame:
    return mod.load_data(data.copy(), start=start, end=end)


def author_covariance(mod, r_variant: str) -> np.ndarray | None:
    if r_variant == "default":
        return None
    if r_variant == "zero":
        return np.zeros((len(mod.observables), len(mod.observables)))
    obs_cov = mod.create_obs_cov(1e-1)
    if r_variant in ("author_ffr", "qe_script"):
        for obs in ["FFR"]:
            obs_cov[mod.observables.index(obs), mod.observables.index(obs)] /= 1e1
    if r_variant == "qe_script":
        for obs in ["CB_Bonds_10Y", "CB_Loans", "CBL"]:
            obs_cov[mod.observables.index(obs), mod.observables.index(obs)] /= 1e1
    if r_variant not in ("author_ffr", "qe_script"):
        raise ValueError(f"unknown r_variant {r_variant}")
    return obs_cov


def inspect_filter_attrs(mod) -> dict[str, Any]:
    filt = getattr(mod, "filter", None)
    return {
        "filter_name": getattr(filt, "name", "NA"),
        "filter_N": getattr(filt, "N", "NA"),
        "filter_reduced_form": getattr(filt, "reduced_form", "NA"),
        "mod_data_shape": list(mod.data.shape) if hasattr(mod, "data") else "NA",
        "mod_Z_shape": list(mod.Z.shape) if hasattr(mod, "Z") else "NA",
        "dimx": getattr(mod, "dimx", "NA"),
        "dimp": getattr(mod, "dimp", "NA"),
        "dimq": getattr(mod, "dimq", "NA"),
        "dimeps": getattr(mod, "dimeps", "NA"),
        "nobs": getattr(mod, "nobs", "NA"),
        "filter_R_shape": list(getattr(filt, "R").shape) if hasattr(filt, "R") else "NA",
        "filter_Q_shape": list(getattr(filt, "Q").shape) if hasattr(filt, "Q") else "NA",
        "filter_P_shape": list(getattr(filt, "P").shape) if hasattr(filt, "P") else "NA",
        "filter_init_cov_is_none": getattr(filt, "init_cov", "NA") is None if filt is not None else "NA",
        "fdict_seed": mod.fdict.get("seed", "NA") if hasattr(mod, "fdict") else "NA",
        "fdict_filter_n": mod.fdict.get("filter_n", "NA") if hasattr(mod, "fdict") else "NA",
        "fdict_linear": mod.fdict.get("linear", "NA") if hasattr(mod, "fdict") else "NA",
    }


def r_diag_rows(candidate: str, variant_id: str, r_variant: str, mod, r_matrix: np.ndarray | None) -> list[dict[str, Any]]:
    rows = []
    filt = getattr(mod, "filter", None)
    actual = getattr(filt, "R", None)
    matrix = actual if actual is not None else r_matrix
    for idx, obs in enumerate(mod.observables):
        rows.append({
            "candidate": candidate,
            "variant_id": variant_id,
            "r_variant": r_variant,
            "observable": obs,
            "diag_index": idx,
            "diag_value": float(matrix[idx, idx]) if isinstance(matrix, np.ndarray) else "NA",
            "diag_finite": bool(math.isfinite(float(matrix[idx, idx]))) if isinstance(matrix, np.ndarray) else "NA",
        })
    return rows


def source_covariance_rows() -> list[dict[str, Any]]:
    rows = []
    for source_id, path in [
        ("full_sample_author_script", AUTHOR_SCRIPT_PATH),
        ("downloaded_qe_author_script", AUTHOR_QE_SCRIPT_PATH),
    ]:
        if not path.exists():
            rows.append({"source_id": source_id, "path": str(path), "exists": False, "evidence_line": "MISSING"})
            continue
        for line_no, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            if "filter.R" in line or "create_obs_cov" in line or "observables.index" in line:
                rows.append({
                    "source_id": source_id,
                    "path": str(path),
                    "exists": True,
                    "line_no": line_no,
                    "evidence_line": line.strip(),
                })
    return rows


def classify_component(row: dict[str, Any]) -> str:
    if row.get("status") != "OK":
        return "VARIANT_RUNTIME_BLOCKED"
    if not row.get("projection_complete"):
        return "PARAMETER_PROJECTION_BLOCKED"
    if not row.get("components_all_finite"):
        return "NONFINITE_COMPONENT_BLOCKED"
    gap = float(row["abs_lprob_gap_to_dynare_logpo2_max"])
    if gap < 1e-6:
        return "APPARENT_LOGPROB_MATCH_REQUIRES_REVIEW"
    if gap < 25:
        return "SMALL_REMAINING_GAP_REQUIRES_OBJECTIVE_ACCOUNTING_REVIEW"
    return "LARGE_REMAINING_GAP"


def main() -> None:
    started = time.time()
    result: dict[str, Any] = {
        "phase": "D71",
        "role": "bounded_no_mcmc_filter_covariance_parity_diagnostic",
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
    source_data_hash_initial = sha256(SRC_DATA_PATH)
    shutil.copy2(SRC_DATA_PATH, LOCAL_DATA_PATH)

    try:
        d68 = load_d68()
        d68.LOCAL_DATA_PATH = LOCAL_DATA_PATH
        d68.COMPAT_PATH = RUN_DIR / "d71_compatibility_shim_report.tsv"
        d68.COMPAT_ROWS = []
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "load_d68_runner", exc)
        RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        return

    source_rows = [
        {"candidate": "ALL", "role": "source_data", "path": str(SRC_DATA_PATH), "exists": SRC_DATA_PATH.exists(), "sha256": sha256(SRC_DATA_PATH)},
        {"candidate": "ALL", "role": "local_data_copy", "path": str(LOCAL_DATA_PATH), "exists": LOCAL_DATA_PATH.exists(), "sha256": sha256(LOCAL_DATA_PATH)},
        {"candidate": "ALL", "role": "d70_result", "path": str(D70_DIR / "run/d70_data_window_filter_alignment_result.json"), "exists": (D70_DIR / "run/d70_data_window_filter_alignment_result.json").exists(), "sha256": sha256(D70_DIR / "run/d70_data_window_filter_alignment_result.json")},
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
        RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        return
    result["source_artifact_status"] = "OK"

    write_tsv(SOURCE_COVARIANCE_EVIDENCE_PATH, source_covariance_rows(), ["source_id", "path", "exists", "line_no", "evidence_line"])

    d68.install_numba_cache_shim()
    d68.install_compat_shims()
    d68.install_pydsge_symbol_shim()
    d68.write_compat_report()

    try:
        from pydsge import DSGE
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "pydsge_import", exc)
        RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        return
    result["pydsge_import_status"] = "OK"

    data0 = corrected_data()

    dynare_audit_rows: list[dict[str, Any]] = []
    component_rows: list[dict[str, Any]] = []
    r_rows: list[dict[str, Any]] = []
    filter_rows: list[dict[str, Any]] = []
    candidate_results: dict[str, Any] = {}

    for candidate, paths in CANDIDATES.items():
        try:
            dyn_audit = dynare_measurement_audit(candidate, paths["dynare_mod"], paths["dynare_data"])
            dynare_audit_rows.append(dyn_audit)
            dynare_chain_max = dynare_logpo2_max(paths["dynare_chain"])
            dynare_mode_value = dynare_mode_fval(paths["dynare_mode"])
            dynare_mh_mode_value = dynare_mode_fval(paths["dynare_mh_mode"])
            candidate_results[candidate] = {"dynare_measurement_audit": dyn_audit, "variants": {}}
        except Exception as exc:  # noqa: BLE001
            candidate_results[candidate] = {"status": "ERROR"}
            fail_result(candidate_results[candidate], "dynare_audit", exc)
            continue

        for variant in VARIANTS:
            row: dict[str, Any] = {
                "candidate": candidate,
                "variant_id": variant["variant_id"],
                "linear": variant["linear"],
                "r_variant": variant["r_variant"],
                "start": variant["start"],
                "end": variant["end"],
                "rationale": variant["rationale"],
                "dynare_chain_logpo2_max": dynare_chain_max,
                "dynare_mode_fval": dynare_mode_value,
                "dynare_mh_mode_fval": dynare_mh_mode_value,
                "dynare_estimated_measurement_error_count": candidate_results[candidate]["dynare_measurement_audit"].get("estimated_measurement_error_count", "NA"),
            }
            try:
                mod = DSGE.read(str(paths["pydsge_yaml"]))
                zlb = float(mod.get_par("elb_level"))
                data = data0.copy()
                data["FFR"] = np.maximum(data["FFR"], zlb)
                loaded = load_window(mod, data, variant["start"], variant["end"])
                mod.prep_estim(N=350, seed=0, verbose=False, linear=variant["linear"], ncores=0)
                r_matrix = author_covariance(mod, variant["r_variant"])
                if r_matrix is not None:
                    mod.filter.R = r_matrix
                prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
                vector, complete, missing_names = mode_vector(paths["dynare_mode"], d68, prior_names)
                lprior = float(mod.lprior(vector)) if complete else math.nan
                llike = float(mod.llike(vector, mod.par_fix.copy(), variant["linear"], False, mod.fdict["seed"])) if complete else math.nan
                lprob = float(mod.lprob(vector, linear=variant["linear"], verbose=False, lprob_seed="set")) if complete else math.nan
                get_ll_value = float(mod.get_ll(seed=mod.fdict["seed"]))
                row.update({
                    "status": "OK",
                    "pydsge_loaded_rows": int(loaded.shape[0]),
                    "pydsge_first_index": str(loaded.index[0]),
                    "pydsge_last_index": str(loaded.index[-1]),
                    "pydsge_last_quarter": str(loaded.index[-1].to_period("Q")),
                    "projection_complete": complete,
                    "projection_missing": ",".join(missing_names),
                    "pydsge_lprior": lprior,
                    "pydsge_llike": llike,
                    "pydsge_lprob": lprob,
                    "pydsge_get_ll": get_ll_value,
                    "components_all_finite": bool(np.isfinite([lprior, llike, lprob, get_ll_value]).all()),
                    "pydsge_lprob_minus_dynare_logpo2_max": lprob - dynare_chain_max,
                    "pydsge_llike_minus_dynare_logpo2_max": llike - dynare_chain_max,
                    "abs_lprob_gap_to_dynare_logpo2_max": abs(lprob - dynare_chain_max),
                    "abs_llike_gap_to_dynare_logpo2_max": abs(llike - dynare_chain_max),
                })
                row.update(inspect_filter_attrs(mod))
                row["classification"] = classify_component(row)
                filter_row = {
                    "candidate": candidate,
                    "variant_id": variant["variant_id"],
                    "linear": variant["linear"],
                    "r_variant": variant["r_variant"],
                    "status": "OK",
                }
                filter_row.update(inspect_filter_attrs(mod))
                filter_rows.append(filter_row)
                r_rows.extend(r_diag_rows(candidate, variant["variant_id"], variant["r_variant"], mod, r_matrix))
                candidate_results[candidate]["variants"][variant["variant_id"]] = row
            except Exception as exc:  # noqa: BLE001
                row.update({
                    "status": f"ERROR:{type(exc).__name__}",
                    "error": str(exc),
                    "traceback_tail": " | ".join(traceback.format_exc().splitlines()[-12:]),
                    "classification": "VARIANT_RUNTIME_BLOCKED",
                })
                candidate_results[candidate]["variants"][variant["variant_id"]] = row
            component_rows.append(row)

    write_tsv(
        DYNA_MEASUREMENT_AUDIT_PATH,
        dynare_audit_rows,
        [
            "candidate",
            "varobs_count",
            "varobs",
            "dynare_data_rows",
            "shocks_block_stderr_count",
            "estimated_stderr_count",
            "estimated_structural_stderr_count",
            "estimated_measurement_error_count",
            "estimated_measurement_error_rows",
            "estimated_structural_stderr_rows_head",
            "first_obs",
            "nobs",
            "lik_init",
            "prefilter",
            "presample",
        ],
    )
    write_tsv(
        COMPONENT_TABLE_PATH,
        component_rows,
        [
            "candidate",
            "variant_id",
            "linear",
            "r_variant",
            "start",
            "end",
            "status",
            "classification",
            "pydsge_loaded_rows",
            "pydsge_first_index",
            "pydsge_last_index",
            "pydsge_last_quarter",
            "projection_complete",
            "projection_missing",
            "pydsge_lprior",
            "pydsge_llike",
            "pydsge_lprob",
            "pydsge_get_ll",
            "components_all_finite",
            "dynare_chain_logpo2_max",
            "dynare_mode_fval",
            "dynare_mh_mode_fval",
            "pydsge_lprob_minus_dynare_logpo2_max",
            "pydsge_llike_minus_dynare_logpo2_max",
            "abs_lprob_gap_to_dynare_logpo2_max",
            "abs_llike_gap_to_dynare_logpo2_max",
            "filter_name",
            "filter_N",
            "filter_reduced_form",
            "filter_R_shape",
            "filter_Q_shape",
            "filter_P_shape",
            "filter_init_cov_is_none",
            "dynare_estimated_measurement_error_count",
            "rationale",
            "error",
            "traceback_tail",
        ],
    )
    write_tsv(
        R_DIAG_TABLE_PATH,
        r_rows,
        ["candidate", "variant_id", "r_variant", "observable", "diag_index", "diag_value", "diag_finite"],
    )
    write_tsv(
        FILTER_ATTR_TABLE_PATH,
        filter_rows,
        [
            "candidate",
            "variant_id",
            "linear",
            "r_variant",
            "status",
            "filter_name",
            "filter_N",
            "filter_reduced_form",
            "mod_data_shape",
            "mod_Z_shape",
            "dimx",
            "dimp",
            "dimq",
            "dimeps",
            "nobs",
            "filter_R_shape",
            "filter_Q_shape",
            "filter_P_shape",
            "filter_init_cov_is_none",
            "fdict_seed",
            "fdict_filter_n",
            "fdict_linear",
        ],
    )

    ok_rows = [row for row in component_rows if row.get("status") == "OK" and row.get("components_all_finite") is True]
    best_by_candidate: dict[str, Any] = {}
    for candidate in CANDIDATES:
        rows = [row for row in ok_rows if row["candidate"] == candidate]
        if rows:
            best_by_candidate[candidate] = min(rows, key=lambda row: float(row["abs_lprob_gap_to_dynare_logpo2_max"]))
    result["candidate_results"] = candidate_results
    result["best_by_candidate"] = best_by_candidate
    result["source_audit_path"] = str(SOURCE_AUDIT_PATH)
    result["source_covariance_evidence_path"] = str(SOURCE_COVARIANCE_EVIDENCE_PATH)
    result["dynare_measurement_audit_path"] = str(DYNA_MEASUREMENT_AUDIT_PATH)
    result["component_table_path"] = str(COMPONENT_TABLE_PATH)
    result["r_diag_table_path"] = str(R_DIAG_TABLE_PATH)
    result["filter_attr_table_path"] = str(FILTER_ATTR_TABLE_PATH)
    result["source_data_hash_initial"] = source_data_hash_initial
    result["source_data_hash_final"] = sha256(SRC_DATA_PATH)
    result["source_data_unchanged"] = result["source_data_hash_final"] == source_data_hash_initial

    has_small_gap = any(float(row.get("abs_lprob_gap_to_dynare_logpo2_max", math.inf)) < 25 for row in ok_rows)
    has_kalman_ok = any(row.get("status") == "OK" and row.get("linear") is True for row in component_rows)
    zero_ok = any(row.get("status") == "OK" and row.get("r_variant") == "zero" for row in component_rows)
    if has_small_gap:
        result["verdict"] = "D71_FILTER_COVARIANCE_SMALL_GAP_CANDIDATE_NEEDS_REVIEW"
    elif has_kalman_ok:
        result["verdict"] = "D71_FILTER_COVARIANCE_CLASSIFIED_LARGE_GAP_REMAINS"
    elif zero_ok:
        result["verdict"] = "D71_COVARIANCE_VARIANTS_CLASSIFIED_KALMAN_BLOCKED"
    else:
        result["verdict"] = "D71_FILTER_COVARIANCE_DIAGNOSTIC_BLOCKED"
    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
