#!/usr/bin/env python3
"""D76 D75-D restricted pydsge mapping and objective-accounting diagnostic."""

from __future__ import annotations

import csv
import difflib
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
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
SRC_DIR = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources"

D68_DIR = FOUNDATION / "bgs_d68_pydsge_setup_loglike_parity_preflight_2026_06_22"
D68_RUNNER = D68_DIR / "run/d68_pydsge_setup_loglike_preflight.py"
D75_DIR = FOUNDATION / "bgs_d75_remaining_blocker_resolution_2026_06_23"

SRC_YAML = SRC_DIR / "bgs_rnk_exo.yaml"
SRC_DATA = SRC_DIR / "BGS_est_data.csv"
D75_MOD = D75_DIR / "local_inputs/d75d_joint.mod"
D75_MODE = D75_DIR / "local_inputs/d75d_joint/Output/d75d_joint_mode.mat"
D75_DATA = D75_DIR / "local_inputs/BGS_est_data_d75d_joint.csv"
D75_CHAIN = D75_DIR / "local_inputs/d75d_mh40/metropolis/d75d_mh40_mh1_blck1.mat"

LOCAL_DATA = LOCAL / "BGS_est_data_d76_copy.csv"
LOCAL_SOURCE_DATA = LOCAL / "BGS_est_data_d76_source_copy.csv"
LOCAL_MODE = LOCAL / "d76_d75d_mode.mat"
LOCAL_YAML = LOCAL / "bgs_rnk_exo_l68a_d75d_restricted.yaml"
LOCAL_REPLAY_MOD = LOCAL / "d76_d75d_matchedH_replay.mod"

RESULT_JSON = RUN / "d76_d75d_mapping_objective_accounting_result.json"
SOURCE_AUDIT = PKG / "d76_source_artifact_audit.tsv"
RESTRICTION_TABLE = RUN / "d76_restriction_mapping.tsv"
PARAMETER_TABLE = RUN / "d76_parameter_surface_mapping.tsv"
PROJECTION_TABLE = RUN / "d76_mode_projection.tsv"
PYDSGE_SETUP_TABLE = RUN / "d76_pydsge_setup_summary.tsv"
PYDSGE_COMPONENT_TABLE = RUN / "d76_pydsge_component_accounting.tsv"
PYDSGE_LOGPROB_TABLE = RUN / "d76_pydsge_logprob_draws.tsv"
PYDSGE_PRIOR_TABLE = RUN / "d76_pydsge_prior_by_parameter.tsv"
DYNA_REPLAY_TABLE = RUN / "d76_dynare_replay_summary.tsv"
DYNA_PRIOR_TABLE = RUN / "d76_dynare_prior_probe.tsv"
OBJECTIVE_TABLE = RUN / "d76_objective_accounting.tsv"
VARIANT_DIFF = PKG / "d76_declared_variant_diff.md"
COMPAT_PATH = RUN / "d76_compatibility_shim_report.tsv"

OFFICIAL_L68B_ROW = "    ~ nn*N_N = omega/gamma*(KB_Y*(q(-1)+k(-1)) + QB*BB_Y*(qb(-1)+b(-1)))"
VARIANT_L68A_ROW = "    ~ nn*N_N = omega/gamma*(KB_Y*(q(-1)+kb(-1)) + QB*BB_Y*(qb(-1)+bb(-1)))"

EXPECTED_FIXED = {
    "zeta_w": 0.7,
    "rho_g": 0.8,
    "rho_i": 0.5,
    "rho_z": 0.7,
    "rho_w": 0.7,
    "rho_gz": 0.01,
    "lamb_cbl": 0.149,
    "mean_term_spread": 0.1975,
    "mean_spread": 0.5739,
}
EXPECTED_FIXED_NAMES = sorted(EXPECTED_FIXED)
EXPECTED_PYDSGE_PRIORS = 45
TARGET_FINITE_DRAWS = 4
MAX_DRAW_ATTEMPTS = 80
EXPECTED_OBSERVABLES = [
    "GDP",
    "Cons",
    "Inv",
    "Lab",
    "Infl",
    "Wage",
    "FFR",
    "CB_Bonds_10Y",
    "CBL",
    "CB_Loans",
    "GZSpread",
]
OBS_R_DIAG = {
    "GDP": 0.0057164976565316945,
    "Cons": 0.002347605996371317,
    "Inv": 0.07946734964832966,
    "Lab": 0.12080351301698967,
    "Infl": 0.0036882049161945877,
    "Wage": 0.005399107696385118,
    "FFR": 0.000994257342176621,
    "CB_Bonds_10Y": 0.012865047632030304,
    "CBL": 0.0007970174102701662,
    "CB_Loans": 0.011732580070607526,
    "GZSpread": 0.0005450721663324582,
}


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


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


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def fail_result(result: dict[str, Any], step: str, exc: BaseException) -> None:
    result[f"{step}_status"] = "ERROR"
    result[f"{step}_error_type"] = type(exc).__name__
    result[f"{step}_error"] = str(exc)
    result[f"{step}_traceback_tail"] = traceback.format_exc().splitlines()[-40:]


def load_d68():
    spec = importlib.util.spec_from_file_location("d68_runner", D68_RUNNER)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load D68 runner from {D68_RUNNER}")
    module = importlib.util.module_from_spec(spec)
    sys.modules["d68_runner"] = module
    spec.loader.exec_module(module)
    return module


def mat_names(values: np.ndarray) -> list[str]:
    arr = np.asarray(values)
    iterable = arr if arr.ndim == 1 else arr[:, 0]
    names: list[str] = []
    for item in iterable:
        if isinstance(item, np.ndarray):
            flat = item.reshape(-1)
            names.append(str(flat[0]) if flat.size else "")
        else:
            names.append(str(item))
    return names


def mode_map(path: Path, d68) -> dict[str, float]:
    data = sio.loadmat(path)
    dynare_names = mat_names(data["parameter_names"])
    values = np.asarray(data["xparam1"]).reshape(-1)
    return {d68.SHOCK_NAME_MAP.get(name, name): float(value) for name, value in zip(dynare_names, values)}


def mode_inspection(path: Path) -> dict[str, Any]:
    data = sio.loadmat(path)
    xparam = np.asarray(data.get("xparam1", [])).reshape(-1)
    hh = np.asarray(data.get("hh", np.array([[]])))
    out: dict[str, Any] = {
        "parameter_count": int(xparam.size),
        "xparam_finite": f"{int(np.isfinite(xparam).sum())}/{int(xparam.size)}",
        "hh_shape": list(hh.shape),
        "hh_finite": f"{int(np.isfinite(hh).sum())}/{int(hh.size)}" if hh.size else "0/0",
        "hh_cholesky": "not_checked",
        "fval": float(np.asarray(data["fval"]).reshape(-1)[0]) if "fval" in data else math.nan,
    }
    if hh.size and hh.shape[0] == hh.shape[1] and np.isfinite(hh).all():
        try:
            np.linalg.cholesky(hh)
            out["hh_cholesky"] = "pass"
        except Exception as exc:  # noqa: BLE001
            out["hh_cholesky"] = f"fail:{type(exc).__name__}"
    elif hh.size:
        out["hh_cholesky"] = "fail:nonfinite_or_nonsquare"
    return out


def csv_row_count(path: Path) -> int:
    first = path.read_text(encoding="utf-8").splitlines()[0]
    delimiter = ";" if first.count(";") > first.count(",") else ","
    with path.open(newline="", encoding="utf-8") as handle:
        return sum(1 for _ in csv.reader(handle, delimiter=delimiter)) - 1


def yaml_like_section(text: str, start_pattern: str, stop_patterns: list[str]) -> str:
    start = re.search(start_pattern, text, re.M)
    if not start:
        return ""
    tail = text[start.end() :]
    stops = [re.search(pattern, tail, re.M) for pattern in stop_patterns]
    positions = [match.start() for match in stops if match is not None]
    end = min(positions) if positions else len(tail)
    return tail[:end]


def split_bracket_list(value: str) -> list[str]:
    value = value.strip()
    if value.startswith("[") and value.endswith("]"):
        value = value[1:-1]
    return [item.strip() for item in value.split(",") if item.strip()]


def yaml_prior_rows_from_text(text: str) -> dict[str, list[str]]:
    section = yaml_like_section(text, r"^\s{2}prior:\s*$", [r"^\s{2}[A-Za-z_].*:\s*$"])
    rows: dict[str, list[str]] = {}
    for line in section.splitlines():
        clean = line.split("#", 1)[0].rstrip()
        match = re.match(r"^\s{4}([A-Za-z0-9_]+)\s*:\s*(\[.*\])\s*$", clean)
        if match:
            rows[match.group(1)] = split_bracket_list(match.group(2))
    return rows


def calibration_value(text: str, name: str) -> str:
    pattern = re.compile(rf"^(\s{{4}}{re.escape(name)}\s*:\s*)(.*?)(\s*(?:#.*)?)$", re.M)
    match = pattern.search(text)
    return match.group(2).strip() if match else "MISSING"


def set_calibration_value(text: str, name: str, value: float) -> str:
    pattern = re.compile(rf"^(\s{{4}}{re.escape(name)}\s*:\s*)(.*?)(\s*(?:#.*)?)$", re.M)

    def repl(match: re.Match[str]) -> str:
        return f"{match.group(1)}{value:.15g}{match.group(3)}"

    new_text, count = pattern.subn(repl, text, count=1)
    if count != 1:
        raise RuntimeError(f"expected one calibration row for {name}, found {count}")
    return new_text


def prior_row(text: str, name: str) -> str:
    pattern = re.compile(rf"^\s{{4}}{re.escape(name)}[ \t]*:[ \t]*\[.*?\][ \t]*(?:#.*)?$", re.M)
    match = pattern.search(text)
    return match.group(0).strip() if match else "MISSING"


def remove_prior_row(text: str, name: str) -> str:
    pattern = re.compile(rf"^\s{{4}}{re.escape(name)}[ \t]*:[ \t]*\[.*?\][ \t]*(?:#.*)?\n?", re.M)
    new_text, count = pattern.subn("", text, count=1)
    if count != 1:
        raise RuntimeError(f"expected one prior row for {name}, found {count}")
    return new_text


def parse_prior_names_from_text(text: str) -> list[str]:
    match = re.search(r"^estimation:\s*$", text, re.M)
    if not match:
        raise RuntimeError("estimation section not found")
    prior_match = re.search(r"^\s{2}prior:\s*$", text[match.start():], re.M)
    if not prior_match:
        raise RuntimeError("prior section not found")
    start = match.start() + prior_match.end()
    rows: list[str] = []
    for line in text[start:].splitlines():
        if line and not line.startswith(" ") and not line.startswith("#"):
            break
        row_match = re.match(r"^\s{4}([A-Za-z0-9_]+)\s*:\s*\[", line)
        if row_match:
            rows.append(row_match.group(1))
    return rows


def dynare_block(text: str, name: str) -> str:
    match = re.search(rf"{name}\s*;(.*?)end\s*;", text, re.S)
    return match.group(1) if match else ""


def dynare_estimated_names(text: str, d68) -> list[str]:
    rows: list[str] = []
    for raw in dynare_block(text, "estimated_params").splitlines():
        line = raw.strip()
        if not line or line.startswith("//"):
            continue
        line = line.rstrip(";")
        parts = [part.strip() for part in line.split(",")]
        if len(parts) < 7:
            continue
        if parts[0].startswith("stderr "):
            name = d68.SHOCK_NAME_MAP.get(parts[0].split(None, 1)[1], parts[0].split(None, 1)[1])
        else:
            name = parts[0]
        rows.append(name)
    return rows


def parse_varobs(text: str) -> list[str]:
    comment_stripped_lines = [line.split("//", 1)[0] for line in text.splitlines()]
    match = re.search(r"^\s*varobs\s+(.*?);", "\n".join(comment_stripped_lines), re.S | re.M)
    if not match:
        return []
    return [token for token in re.split(r"\s+", match.group(1).strip()) if token]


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


def source_to_l68a_text() -> str:
    source = SRC_YAML.read_text(encoding="utf-8")
    count = source.count(OFFICIAL_L68B_ROW)
    if count != 1:
        raise RuntimeError(f"expected one L68-B row occurrence, found {count}")
    return source.replace(OFFICIAL_L68B_ROW, VARIANT_L68A_ROW, 1)


def build_restricted_yaml(source_text: str, l68a_text: str) -> tuple[str, list[dict[str, Any]]]:
    text = l68a_text
    rows: list[dict[str, Any]] = []
    for name in EXPECTED_FIXED_NAMES:
        old_cal = calibration_value(text, name)
        old_prior = prior_row(text, name)
        text = set_calibration_value(text, name, EXPECTED_FIXED[name])
        text = remove_prior_row(text, name)
        rows.append(
            {
                "parameter": name,
                "action": "fixed_remove_from_prior_set_calibration",
                "old_calibration": old_cal,
                "new_calibration": EXPECTED_FIXED[name],
                "old_prior": old_prior,
                "new_prior": "REMOVED",
                "rationale": "D75-D fixed/deferred row",
            }
        )
    LOCAL_YAML.write_text(text, encoding="utf-8")
    diff = "\n".join(
        difflib.unified_diff(
            source_text.splitlines(),
            text.splitlines(),
            fromfile=rel(SRC_YAML),
            tofile=rel(LOCAL_YAML),
            lineterm="",
        )
    )
    VARIANT_DIFF.write_text(
        "# D76 Declared Package-Local Variant Diff\n\n"
        "D76 starts from the source YAML, applies the L68-A row correction, and removes exactly the D75-D fixed/deferred rows from the prior.\n\n"
        "```diff\n"
        + diff
        + "\n```\n",
        encoding="utf-8",
    )
    return text, rows


def corrected_data(path: Path) -> pd.DataFrame:
    raw = pd.read_csv(path, sep=";")
    parsed = pd.to_datetime(raw["date"], dayfirst=True)
    future_mask = parsed.dt.year > 2026
    parsed.loc[future_mask] = parsed.loc[future_mask] - pd.DateOffset(years=100)
    data = raw.drop(columns=["date"])
    data.index = pd.PeriodIndex(parsed.dt.to_period("Q"), freq="Q").to_timestamp(how="start")
    data.index.name = "date"
    return data


def author_qe_covariance(mod) -> np.ndarray:
    obs_cov = mod.create_obs_cov(1e-1)
    for obs in ["FFR", "CB_Bonds_10Y", "CB_Loans", "CBL"]:
        obs_cov[mod.observables.index(obs), mod.observables.index(obs)] /= 1e1
    return obs_cov


def logprob(mod, draw: np.ndarray, linear: bool | None) -> tuple[str, Any, bool, str]:
    try:
        value = mod.lprob(draw, linear=linear, verbose=False, lprob_seed="set")
        finite = bool(math.isfinite(float(value)))
        return "OK", float(value), finite, ""
    except Exception as exc:  # noqa: BLE001
        return f"ERROR:{type(exc).__name__}", "NA", False, str(exc)


def project_mode(prior_names: list[str], mapped_mode: dict[str, float]) -> tuple[np.ndarray, list[dict[str, Any]], bool, list[str]]:
    rows: list[dict[str, Any]] = []
    vector: list[float] = []
    missing: list[str] = []
    for idx, name in enumerate(prior_names):
        if name in mapped_mode:
            value: Any = mapped_mode[name]
            vector.append(float(value))
            status = "mapped_from_d75d_dynare_mode"
        else:
            value = "MISSING"
            missing.append(name)
            status = "missing_from_d75d_dynare_mode"
        rows.append(
            {
                "prior_index": idx,
                "pydsge_prior_name": name,
                "dynare_mode_value": value,
                "projection_status": status,
            }
        )
    return np.asarray(vector, dtype=float), rows, not missing, missing


def prior_component_rows(mod, vector: np.ndarray, prior_names: list[str]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    prior_specs = getattr(mod, "prior", {})
    for idx, name in enumerate(prior_names):
        value = float(vector[idx])
        try:
            lp = float(mod.prior[name].logpdf(value))
            finite = bool(math.isfinite(lp))
        except Exception as exc:  # noqa: BLE001
            lp = math.nan
            finite = False
            error = f"{type(exc).__name__}:{exc}"
        else:
            error = ""
        rows.append(
            {
                "prior_index": idx,
                "parameter": name,
                "value": value,
                "pydsge_prior_spec": str(prior_specs.get(name, "")),
                "pydsge_prior_logpdf": lp,
                "finite": finite,
                "error": error,
            }
        )
    return rows


def run_logged(cmd: list[str], label: str, timeout_seconds: int, cwd: Path) -> tuple[int, float]:
    LOGS.mkdir(parents=True, exist_ok=True)
    start = time.time()
    try:
        proc = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout_seconds, check=False)
        (LOGS / f"{label}_stdout.log").write_text(proc.stdout, encoding="utf-8")
        (LOGS / f"{label}_stderr.log").write_text(proc.stderr, encoding="utf-8")
        return proc.returncode, time.time() - start
    except subprocess.TimeoutExpired as exc:
        stdout = exc.stdout.decode() if isinstance(exc.stdout, bytes) else (exc.stdout or "")
        stderr = exc.stderr.decode() if isinstance(exc.stderr, bytes) else (exc.stderr or "")
        (LOGS / f"{label}_stdout.log").write_text(stdout, encoding="utf-8")
        (LOGS / f"{label}_stderr.log").write_text(stderr + "\nTIMEOUT_EXPIRED\n", encoding="utf-8")
        return 124, time.time() - start


def patch_estimation_for_replay(source: str) -> str:
    match = re.search(r"estimation\s*\((.*?)\)\s*;", source, flags=re.S)
    if not match:
        raise RuntimeError("estimation command not found")
    body = match.group(1)
    replacements = {
        "mode_file": "'d76_d75d_mode'",
        "datafile": "'BGS_est_data_d76_copy.csv'",
        "mode_compute": "0",
        "mh_replic": "0",
        "mh_nblocks": "1",
        "mh_drop": "0",
        "cova_compute": "1",
        "lik_init": "1",
        "prefilter": "0",
    }
    for key, value in replacements.items():
        if re.search(rf"{key}\s*=", body):
            body = re.sub(rf"{key}\s*=\s*[^,\)]+", f"{key}={value}", body)
        else:
            body = body.rstrip() + f", {key}={value}"
    return source[: match.start()] + f"estimation({body});" + source[match.end() :]


def parse_initial_value(log_path: Path) -> float:
    if not log_path.exists():
        return math.nan
    text = log_path.read_text(encoding="utf-8", errors="replace")
    match = re.search(r"Initial value of the log posterior \(or likelihood\):\s*([-+0-9.eE]+)", text)
    return float(match.group(1)) if match else math.nan


def inspect_dynare_results(variant: str) -> dict[str, Any]:
    mat_path = LOCAL / variant / "Output" / f"{variant}_results.mat"
    if not mat_path.exists():
        return {
            "results_mat": str(mat_path),
            "results_mat_exists": False,
            "H_dim": "MISSING",
            "H_diag_sum": "MISSING",
            "estim_params_nvx": "MISSING",
            "estim_params_nvn": "MISSING",
            "estim_params_np": "MISSING",
            "estimated_dimension_check": "MISSING",
        }
    code = (
        f"load('{mat_path}'); "
        "printf('H_DIM %dx%d\\n', rows(M_.H), columns(M_.H)); "
        "printf('H_DIAG_SUM %.17g\\n', sum(diag(M_.H))); "
        "printf('EST_NVX %d\\n', estim_params_.nvx); "
        "printf('EST_NVN %d\\n', estim_params_.nvn); "
        "printf('EST_NP %d\\n', estim_params_.np);"
    )
    rc, seconds = run_logged(["octave", "--no-gui", "--quiet", "--eval", code], f"{variant}_inspect_results", 120, ROOT)
    stdout = (LOGS / f"{variant}_inspect_results_stdout.log").read_text(encoding="utf-8", errors="replace")
    parsed: dict[str, Any] = {
        "results_mat": str(mat_path),
        "results_mat_exists": True,
        "inspect_returncode": rc,
        "inspect_seconds": round(seconds, 3),
        "H_dim": "MISSING",
        "H_diag_sum": "MISSING",
        "estim_params_nvx": "MISSING",
        "estim_params_nvn": "MISSING",
        "estim_params_np": "MISSING",
    }
    for line in stdout.splitlines():
        parts = line.strip().split(maxsplit=1)
        if len(parts) != 2:
            continue
        key, value = parts
        if key == "H_DIM":
            parsed["H_dim"] = value
        elif key == "H_DIAG_SUM":
            parsed["H_diag_sum"] = value
        elif key == "EST_NVX":
            parsed["estim_params_nvx"] = value
        elif key == "EST_NVN":
            parsed["estim_params_nvn"] = value
        elif key == "EST_NP":
            parsed["estim_params_np"] = value
    parsed["estimated_dimension_check"] = (
        "PASS_45D_NO_ESTIMATED_MEASUREMENT_ERROR"
        if parsed["estim_params_nvx"] == "11" and parsed["estim_params_nvn"] == "0" and parsed["estim_params_np"] == "34"
        else "FAIL_DIMENSION_CHANGED_OR_MISSING"
    )
    return parsed


def run_dynare_replay() -> dict[str, Any]:
    shutil.copy2(D75_MODE, LOCAL_MODE)
    source = D75_MOD.read_text(encoding="utf-8")
    replay = patch_estimation_for_replay(source)
    LOCAL_REPLAY_MOD.write_text(
        "// D76 package-local D75-D matched-H no-MCMC replay.\n"
        "// Starts from D75-D d75d_joint.mod, uses saved D75-D mode, source data copy, mh_replic=0, lik_init=1.\n"
        "// No source YAML/data/model edit. No posterior, convergence, shock, counterfactual, or final truth claim.\n"
        + replay,
        encoding="utf-8",
    )
    parser_rc, parser_seconds = run_logged(
        ["/usr/bin/dynare-preprocessor", LOCAL_REPLAY_MOD.name, "onlyjson", "json=parse", "notime"],
        "d76_d75d_matchedH_replay_parser",
        90,
        LOCAL,
    )
    dynare_rc: int | str = "SKIPPED"
    dynare_seconds: float | str = "SKIPPED"
    initial_value = math.nan
    if parser_rc == 0:
        dynare_rc, dynare_seconds = run_logged(
            [
                "octave",
                "--no-gui",
                "--quiet",
                "--eval",
                (
                    "setenv('XDG_RUNTIME_DIR','/tmp/d76-d75d-runtime'); "
                    "addpath('/usr/lib/dynare/matlab'); "
                    f"dynare {LOCAL_REPLAY_MOD.name} noclearall nograph nointeractive"
                ),
            ],
            "d76_d75d_matchedH_replay_dynare",
            420,
            LOCAL,
        )
        initial_value = parse_initial_value(LOCAL / "d76_d75d_matchedH_replay.log")
    inspect = inspect_dynare_results("d76_d75d_matchedH_replay")
    row = {
        "variant": "d76_d75d_matchedH_replay",
        "mod_path": str(LOCAL_REPLAY_MOD),
        "mod_sha256": sha256(LOCAL_REPLAY_MOD) if LOCAL_REPLAY_MOD.exists() else "",
        "data_path": str(LOCAL_DATA),
        "mode_path": str(LOCAL_MODE),
        "parser_returncode": parser_rc,
        "parser_seconds": round(parser_seconds, 3),
        "dynare_returncode": dynare_rc,
        "dynare_seconds": round(dynare_seconds, 3) if isinstance(dynare_seconds, float) else dynare_seconds,
        "initial_log_posterior_or_likelihood": initial_value,
        "stdout_log": str(LOGS / "d76_d75d_matchedH_replay_dynare_stdout.log"),
        "stderr_log": str(LOGS / "d76_d75d_matchedH_replay_dynare_stderr.log"),
        **inspect,
    }
    write_tsv(
        DYNA_REPLAY_TABLE,
        [row],
        [
            "variant",
            "mod_path",
            "mod_sha256",
            "data_path",
            "mode_path",
            "parser_returncode",
            "parser_seconds",
            "dynare_returncode",
            "dynare_seconds",
            "initial_log_posterior_or_likelihood",
            "results_mat",
            "results_mat_exists",
            "inspect_returncode",
            "inspect_seconds",
            "H_dim",
            "H_diag_sum",
            "estim_params_nvx",
            "estim_params_nvn",
            "estim_params_np",
            "estimated_dimension_check",
            "stdout_log",
            "stderr_log",
        ],
    )
    return row


def run_octave_prior_probe() -> dict[str, Any]:
    results = LOCAL / "d76_d75d_matchedH_replay/Output/d76_d75d_matchedH_replay_results.mat"
    code = (
        "addpath('/usr/lib/dynare/matlab'); "
        f"r=load('{results}'); "
        f"m=load('{LOCAL_MODE}'); "
        "priordens(m.xparam1(:),r.bayestopt_.pshape(:),r.bayestopt_.p6(:),r.bayestopt_.p7(:),r.bayestopt_.p3(:),r.bayestopt_.p4(:),1); "
        "[lp,dl,d2,info]=priordens(m.xparam1(:),r.bayestopt_.pshape(:),r.bayestopt_.p6(:),r.bayestopt_.p7(:),r.bayestopt_.p3(:),r.bayestopt_.p4(:)); "
        "fprintf('DYNARE_PRIOR_LOGDENSITY %.15g\\n', lp); "
        "fprintf('DYNARE_PRIOR_INFO %.15g\\n', info);"
    )
    rc, seconds = run_logged(["timeout", "120", "octave", "--no-gui", "--quiet", "--eval", code], "d76_d75d_dynare_prior_probe", 150, ROOT)
    stdout = (LOGS / "d76_d75d_dynare_prior_probe_stdout.log").read_text(encoding="utf-8", errors="replace")
    stderr = (LOGS / "d76_d75d_dynare_prior_probe_stderr.log").read_text(encoding="utf-8", errors="replace")
    lp = math.nan
    info = math.nan
    for line in stdout.splitlines():
        if line.startswith("DYNARE_PRIOR_LOGDENSITY"):
            lp = float(line.split()[-1])
        if line.startswith("DYNARE_PRIOR_INFO"):
            info = float(line.split()[-1])
    row = {
        "candidate": "D75-D",
        "returncode": rc,
        "seconds": round(seconds, 3),
        "dynare_prior_logdensity": lp,
        "dynare_prior_info": info,
        "status": "OK" if rc == 0 and math.isfinite(lp) else "FAILED",
        "stdout_tail": " | ".join(stdout.splitlines()[-8:]),
        "stderr_tail": " | ".join(stderr.splitlines()[-8:]),
    }
    write_tsv(
        DYNA_PRIOR_TABLE,
        [row],
        ["candidate", "returncode", "seconds", "dynare_prior_logdensity", "dynare_prior_info", "status", "stdout_tail", "stderr_tail"],
    )
    return row


def classify_objective(row: dict[str, Any]) -> str:
    if not row["all_required_components_finite"]:
        return "OBJECTIVE_ACCOUNTING_BLOCKED_NONFINITE_COMPONENT"
    if abs(row["pydsge_lprob_minus_dynare_objective"]) < 5 and abs(row["pydsge_llike_minus_dynare_implied_llike"]) < 1:
        return "D75D_OBJECTIVE_ACCOUNTING_NEAR_D73_D74_BRIDGE"
    if abs(row["pydsge_llike_minus_dynare_implied_llike"]) < 1:
        return "D75D_LIKELIHOOD_BRIDGED_PRIOR_NORMALIZATION_REMAINS"
    return "D75D_OBJECTIVE_ACCOUNTING_RESIDUAL_NEEDS_D77_REVIEW"


def main() -> None:
    started = time.time()
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D76",
        "role": "bounded_d75d_mapping_and_objective_accounting_not_posterior",
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "git_commit": git_commit(ROOT),
        "command": str(Path(__file__)),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "non_claims": [
            "no_source_edit",
            "no_mcmc",
            "no_posterior_validity",
            "no_convergence",
            "no_active_lamb_cbl_repair",
            "no_full_54_parameter_model",
            "no_pydsge_dynare_equivalence",
            "no_shock_extraction",
            "no_counterfactual",
            "no_final_bgs_truth",
        ],
    }

    source_rows = [
        {"role": "source_yaml", "path": str(SRC_YAML), "exists": SRC_YAML.exists(), "sha256": sha256(SRC_YAML) if SRC_YAML.exists() else ""},
        {"role": "source_data", "path": str(SRC_DATA), "exists": SRC_DATA.exists(), "sha256": sha256(SRC_DATA) if SRC_DATA.exists() else ""},
        {"role": "d75_mod", "path": str(D75_MOD), "exists": D75_MOD.exists(), "sha256": sha256(D75_MOD) if D75_MOD.exists() else ""},
        {"role": "d75_mode", "path": str(D75_MODE), "exists": D75_MODE.exists(), "sha256": sha256(D75_MODE) if D75_MODE.exists() else ""},
        {"role": "d75_data", "path": str(D75_DATA), "exists": D75_DATA.exists(), "sha256": sha256(D75_DATA) if D75_DATA.exists() else ""},
        {"role": "d75_mh40_chain", "path": str(D75_CHAIN), "exists": D75_CHAIN.exists(), "sha256": sha256(D75_CHAIN) if D75_CHAIN.exists() else ""},
    ]
    write_tsv(SOURCE_AUDIT, source_rows, ["role", "path", "exists", "sha256"])
    missing_sources = [row for row in source_rows if not row["exists"]]
    if missing_sources:
        result["verdict"] = "D76_BLOCKED_SOURCE_ARTIFACT_MISSING"
        result["missing_sources"] = missing_sources
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        return

    shutil.copy2(SRC_DATA, LOCAL_SOURCE_DATA)
    shutil.copy2(D75_DATA, LOCAL_DATA)
    try:
        d68 = load_d68()
        d68.LOCAL_DATA_PATH = LOCAL_SOURCE_DATA
        d68.COMPAT_PATH = COMPAT_PATH
        d68.COMPAT_ROWS = []
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "load_d68", exc)
        result["verdict"] = "D76_BLOCKED_D68_COMPAT_IMPORT"
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        return

    source_text = SRC_YAML.read_text(encoding="utf-8")
    try:
        l68a_text = source_to_l68a_text()
        restricted_text, restriction_rows = build_restricted_yaml(source_text, l68a_text)
        write_tsv(
            RESTRICTION_TABLE,
            restriction_rows,
            ["parameter", "action", "old_calibration", "new_calibration", "old_prior", "new_prior", "rationale"],
        )
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "build_restricted_yaml", exc)
        result["verdict"] = "D76_BLOCKED_RESTRICTED_YAML_BUILD"
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        return

    source_prior_rows = yaml_prior_rows_from_text(l68a_text)
    restricted_prior_names = parse_prior_names_from_text(restricted_text)
    d75_text = D75_MOD.read_text(encoding="utf-8")
    d75_estimated_names = dynare_estimated_names(d75_text, d68)
    d75_varobs = parse_varobs(d75_text)
    d75_options = parse_estimation_options(d75_text)
    source_prior_names = list(source_prior_rows.keys())
    removed_names = sorted(set(source_prior_names) - set(restricted_prior_names))
    active_intersection = sorted(set(restricted_prior_names) & set(d75_estimated_names))
    mapping_rows = []
    for idx, name in enumerate(source_prior_names):
        mapping_rows.append(
            {
                "source_prior_index": idx,
                "parameter": name,
                "source_prior_spec": source_prior_rows.get(name, ""),
                "d75d_dynare_status": "estimated" if name in d75_estimated_names else "fixed_or_deferred",
                "d76_pydsge_status": "prior_active" if name in restricted_prior_names else "fixed_removed_from_prior",
                "fixed_value_if_removed": EXPECTED_FIXED.get(name, ""),
                "mode_present": name in mode_map(D75_MODE, d68),
            }
        )
    write_tsv(
        PARAMETER_TABLE,
        mapping_rows,
        ["source_prior_index", "parameter", "source_prior_spec", "d75d_dynare_status", "d76_pydsge_status", "fixed_value_if_removed", "mode_present"],
    )
    mapping_gate = (
        len(source_prior_names) == 54
        and len(d75_estimated_names) == 45
        and len(restricted_prior_names) == EXPECTED_PYDSGE_PRIORS
        and removed_names == EXPECTED_FIXED_NAMES
        and sorted(active_intersection) == sorted(restricted_prior_names)
    )
    result["mapping_gate"] = {
        "source_prior_count": len(source_prior_names),
        "d75_estimated_count": len(d75_estimated_names),
        "restricted_prior_count": len(restricted_prior_names),
        "removed_names": removed_names,
        "expected_removed_names": EXPECTED_FIXED_NAMES,
        "mapping_gate_pass": mapping_gate,
        "d75_varobs": d75_varobs,
        "d75_estimation_options": d75_options,
    }
    if not mapping_gate:
        result["verdict"] = "D76_BLOCKED_PARAMETER_SURFACE_MAPPING_GATE_FAILED"
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        return

    d68.install_numba_cache_shim()
    d68.install_compat_shims()
    d68.install_pydsge_symbol_shim()
    d68.write_compat_report()
    try:
        from pydsge import DSGE
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "pydsge_import", exc)
        result["verdict"] = "D76_BLOCKED_PYDSGE_IMPORT"
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        return

    pydsge_result: dict[str, Any] = {}
    try:
        mod = DSGE.read(str(LOCAL_YAML))
        data = corrected_data(LOCAL_SOURCE_DATA)
        zlb = float(mod.get_par("elb_level"))
        data["FFR"] = np.maximum(data["FFR"], zlb)
        loaded = mod.load_data(data, start="1973-04-01", end="2019-10-01")
        # Keep D68-compatible pool setup so bounded prior-draw diagnostics work.
        mod.prep_estim(N=350, seed=0, verbose=False, linear=True)
        mod.filter.R = author_qe_covariance(mod)
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        mapped = mode_map(D75_MODE, d68)
        vector, projection_rows, projection_complete, projection_missing = project_mode(prior_names, mapped)
        write_tsv(PROJECTION_TABLE, projection_rows, ["prior_index", "pydsge_prior_name", "dynare_mode_value", "projection_status"])
        lprior = float(mod.lprior(vector)) if projection_complete else math.nan
        llike = float(mod.llike(vector, mod.par_fix.copy(), True, False, mod.fdict["seed"])) if projection_complete else math.nan
        lprob = float(mod.lprob(vector, linear=True, verbose=False, lprob_seed="set")) if projection_complete else math.nan
        get_ll = float(mod.get_ll(seed=mod.fdict["seed"]))
        prior_rows = prior_component_rows(mod, vector, prior_names) if projection_complete else []
        write_tsv(
            PYDSGE_PRIOR_TABLE,
            prior_rows,
            ["prior_index", "parameter", "value", "pydsge_prior_spec", "pydsge_prior_logpdf", "finite", "error"],
        )
        draw_rows = []
        finite_draws = 0
        attempts = 0
        if projection_complete:
            status, value, finite, error = logprob(mod, vector, True)
            draw_rows.append({"draw_type": "projected_d75d_dynare_mode", "draw_index": 0, "status": status, "log_prob": value, "finite": finite, "error": error})
        while finite_draws < TARGET_FINITE_DRAWS and attempts < MAX_DRAW_ATTEMPTS:
            batch_n = min(16, MAX_DRAW_ATTEMPTS - attempts)
            draws = mod.get_par("prior", nsamples=batch_n, full=False, verbose=False)
            for draw in draws:
                attempts += 1
                status, value, finite, error = logprob(mod, draw, True)
                draw_rows.append({"draw_type": "restricted_prior_draw", "draw_index": attempts, "status": status, "log_prob": value, "finite": finite, "error": error})
                if finite:
                    finite_draws += 1
                if finite_draws >= TARGET_FINITE_DRAWS or attempts >= MAX_DRAW_ATTEMPTS:
                    break
        write_tsv(PYDSGE_LOGPROB_TABLE, draw_rows, ["draw_type", "draw_index", "status", "log_prob", "finite", "error"])
        pydsge_result = {
            "status": "OK",
            "yaml_path": str(LOCAL_YAML),
            "yaml_sha256": sha256(LOCAL_YAML),
            "ndim": int(getattr(mod, "ndim", -1)),
            "npriors": len(getattr(mod, "prior", {})),
            "prior_names": prior_names,
            "observables": list(getattr(mod, "observables", []) or []),
            "loaded_data_shape": list(loaded.shape),
            "loaded_first_index": str(loaded.index[0]),
            "loaded_last_index": str(loaded.index[-1]),
            "loaded_last_quarter": str(loaded.index[-1].to_period("Q")),
            "projection_complete": projection_complete,
            "projection_missing": projection_missing,
            "pydsge_lprior": lprior,
            "pydsge_llike": llike,
            "pydsge_lprob": lprob,
            "pydsge_get_ll": get_ll,
            "components_all_finite": bool(np.isfinite([lprior, llike, lprob, get_ll]).all()),
            "finite_prior_draws": finite_draws,
            "prior_draw_attempts": attempts,
            "prior_draw_gate_pass": finite_draws >= TARGET_FINITE_DRAWS,
            "observable_gate_pass": list(getattr(mod, "observables", []) or []) == EXPECTED_OBSERVABLES,
            "dimension_gate_pass": int(getattr(mod, "ndim", -1)) == EXPECTED_PYDSGE_PRIORS and len(getattr(mod, "prior", {})) == EXPECTED_PYDSGE_PRIORS,
        }
        write_tsv(
            PYDSGE_SETUP_TABLE,
            [pydsge_result],
            [
                "status",
                "yaml_path",
                "yaml_sha256",
                "ndim",
                "npriors",
                "observables",
                "loaded_data_shape",
                "loaded_first_index",
                "loaded_last_index",
                "loaded_last_quarter",
                "projection_complete",
                "projection_missing",
                "pydsge_lprior",
                "pydsge_llike",
                "pydsge_lprob",
                "pydsge_get_ll",
                "components_all_finite",
                "finite_prior_draws",
                "prior_draw_attempts",
                "prior_draw_gate_pass",
                "observable_gate_pass",
                "dimension_gate_pass",
            ],
        )
        write_tsv(
            PYDSGE_COMPONENT_TABLE,
            [
                {
                    "candidate": "D75-D",
                    "variant_id": "kalman_qe_script_R_187_d75d",
                    "pydsge_loaded_rows": int(loaded.shape[0]),
                    "pydsge_lprior": lprior,
                    "pydsge_llike": llike,
                    "pydsge_lprob": lprob,
                    "pydsge_get_ll": get_ll,
                    "components_all_finite": pydsge_result["components_all_finite"],
                }
            ],
            ["candidate", "variant_id", "pydsge_loaded_rows", "pydsge_lprior", "pydsge_llike", "pydsge_lprob", "pydsge_get_ll", "components_all_finite"],
        )
    except Exception as exc:  # noqa: BLE001
        fail_result(pydsge_result, "pydsge_setup_or_components", exc)
        pydsge_result["status"] = "ERROR"
        result["pydsge_result"] = pydsge_result
        result["verdict"] = "D76_BLOCKED_PYDSGE_SETUP_OR_COMPONENTS"
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        return

    dynare_replay = run_dynare_replay()
    dynare_prior = run_octave_prior_probe() if dynare_replay.get("results_mat_exists") else {"status": "SKIPPED", "dynare_prior_logdensity": math.nan}
    mode_info = mode_inspection(D75_MODE)
    mh_logpo2_max = math.nan
    if D75_CHAIN.exists():
        chain = sio.loadmat(D75_CHAIN)
        mh_logpo2 = np.asarray(chain["logpo2"]).reshape(-1)
        mh_logpo2_max = float(np.max(mh_logpo2))

    dyn_obj = float(dynare_replay.get("initial_log_posterior_or_likelihood", math.nan))
    dyn_prior = float(dynare_prior.get("dynare_prior_logdensity", math.nan))
    objective_row = {
        "candidate": "D75-D",
        "pydsge_lprob": pydsge_result["pydsge_lprob"],
        "pydsge_llike": pydsge_result["pydsge_llike"],
        "pydsge_lprior": pydsge_result["pydsge_lprior"],
        "dynare_matchedH_likinit1_objective": dyn_obj,
        "dynare_prior_logdensity": dyn_prior,
        "dynare_implied_llike": dyn_obj - dyn_prior if math.isfinite(dyn_obj) and math.isfinite(dyn_prior) else math.nan,
        "pydsge_lprob_minus_dynare_objective": pydsge_result["pydsge_lprob"] - dyn_obj if math.isfinite(dyn_obj) else math.nan,
        "pydsge_llike_minus_dynare_implied_llike": pydsge_result["pydsge_llike"] - (dyn_obj - dyn_prior) if math.isfinite(dyn_obj) and math.isfinite(dyn_prior) else math.nan,
        "pydsge_minus_dynare_prior": pydsge_result["pydsge_lprior"] - dyn_prior if math.isfinite(dyn_prior) else math.nan,
        "d75_mh40_logpo2_max": mh_logpo2_max,
        "d75_mode_fval": mode_info["fval"],
        "all_required_components_finite": bool(
            pydsge_result.get("components_all_finite")
            and math.isfinite(dyn_obj)
            and math.isfinite(dyn_prior)
            and dynare_replay.get("estimated_dimension_check") == "PASS_45D_NO_ESTIMATED_MEASUREMENT_ERROR"
        ),
    }
    objective_row["classification"] = classify_objective(objective_row)
    write_tsv(
        OBJECTIVE_TABLE,
        [objective_row],
        [
            "candidate",
            "pydsge_lprob",
            "pydsge_llike",
            "pydsge_lprior",
            "dynare_matchedH_likinit1_objective",
            "dynare_prior_logdensity",
            "dynare_implied_llike",
            "pydsge_lprob_minus_dynare_objective",
            "pydsge_llike_minus_dynare_implied_llike",
            "pydsge_minus_dynare_prior",
            "d75_mh40_logpo2_max",
            "d75_mode_fval",
            "all_required_components_finite",
            "classification",
        ],
    )

    final_gate = bool(
        mapping_gate
        and pydsge_result.get("dimension_gate_pass")
        and pydsge_result.get("observable_gate_pass")
        and pydsge_result.get("projection_complete")
        and pydsge_result.get("components_all_finite")
        and pydsge_result.get("prior_draw_gate_pass")
        and dynare_replay.get("parser_returncode") == 0
        and dynare_replay.get("dynare_returncode") == 0
        and dynare_replay.get("estimated_dimension_check") == "PASS_45D_NO_ESTIMATED_MEASUREMENT_ERROR"
        and dynare_prior.get("status") == "OK"
    )
    result.update(
        {
            "mode_inspection": mode_info,
            "local_yaml_path": str(LOCAL_YAML),
            "local_replay_mod_path": str(LOCAL_REPLAY_MOD),
            "local_data_path": str(LOCAL_DATA),
            "local_source_data_path": str(LOCAL_SOURCE_DATA),
            "pydsge_result": pydsge_result,
            "dynare_replay": dynare_replay,
            "dynare_prior": dynare_prior,
            "objective_accounting": objective_row,
            "source_yaml_hash_final": sha256(SRC_YAML),
            "source_data_hash_final": sha256(SRC_DATA),
            "source_yaml_unchanged": sha256(SRC_YAML) == source_rows[0]["sha256"],
            "source_data_unchanged": sha256(SRC_DATA) == source_rows[1]["sha256"],
            "final_gate_pass": final_gate,
            "wall_seconds": round(time.time() - started, 6),
        }
    )
    if final_gate:
        result["verdict"] = "D76_D75D_RESTRICTED_PYDSGE_MAPPING_AND_OBJECTIVE_ACCOUNTING_PASS_WITH_NONCLAIMS"
    else:
        result["verdict"] = "D76_D75D_MAPPING_OR_OBJECTIVE_ACCOUNTING_PARTIAL_OR_BLOCKED"
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
