#!/usr/bin/env python3
"""D91 author-sampler pydsge/DIME or transformed-parameter protocol probe.

This runner first tests the historical pydsge py38 author lane used in prior
local artifacts. It is intentionally mechanics-first and never claims posterior
validity from a short bounded probe.
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
import os
import platform
import shutil
import subprocess
import sys
import time
import traceback
import types
from pathlib import Path
from typing import Any

import h5py
import numpy as np
import pandas as pd
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"
NODE_CARDS = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
SRC_DIR = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources"

D76 = FOUNDATION / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23"
D90 = FOUNDATION / "bgs_d90_d75d_restricted_posterior_protocol_2026_06_25"

SOURCE_YAML = SRC_DIR / "bgs_rnk_exo.yaml"
SOURCE_DATA = SRC_DIR / "BGS_est_data.csv"
D76_YAML = D76 / "local_inputs/bgs_rnk_exo_l68a_d75d_restricted.yaml"
D76_DATA = D76 / "local_inputs/BGS_est_data_d76_copy.csv"
D76_MODE = D76 / "local_inputs/d76_d75d_mode.mat"
D76_RESULT = D76 / "run/d76_d75d_mapping_objective_accounting_result.json"
D90_RESULT = D90 / "run/d90_d75d_restricted_posterior_protocol_result.json"
D90_TRANSFORM_TSV = D90 / "run/d90_b2_transform_rhat_diagnostics.tsv"

RESULT_JSON = RUN / "d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_result.json"
COMPAT_PATH = RUN / "d91_compatibility_shim_report.tsv"
SOURCE_AUDIT = RUN / "d91_source_artifact_audit.tsv"
SUMMARY_TSV = RUN / "d91_author_sampler_summary.tsv"
PROBE_TSV = RUN / "d91_author_sampler_probe.tsv"
HDF_SUMMARY_TSV = RUN / "d91_hdf_summary.tsv"
NODE_CARD = NODE_CARDS / "d91_node_001_author_sampler_pydsge_dime_or_transformed_parameter_protocol.md"
LOCAL_YAML = LOCAL / "bgs_rnk_exo_l68a_d75d_restricted_copy.yaml"
LOCAL_DATA = LOCAL / "BGS_est_data_d91_copy.csv"
LOCAL_MODE = LOCAL / "d91_d75d_mode.mat"

PY38 = Path("/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python")
PROBE_SCRIPT = PKG / "run" / "d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
TARGET_FINITE_STARTS = 16
TARGET_DIME_STEPS = 8
EXPECTED_NDIM = 45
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
WATCHED_PARAMS = ["rootb1", "rootb2", "rho_lk", "e_lk", "phi_y", "LEV", "pac", "theta", "rho_p"]
SHOCK_NAME_MAP = {
    "e_z": "sig_z",
    "e_u": "sig_u",
    "e_g": "sig_g",
    "e_i": "sig_i",
    "e_r": "sig_r",
    "e_p": "sig_p",
    "e_w": "sig_w",
    "e_lk": "sig_lk",
    "e_qe_b": "sig_qe_b",
    "e_qe_k": "sig_qe_k",
    "e_cbl": "sig_cbl",
}

COMPAT_ROWS: list[dict[str, str]] = []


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
        COMPAT_ROWS.append({"shim": "numba.cache_false_for_import_preflight", "status": "INSTALLED_IN_PROCESS", "reason": "historical pydsge/grgrlib compatibility"})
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
        COMPAT_ROWS.append({"shim": "pydsge.symbols.TSymbol.date_defaults", "status": "INSTALLED_IN_PROCESS", "reason": "sympy assumption compatibility"})
    except Exception as exc:  # noqa: BLE001
        COMPAT_ROWS.append({"shim": "pydsge.symbols.TSymbol.date_defaults", "status": f"ERROR:{type(exc).__name__}", "reason": str(exc)})


def write_compat_report() -> None:
    write_tsv(COMPAT_PATH, COMPAT_ROWS, ["shim", "status", "reason"])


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


def read_bgs_data() -> pd.DataFrame:
    last_exc: Exception | None = None
    data: pd.DataFrame | None = None
    for kwargs in (
        {"sep": None, "engine": "python"},
        {"sep": ";", "engine": "python"},
        {"sep": ",", "engine": "python"},
    ):
        try:
            candidate = pd.read_csv(LOCAL_DATA, **kwargs)
            if "date" not in candidate.columns:
                continue
            data = candidate
            break
        except Exception as exc:  # noqa: BLE001
            last_exc = exc
    if data is None:
        raise RuntimeError(f"Unable to parse local data copy {LOCAL_DATA}: {last_exc}")

    raw_date = data["date"].astype(str).str.strip()
    parsed = pd.to_datetime(raw_date, errors="coerce", dayfirst=True)
    quarter_mask = raw_date.str.fullmatch(r"\d{4}Q[1-4]", na=False)
    if quarter_mask.any():
        parsed.loc[quarter_mask] = pd.PeriodIndex(raw_date.loc[quarter_mask], freq="Q").to_timestamp(how="start")
    if parsed.isna().any():
        fallback = pd.to_datetime(raw_date, errors="coerce", dayfirst=False)
        parsed = parsed.fillna(fallback)
    if parsed.isna().any():
        missing_examples = raw_date[parsed.isna()].head(5).tolist()
        raise RuntimeError(f"Unparsed dates in {LOCAL_DATA}: {missing_examples}")

    future_mask = parsed.dt.year > 2026
    if future_mask.any():
        parsed.loc[future_mask] = parsed.loc[future_mask] - pd.DateOffset(years=100)
    data = data.drop(columns=["date"])
    data.index = pd.PeriodIndex(parsed.dt.to_period("Q"), freq="Q").to_timestamp(how="start")
    data.index.name = "date"
    return data


def source_audit() -> list[dict[str, Any]]:
    rows = [
        {"role": "source_yaml", "path": str(SOURCE_YAML), "exists": SOURCE_YAML.exists(), "sha256": sha256(SOURCE_YAML) if SOURCE_YAML.exists() else ""},
        {"role": "source_data", "path": str(SOURCE_DATA), "exists": SOURCE_DATA.exists(), "sha256": sha256(SOURCE_DATA) if SOURCE_DATA.exists() else ""},
        {"role": "d76_yaml", "path": str(D76_YAML), "exists": D76_YAML.exists(), "sha256": sha256(D76_YAML) if D76_YAML.exists() else ""},
        {"role": "d76_data", "path": str(D76_DATA), "exists": D76_DATA.exists(), "sha256": sha256(D76_DATA) if D76_DATA.exists() else ""},
        {"role": "d76_mode", "path": str(D76_MODE), "exists": D76_MODE.exists(), "sha256": sha256(D76_MODE) if D76_MODE.exists() else ""},
        {"role": "d76_result", "path": str(D76_RESULT), "exists": D76_RESULT.exists(), "sha256": sha256(D76_RESULT) if D76_RESULT.exists() else ""},
        {"role": "d90_result", "path": str(D90_RESULT), "exists": D90_RESULT.exists(), "sha256": sha256(D90_RESULT) if D90_RESULT.exists() else ""},
        {"role": "d90_transform_tsv", "path": str(D90_TRANSFORM_TSV), "exists": D90_TRANSFORM_TSV.exists(), "sha256": sha256(D90_TRANSFORM_TSV) if D90_TRANSFORM_TSV.exists() else ""},
    ]
    write_tsv(SOURCE_AUDIT, rows, ["role", "path", "exists", "sha256"])
    return rows


def load_pydsge_module():
    try:
        from pydsge import DSGE
    except Exception as exc:  # noqa: BLE001
        raise RuntimeError(f"pydsge import failed: {exc}") from exc
    return DSGE


def setup_model(DSGE):
    mod = DSGE.read(str(LOCAL_YAML))
    data = read_bgs_data()
    zlb = float(mod.get_par("elb_level"))
    data = data.copy()
    data["FFR"] = np.maximum(data["FFR"], zlb)
    loaded = mod.load_data(data, start="1973-04-01", end="2019-10-01")
    mod.prep_estim(N=350, seed=0, verbose=False, linear=True)
    obs_cov = mod.create_obs_cov(1e-1)
    for obs in ["FFR", "CB_Bonds_10Y", "CB_Loans", "CBL"]:
        obs_cov[mod.observables.index(obs), mod.observables.index(obs)] /= 1e1
    mod.filter.R = obs_cov
    return mod, loaded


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


def prior_names(mod) -> list[str]:
    return list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())


def mode_projection(mod, prior_names_list: list[str]) -> tuple[np.ndarray, list[dict[str, Any]], bool, list[str]]:
    data = sio.loadmat(LOCAL_MODE)
    dynare_names = mat_names(data["parameter_names"])
    values = np.asarray(data["xparam1"]).reshape(-1)
    mapped = {SHOCK_NAME_MAP.get(name, name): float(value) for name, value in zip(dynare_names, values)}
    rows: list[dict[str, Any]] = []
    vector: list[float] = []
    missing: list[str] = []
    for idx, name in enumerate(prior_names_list):
        if name in mapped:
            value = mapped[name]
            status = "mapped_from_d76_dynare_mode"
            vector.append(value)
        else:
            value = "MISSING"
            status = "missing_from_d76_dynare_mode"
            missing.append(name)
        rows.append({"prior_index": idx, "pydsge_prior_name": name, "dynare_mode_value": value, "projection_status": status})
    return np.asarray(vector, dtype=float), rows, not missing, missing


def prior_component_rows(mod, vector: np.ndarray, names: list[str]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for idx, name in enumerate(names):
        value = float(vector[idx])
        try:
            lp = float(mod.prior[name].logpdf(value))
            finite = bool(math.isfinite(lp))
            error = ""
        except Exception as exc:  # noqa: BLE001
            lp = math.nan
            finite = False
            error = f"{type(exc).__name__}:{exc}"
        rows.append(
            {
                "prior_index": idx,
                "parameter": name,
                "value": value,
                "pydsge_prior_spec": str(getattr(mod, "prior", {}).get(name, "")),
                "pydsge_prior_logpdf": lp,
                "finite": finite,
                "error": error,
            }
        )
    return rows


def finite_start_collection(mod, target_n: int) -> tuple[np.ndarray, list[dict[str, Any]], int]:
    finite: list[np.ndarray] = []
    rejected: list[dict[str, Any]] = []
    attempted = 0
    while len(finite) < target_n and attempted < 128:
        draws = mod.get_par("prior", nsamples=min(32, target_n * 4), full=False, verbose=False)
        for draw in draws:
            attempted += 1
            try:
                lp = float(mod.lprob(draw, linear=True, verbose=False, lprob_seed="set"))
                is_finite = bool(math.isfinite(lp))
                error = ""
                status = "OK"
            except Exception as exc:  # noqa: BLE001
                lp = math.nan
                is_finite = False
                error = str(exc)
                status = f"ERROR:{type(exc).__name__}"
            row = {
                "attempt_index": attempted,
                "finite": is_finite,
                "log_prob": lp,
                "status": status,
                "error": error,
                "start_min": float(np.nanmin(draw)),
                "start_max": float(np.nanmax(draw)),
                "start_mean": float(np.nanmean(draw)),
                "start_std": float(np.nanstd(draw)),
                "start_abs_max": float(np.nanmax(np.abs(draw))),
            }
            if is_finite and len(finite) < target_n:
                finite.append(np.asarray(draw, dtype=float))
            else:
                rejected.append(row)
            if len(finite) >= target_n:
                break
    return np.asarray(finite), rejected, attempted


def read_hdf_summary(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {"backend_exists": False}
    with h5py.File(path, "r") as handle:
        chain = np.asarray(handle["mcmc"]["chain"])
        log_prob = np.asarray(handle["mcmc"]["log_prob"])
        accepted = np.asarray(handle["mcmc"]["accepted"])
    return {
        "backend_exists": True,
        "backend_size_bytes": path.stat().st_size,
        "backend_chain_shape": list(chain.shape),
        "backend_log_prob_shape": list(log_prob.shape),
        "backend_log_prob_finite_count": int(np.isfinite(log_prob).sum()),
        "backend_log_prob_total_count": int(log_prob.size),
        "backend_log_prob_all_finite": bool(np.isfinite(log_prob).all()),
        "accepted_moves": int(np.asarray(accepted).sum()),
        "accepted_shape": list(np.asarray(accepted).shape),
    }


def main() -> None:
    started = time.time()
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D91",
        "goal": "D91_AUTHOR_SAMPLER_PYDSGE_DIME_OR_TRANSFORMED_PARAMETER_PROTOCOL_GATE",
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "non_claims": [
            "no_source_edit",
            "no_mcmc_convergence",
            "no_posterior_validity",
            "no_full_54_parameter_model",
            "no_active_lamb_cbl_posterior",
            "no_pydsge_dynare_equivalence",
            "no_shock_extraction",
            "no_counterfactual",
            "no_final_bgs_truth",
        ],
        "author_env": str(PY38),
    }

    if not PY38.exists():
        result["verdict"] = "D91_BLOCKED_AUTHOR_ENV_MISSING"
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return

    source_rows = source_audit()
    result["source_missing"] = [row for row in source_rows if not row["exists"]]
    if result["source_missing"]:
        result["verdict"] = "D91_BLOCKED_SOURCE_ARTIFACT_MISSING"
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return

    try:
        shutil.copy2(D76_YAML, LOCAL_YAML)
        shutil.copy2(D76_DATA, LOCAL_DATA)
        shutil.copy2(D76_MODE, LOCAL_MODE)
        result["local_input_copy_status"] = "OK"
        result["local_input_hashes"] = {
            "yaml": sha256(LOCAL_YAML),
            "data": sha256(LOCAL_DATA),
            "mode": sha256(LOCAL_MODE),
        }
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "local_input_copy", exc)
        result["verdict"] = "D91_BLOCKED_LOCAL_INPUT_COPY"
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=str) + "\n", encoding="utf-8")
        return

    try:
        preflight_cmd = [str(PY38), "-c", "import sys, importlib; import pydsge, emcwrap, grgrlib, econsieve, emcee, numpy, pandas, scipy; print(sys.executable)"]
        preflight_rc, preflight_seconds = run_logged(preflight_cmd, "d91_author_env_preflight", 120, ROOT)
        result["author_env_preflight_rc"] = preflight_rc
        result["author_env_preflight_seconds"] = round(preflight_seconds, 6)
        result["author_env_preflight_status"] = "OK" if preflight_rc == 0 else "ERROR"
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "author_env_preflight", exc)
        result["verdict"] = "D91_BLOCKED_AUTHOR_ENV_PRECHECK"
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=str) + "\n", encoding="utf-8")
        return

    install_numba_cache_shim()
    install_compat_shims()
    install_pydsge_symbol_shim()
    write_compat_report()

    try:
        from pydsge import DSGE
        import emcwrap as ew
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "author_import", exc)
        result["verdict"] = "D91_BLOCKED_AUTHOR_IMPORT"
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=str) + "\n", encoding="utf-8")
        return

    result["author_import_status"] = "OK"
    result["author_sampler_class"] = "DIMEMove"
    result["author_sampler_hint"] = "emcwrap.DIMEMove(aimh_prob=0.1)"

    try:
        mod, loaded = setup_model(DSGE)
        result["setup_status"] = "OK"
        result["ndim"] = int(getattr(mod, "ndim"))
        result["observables"] = list(getattr(mod, "observables", []))
        result["n_priors"] = len(getattr(mod, "prior", {}))
        result["n_observables"] = len(getattr(mod, "observables", []))
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "setup", exc)
        result["verdict"] = "D91_BLOCKED_SETUP_FAILURE"
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=str) + "\n", encoding="utf-8")
        return

    result["loaded_rows"] = int(getattr(loaded, "shape", [0])[0]) if getattr(loaded, "shape", None) else 0
    result["dimension_gate_pass"] = result["ndim"] == EXPECTED_NDIM and result["n_priors"] == EXPECTED_NDIM
    result["observable_gate_pass"] = result["observables"] == EXPECTED_OBSERVABLES

    prior_names_list = prior_names(mod)
    result["prior_names"] = prior_names_list

    try:
        vector, projection_rows, projection_complete, projection_missing = mode_projection(mod, prior_names_list)
        write_tsv(SUMMARY_TSV, projection_rows, ["prior_index", "pydsge_prior_name", "dynare_mode_value", "projection_status"])
        result["projected_mode_complete"] = projection_complete
        result["projected_mode_missing"] = projection_missing
        if projection_complete:
            result["projected_mode_logprob"] = float(mod.lprob(vector, linear=True, verbose=False, lprob_seed="set"))
            result["projected_mode_finite"] = bool(math.isfinite(result["projected_mode_logprob"]))
        else:
            result["projected_mode_logprob"] = math.nan
            result["projected_mode_finite"] = False
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "mode_projection", exc)
        result["verdict"] = "D91_BLOCKED_MODE_PROJECTION_FAILURE"
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=str) + "\n", encoding="utf-8")
        return

    try:
        finite_starts, rejected_rows, attempted = finite_start_collection(mod, TARGET_FINITE_STARTS)
        result["finite_start_attempted"] = attempted
        result["finite_start_count"] = int(len(finite_starts))
        result["finite_start_gate_pass"] = len(finite_starts) >= TARGET_FINITE_STARTS
        write_tsv(
            PROBE_TSV,
            rejected_rows,
            ["attempt_index", "finite", "log_prob", "status", "error", "start_min", "start_max", "start_mean", "start_std", "start_abs_max"],
        )
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "finite_starts", exc)
        result["verdict"] = "D91_BLOCKED_FINITE_START_COLLECTION_FAILURE"
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=str) + "\n", encoding="utf-8")
        return

    if not (result["dimension_gate_pass"] and result["observable_gate_pass"] and result["projected_mode_finite"] and result["finite_start_gate_pass"]):
        result["verdict"] = "D91_AUTHOR_STYLE_PYDSGE_DIME_BLOCKED_WITH_EXACT_ENV_OR_RUNTIME_BLOCKER"
        result["blocked_reason"] = {
            "dimension_gate_pass": result["dimension_gate_pass"],
            "observable_gate_pass": result["observable_gate_pass"],
            "projected_mode_finite": result["projected_mode_finite"],
            "finite_start_gate_pass": result["finite_start_gate_pass"],
        }
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=str) + "\n", encoding="utf-8")
        return

    try:
        # Keep the author-style sampler bounded and mechanics-first.
        backend_path = RUN / "output" / "d91_author_sampler_probe.h5"
        backend_path.parent.mkdir(parents=True, exist_ok=True)
        if backend_path.exists():
            backend_path.unlink()
        moves = ew.DIMEMove(aimh_prob=0.1, live_dangerously=True)
        mod.path = str(RUN / "output")
        mod.name = "d91_author_sampler_probe"
        mod.description = "D91 bounded author-style DIME mechanics probe"
        mod.mcmc(
            finite_starts,
            moves=moves,
            nsteps=TARGET_DIME_STEPS,
            tune=1,
            backend=str(backend_path),
            update_freq=False,
            verbose=False,
            debug=False,
            skip_initial_state_check=True,
        )
        result["dime_status"] = "OK"
        result["backend_path"] = str(backend_path)
        result["hdf_summary"] = read_hdf_summary(backend_path)
        write_tsv(
            HDF_SUMMARY_TSV,
            [result["hdf_summary"]],
            [
                "backend_exists",
                "backend_size_bytes",
                "backend_chain_shape",
                "backend_log_prob_shape",
                "backend_log_prob_finite_count",
                "backend_log_prob_total_count",
                "backend_log_prob_all_finite",
                "accepted_moves",
                "accepted_shape",
            ],
        )
        result["watched_summary"] = {
            "projection_complete": result["projected_mode_complete"],
            "finite_start_count": result["finite_start_count"],
        }
        result["verdict"] = "D91_AUTHOR_STYLE_PYDSGE_DIME_MECHANICS_READY_FOR_BOUNDED_PROTOCOL"
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "dime_probe", exc)
        result["verdict"] = "D91_AUTHOR_STYLE_PYDSGE_DIME_BLOCKED_WITH_EXACT_ENV_OR_RUNTIME_BLOCKER"

    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=str) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
