#!/usr/bin/env python3
"""D296 active-lambda same-surface synthetic validation preflight.

This is a bounded generated-data likelihood parity check. It uses package-local
copies of the D285 active-lambda pydsge/Dynare objects and does not claim
posterior recovery or final BGS replication.
"""

from __future__ import annotations

import argparse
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


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"
NODE_DIR = PKG / "node_cards"

D248_SCRIPT = BASE / "bgs_d248_paper_shadow_zero_shock_synthetic_known_truth_preflight_2026_06_30/run/d248_paper_shadow_zero_shock_synthetic_preflight.py"
D285 = BASE / "bgs_d285_active_lambda_multipoint_pydsge_dynare_bridge_2026_07_01"
D285_YAML = D285 / "local_inputs/bgs_rnk_exo_l68a_d279_paper_shadow_active_lambda.yaml"
D285_DATA = D285 / "local_inputs/BGS_est_data_d279_b16.csv"
D285_MODE = D285 / "local_inputs/d279_paper_shadow_active_lambda_mode.mat"
D285_MOD = D285 / "local_inputs/d279_paper_shadow_active_lambda_runtime.mod"
D285_PACKAGE = D285 / "local_inputs/+d279_paper_shadow_active_lambda_runtime"
D285_RESULT = D285 / "run/d285_active_lambda_multipoint_bridge_result.json"
D295_PROTOCOL = BASE / "bgs_d295_selected_surface_validation_transfer_audit_2026_07_02/d295_active_lambda_validation_next_protocol.md"

PLAN = ROOT / "docs/plans/bgs_d296_active_lambda_same_surface_synthetic_validation_plan_2026_07_02.md"
RESULT_JSON = RUN / "d296_active_lambda_same_surface_synthetic_validation_result.json"
MANIFEST_JSON = RUN / "d296_run_manifest.json"
ORDER_TSV = RUN / "d296_parameter_order.tsv"
PATH_TSV = RUN / "d296_synthetic_path_summary.tsv"
SHOCK_TSV = RUN / "d296_shock_sigma_mapping_and_draws.tsv"
OBS_TSV = RUN / "d296_observable_summary.tsv"
R_TSV = RUN / "d296_measurement_covariance_contract.tsv"
PYDSGE_TSV = RUN / "d296_pydsge_synthetic_accounting.tsv"
DYNA_TSV = RUN / "d296_dynare_synthetic_replay.tsv"
SUMMARY_TSV = RUN / "d296_synthetic_parity_summary.tsv"

LOCAL_YAML = LOCAL / "bgs_rnk_exo_l68a_d296_active_lambda_copy.yaml"
LOCAL_DATA = LOCAL / "BGS_est_data_d296_active_lambda.csv"
LOCAL_MODE = LOCAL / "d296_active_lambda_true_mode.mat"
LOCAL_MOD = LOCAL / "d296_active_lambda_runtime_source.mod"

PHASE_RESULT = PKG / "d296_phase_result.md"
GAP_LEDGER = PKG / "d296_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d296.md"
NODE_CARD = NODE_DIR / "d296_node_001_active_lambda_synthetic_validation.md"

EXPECTED_NDIM = 46
PARITY_TOL = 1.0
ZERO_LABEL = "d296z0"
NONZERO_SEEDS = [29601, 29602]
SHOCK_SCALE_LADDER = [0.15, 0.10, 0.05, 0.02, 0.01]


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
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


def json_default(obj: Any) -> Any:
    if isinstance(obj, np.integer):
        return int(obj)
    if isinstance(obj, np.floating):
        return float(obj)
    if isinstance(obj, np.bool_):
        return bool(obj)
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    if isinstance(obj, Path):
        return rel(obj)
    return str(obj)


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def git_commit() -> str:
    proc = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=str(ROOT),
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    return proc.stdout.strip() or "UNKNOWN"


def run_logged(cmd: list[str], label: str, timeout_seconds: int, cwd: Path) -> tuple[int, float]:
    LOGS.mkdir(parents=True, exist_ok=True)
    started = time.time()
    try:
        proc = subprocess.run(cmd, cwd=str(cwd), capture_output=True, text=True, timeout=timeout_seconds, check=False)
        (LOGS / f"{label}_stdout.log").write_text(proc.stdout, encoding="utf-8")
        (LOGS / f"{label}_stderr.log").write_text(proc.stderr, encoding="utf-8")
        return proc.returncode, time.time() - started
    except subprocess.TimeoutExpired as exc:
        stdout = exc.stdout.decode() if isinstance(exc.stdout, bytes) else (exc.stdout or "")
        stderr = exc.stderr.decode() if isinstance(exc.stderr, bytes) else (exc.stderr or "")
        (LOGS / f"{label}_stdout.log").write_text(stdout, encoding="utf-8")
        (LOGS / f"{label}_stderr.log").write_text(stderr + "\nTIMEOUT_EXPIRED\n", encoding="utf-8")
        return 124, time.time() - started


def copy_inputs() -> None:
    LOCAL.mkdir(parents=True, exist_ok=True)
    shutil.copy2(D285_YAML, LOCAL_YAML)
    shutil.copy2(D285_DATA, LOCAL_DATA)
    shutil.copy2(D285_MODE, LOCAL_MODE)
    shutil.copy2(D285_MOD, LOCAL_MOD)
    target = LOCAL / D285_PACKAGE.name
    if target.exists():
        shutil.rmtree(target)
    shutil.copytree(D285_PACKAGE, target)


def setup_active_lambda_model() -> tuple[Any, Any, list[str], np.ndarray, Any]:
    d248 = load_module(D248_SCRIPT, "d296_d248")
    d248.SYNTH_YAML = LOCAL_YAML
    d248.SYNTH_MODE = LOCAL_MODE
    d248.D246_DATA = LOCAL_DATA
    d248.RUN = RUN
    d248.LOCAL = LOCAL
    d248.LOGS = LOGS
    mod, loaded, names, raw_mode, d139a = d248.setup_d246_model()
    mod.prep_estim(N=350, seed=0, verbose=False, linear=True)
    set_fixed_R_from_dynare(mod, LOCAL_MOD.read_text(encoding="utf-8"), names_for_source=rel(LOCAL_MOD))
    return mod, loaded, names, np.asarray(raw_mode, dtype=float), d139a


def dynare_estimated_entries(text: str) -> list[tuple[str, str]]:
    shock_map = {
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
    match = re.search(r"estimated_params\s*;(.*?)end\s*;", text, re.S)
    if not match:
        return []
    rows: list[tuple[str, str]] = []
    for raw in match.group(1).splitlines():
        line = raw.strip()
        if not line or line.startswith("//"):
            continue
        line = line.rstrip(";")
        parts = [part.strip() for part in line.split(",")]
        if len(parts) < 7:
            continue
        first = parts[0].split(None, 1)
        if first[0] == "stderr" and len(first) == 2:
            dynare_name = first[1]
            rows.append((dynare_name, shock_map.get(dynare_name, dynare_name)))
        else:
            rows.append((parts[0], parts[0]))
    return rows


def write_order_table(entries: list[tuple[str, str]], names: list[str]) -> None:
    rows: list[dict[str, Any]] = []
    name_set = set(names)
    for idx, (dynare_name, pydsge_name) in enumerate(entries):
        rows.append(
            {
                "dynare_index": idx,
                "dynare_name": dynare_name,
                "pydsge_name": pydsge_name,
                "pydsge_index": names.index(pydsge_name) if pydsge_name in name_set else "MISSING",
                "status": "resolved" if pydsge_name in name_set else "missing",
            }
        )
    write_tsv(ORDER_TSV, rows, ["dynare_index", "dynare_name", "pydsge_name", "pydsge_index", "status"])


def measurement_stderr(mod_text: str, observables: list[str]) -> dict[str, float]:
    out: dict[str, float] = {}
    for match in re.finditer(r"var\s+([A-Za-z0-9_]+)\s*;\s*\n\s*stderr\s+([-+0-9.eE]+)\s*;", mod_text):
        name, value = match.group(1), float(match.group(2))
        if name in observables:
            out[name] = value
    missing = sorted(set(observables) - set(out))
    if missing:
        raise RuntimeError(f"missing Dynare measurement stderr entries: {missing}")
    return out


def set_fixed_R_from_dynare(mod: Any, mod_text: str, names_for_source: str) -> list[dict[str, Any]]:
    observables = list(mod.observables)
    stderr = measurement_stderr(mod_text, observables)
    default_R = np.asarray(mod.filter.R.copy(), dtype=float)
    fixed_R = np.diag([stderr[obs] ** 2 for obs in observables])
    mod.filter.R = fixed_R
    rows: list[dict[str, Any]] = []
    for idx, obs in enumerate(observables):
        rows.append(
            {
                "observable": obs,
                "default_R_diag": float(default_R[idx, idx]),
                "fixed_R_diag": float(fixed_R[idx, idx]),
                "dynare_stderr": stderr[obs],
                "source": names_for_source,
            }
        )
    return rows


def parse_initial_value(*paths: Path) -> float:
    chunks: list[str] = []
    for path in paths:
        if path.exists():
            chunks.append(path.read_text(encoding="utf-8", errors="replace"))
    text = "\n".join(chunks)
    match = re.search(r"Initial value of the log posterior \(or likelihood\):\s*([-+0-9.eE]+)", text)
    return float(match.group(1)) if match else math.nan


def parse_key_values(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    if not path.exists():
        return values
    pattern = re.compile(r"^D296_([A-Z0-9_]+)=(.*)$")
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        match = pattern.match(line.strip())
        if match:
            values[match.group(1)] = match.group(2).strip()
    return values


def as_float(value: str | None) -> float:
    if value is None:
        return math.nan
    try:
        return float(value)
    except ValueError:
        return math.nan


def patch_dynare_mod(source: str, label: str, data_stem: str, mode_stem: str, nobs: int) -> str:
    text = source
    text = re.sub(r"datafile\s*=\s*'[^']+'", f"datafile='{data_stem}'", text)
    text = re.sub(r"mode_file\s*=\s*'[^']+'", f"mode_file='{mode_stem}'", text)
    text = re.sub(r"first_obs\s*=\s*[^,\)]+", "first_obs=2", text)
    text = re.sub(r"nobs\s*=\s*[^,\)]+", f"nobs={nobs}", text)
    text = re.sub(r"mh_replic\s*=\s*[^,\)]+", "mh_replic=0", text)
    text = re.sub(r"mode_compute\s*=\s*[^,\)]+", "mode_compute=0", text)
    text = re.sub(r"cova_compute\s*=\s*[^,\)]+", "cova_compute=0", text)
    return (
        f"// D296 active-lambda synthetic replay: {label}.\n"
        "// Package-local bounded no-MCMC generated-data objective replay.\n"
        "// Nonclaims: no posterior recovery, no OBC validation, no final BGS truth.\n"
        + text
    )


def make_init_only_script(label: str) -> Path:
    driver = LOCAL / f"+{label}" / "driver.m"
    text = driver.read_text(encoding="utf-8", errors="replace")
    marker = "oo_recursive_=dynare_estimation(var_list_);"
    if marker not in text:
        raise RuntimeError(f"generated Dynare driver marker not found for {label}")
    prefix = text.split(marker)[0]
    script = LOCAL / f"{label}_init_only.m"
    script.write_text(
        prefix
        + "\n".join(
            [
                f"disp('D296_INIT_ONLY_READY_{label}');",
                f"save('-mat', '{label}_init_workspace.mat', 'M_', 'options_', 'oo_', 'estim_params_', 'bayestopt_', 'var_list_');",
                "",
            ]
        ),
        encoding="utf-8",
    )
    return script


def make_lower_level_script(label: str, init_script: Path) -> Path:
    script = LOCAL / f"{label}_lower_level_objective_driver.m"
    script.write_text(
        f"""
setenv('XDG_RUNTIME_DIR','/tmp/d296-{label}-lower-level');
addpath('/usr/lib/dynare/matlab');
dynare_config();
warning('off', 'Octave:shadowed-function');
try
  run('{init_script.name}');
  global M_ options_ oo_ estim_params_ bayestopt_ dataset_ dataset_info
  if ~exist('var_list_', 'var')
    var_list_ = {{}};
  end
  M_.dname = 'd296_{label}_lower_level';
  if ~exist([M_.dname filesep 'Output'], 'dir')
    if ~exist(M_.dname, 'dir')
      mkdir(M_.dname);
    end
    mkdir(M_.dname, 'Output');
  end
  if options_.occbin.likelihood.status && options_.occbin.likelihood.inversion_filter
    objective_function = str2func('occbin.IVF_posterior');
  else
    objective_function = str2func('dsge_likelihood');
  end
  [dataset_, dataset_info, xparam1, hh, M_, options_, oo_, estim_params_, bayestopt_, bounds] = dynare_estimation_init(var_list_, M_.dname, [], M_, options_, oo_, estim_params_, bayestopt_);
  M_.sigma_e_is_diagonal = true;
  if estim_params_.ncx || any(nnz(tril(M_.Correlation_matrix,-1))) || isfield(estim_params_, 'calibrated_covariances')
    M_.sigma_e_is_diagonal = false;
  end
  M_ = set_all_parameters(xparam1, estim_params_, M_);
  oo_ = initial_estimation_checks(objective_function, xparam1, dataset_, dataset_info, M_, estim_params_, options_, bayestopt_, bounds, oo_);
  [fval, info] = feval(objective_function, xparam1, dataset_, dataset_info, options_, M_, estim_params_, bayestopt_, bounds, oo_);
  direct_logpost = -fval;
  prior_logdensity = evaluate_prior(xparam1, M_, estim_params_, oo_, options_, bayestopt_);
  direct_likelihood = direct_logpost - prior_logdensity;
  fprintf('D296_LABEL={label}\\n');
  fprintf('D296_LOWER_INIT_OK=1\\n');
  fprintf('D296_XPARAM_LEN=%d\\n', length(xparam1));
  fprintf('D296_INFO0=%g\\n', info(1));
  fprintf('D296_DIRECT_FVAL=%.15g\\n', fval);
  fprintf('D296_DIRECT_LOGPOST=%.15g\\n', direct_logpost);
  fprintf('D296_PRIOR_LOGDENSITY=%.15g\\n', prior_logdensity);
  fprintf('D296_DIRECT_LOGLIK=%.15g\\n', direct_likelihood);
  save('-mat', 'd296_{label}_lower_level_workspace.mat', 'M_', 'options_', 'oo_', 'estim_params_', 'bayestopt_', 'dataset_', 'dataset_info', 'xparam1', 'bounds', 'fval', 'info', 'direct_logpost', 'prior_logdensity', 'direct_likelihood');
catch err
  fprintf('D296_LABEL={label}\\n');
  fprintf('D296_LOWER_INIT_OK=0\\n');
  fprintf('D296_ERROR=%s\\n', err.message);
  exit(17);
end
disp('D296_AFTER_LOWER_LEVEL_MARKER');
""".lstrip(),
        encoding="utf-8",
    )
    return script


def dynare_prior_probe(label: str, mode_path: Path) -> dict[str, Any]:
    prior_def = LOCAL / label / "prior" / "definition.mat"
    if not prior_def.exists():
        return {"prior_definition_exists": False, "dynare_prior_logdensity": math.nan, "dynare_prior_status": "MISSING"}
    code = (
        "addpath('/usr/lib/dynare/matlab'); "
        f"r=load('{prior_def}'); b=r.bayestopt_; "
        f"m=load('{mode_path}'); "
        "[lp,dl,d2,info]=priordens(m.xparam1(:),b.pshape(:),b.p6(:),b.p7(:),b.p3(:),b.p4(:)); "
        "fprintf('D296_PRIOR_DIM %d\\n', length(b.pshape(:))); "
        "fprintf('D296_PRIOR_LOGDENSITY %.15g\\n', lp); "
        "fprintf('D296_PRIOR_INFO %.15g\\n', info);"
    )
    rc, seconds = run_logged(["timeout", "120", "octave", "--no-gui", "--quiet", "--eval", code], f"{label}_prior_probe", 150, ROOT)
    stdout = (LOGS / f"{label}_prior_probe_stdout.log").read_text(encoding="utf-8", errors="replace")
    dim: int | float = math.nan
    lp = math.nan
    info = math.nan
    for line in stdout.splitlines():
        if line.startswith("D296_PRIOR_DIM"):
            dim = int(line.split()[-1])
        elif line.startswith("D296_PRIOR_LOGDENSITY"):
            lp = float(line.split()[-1])
        elif line.startswith("D296_PRIOR_INFO"):
            info = float(line.split()[-1])
    status = "OK" if rc == 0 and dim == EXPECTED_NDIM and math.isfinite(lp) else "FAILED"
    return {
        "prior_definition_exists": True,
        "dynare_prior_returncode": rc,
        "dynare_prior_seconds": round(seconds, 3),
        "dynare_prior_dim": dim,
        "dynare_prior_logdensity": lp,
        "dynare_prior_info": info,
        "dynare_prior_status": status,
    }


def run_dynare(label: str, mod_path: Path, pydsge_llike: float) -> dict[str, Any]:
    parser_rc, parser_seconds = run_logged(
        ["/usr/bin/dynare-preprocessor", mod_path.name, "onlyjson", "json=parse", "notime"],
        f"{label}_parser",
        90,
        LOCAL,
    )
    dynare_rc: int | str = "SKIPPED"
    dynare_seconds: float | str = "SKIPPED"
    lower_rc: int | str = "SKIPPED"
    lower_seconds: float | str = "SKIPPED"
    initial = math.nan
    if parser_rc == 0:
        dynare_rc, dynare_seconds = run_logged(
            [
                "octave",
                "--no-gui",
                "--quiet",
                "--eval",
                (
                    f"setenv('XDG_RUNTIME_DIR','/tmp/d296-{label}'); "
                    "addpath('/usr/lib/dynare/matlab'); "
                    f"dynare {mod_path.name} noclearall nograph nointeractive"
                ),
            ],
            f"{label}_dynare",
            600,
            LOCAL,
        )
        initial = parse_initial_value(LOCAL / f"{label}.log", LOGS / f"{label}_dynare_stdout.log", LOGS / f"{label}_dynare_stderr.log")
        if (LOCAL / f"+{label}" / "driver.m").exists():
            init_script = make_init_only_script(label)
            lower_script = make_lower_level_script(label, init_script)
            lower_rc, lower_seconds = run_logged(["octave", "--no-gui", "--quiet", lower_script.name], f"{label}_lower_level", 900, LOCAL)
            lower_values = parse_key_values(LOGS / f"{label}_lower_level_stdout.log")
        else:
            lower_values = {}
    else:
        lower_values = {}
    row: dict[str, Any] = {
        "label": label,
        "parser_returncode": parser_rc,
        "parser_seconds": round(parser_seconds, 3),
        "dynare_returncode": dynare_rc,
        "dynare_seconds": round(dynare_seconds, 3) if isinstance(dynare_seconds, float) else dynare_seconds,
        "dynare_initial_log_posterior_or_likelihood": initial,
        "lower_level_returncode": lower_rc,
        "lower_level_seconds": round(lower_seconds, 3) if isinstance(lower_seconds, float) else lower_seconds,
        "lower_level_init_ok": lower_values.get("LOWER_INIT_OK", "missing"),
        "lower_level_xparam_len": lower_values.get("XPARAM_LEN", ""),
        "lower_level_info0": as_float(lower_values.get("INFO0")),
        "lower_level_direct_logpost": as_float(lower_values.get("DIRECT_LOGPOST")),
        "lower_level_prior_logdensity": as_float(lower_values.get("PRIOR_LOGDENSITY")),
        "lower_level_direct_loglik": as_float(lower_values.get("DIRECT_LOGLIK")),
    }
    row.update(dynare_prior_probe(label, LOCAL_MODE))
    dyn_llike = float(row["lower_level_direct_loglik"])
    residual = pydsge_llike - dyn_llike if math.isfinite(dyn_llike) else math.nan
    row.update(
        {
            "dynare_implied_likelihood": dyn_llike,
            "pydsge_llike": pydsge_llike,
            "pydsge_minus_dynare_likelihood": residual,
            "abs_likelihood_residual": abs(residual) if math.isfinite(residual) else math.nan,
            "stdout_log": rel(LOGS / f"{label}_dynare_stdout.log"),
            "stderr_log": rel(LOGS / f"{label}_dynare_stderr.log"),
            "lower_level_stdout_log": rel(LOGS / f"{label}_lower_level_stdout.log"),
            "lower_level_stderr_log": rel(LOGS / f"{label}_lower_level_stderr.log"),
        }
    )
    return row


def sigma_mapping(mod: Any, raw_mode: np.ndarray, names: list[str], d139a: Any) -> tuple[np.ndarray, list[dict[str, Any]]]:
    sigma_values: list[float] = []
    rows: list[dict[str, Any]] = []
    for shock in list(getattr(mod, "shocks", [])):
        sigma_name = d139a.SHOCK_NAME_MAP.get(shock)
        if sigma_name is None or sigma_name not in names:
            raise RuntimeError(f"unresolved shock sigma mapping for {shock}")
        sigma = float(raw_mode[names.index(sigma_name)])
        if not np.isfinite(sigma) or sigma <= 0:
            raise RuntimeError(f"invalid sigma {sigma} for {shock}->{sigma_name}")
        sigma_values.append(sigma)
        rows.append({"shock": shock, "sigma_parameter": sigma_name, "sigma_value": sigma})
    return np.asarray(sigma_values, dtype=float), rows


def simulate_path(
    mod: Any,
    raw_mode: np.ndarray,
    shock_sigma: np.ndarray,
    nobs: int,
    label: str,
    seed: int | str,
    scale: float,
) -> dict[str, Any]:
    neps = len(getattr(mod, "shocks", []))
    state_dim = len(getattr(mod, "vv", []))
    if scale == 0:
        resid = np.zeros((1, nobs - 1, neps), dtype=float)
    else:
        rng = np.random.default_rng(int(seed))
        resid = rng.normal(loc=0.0, scale=scale, size=(1, nobs - 1, neps)) * shock_sigma.reshape(1, 1, neps)
    source = {
        "pars": np.asarray(raw_mode, dtype=float).reshape(1, -1),
        "resid": resid,
        "init": np.zeros((1, state_dim), dtype=float),
    }
    sim, lk, flags = mod.simulate(source=source, verbose=False, debug=True)
    sim_arr = np.asarray(sim, dtype=float)
    obs_arr = np.asarray(mod.obs(sim_arr, pars=source["pars"]), dtype=float)
    flags_arr = np.asarray(flags)
    return {
        "label": label,
        "seed": seed,
        "selected_scale": scale,
        "resid": resid,
        "sim": sim_arr,
        "obs": obs_arr,
        "lk": np.asarray(lk),
        "flags": flags_arr,
        "simulate_all_finite": bool(np.isfinite(sim_arr).all() and np.isfinite(obs_arr).all()),
        "simulate_flags_any": bool(flags_arr.any()),
        "nonzero": bool(np.max(np.abs(resid)) > 0.0),
        "max_abs_resid": float(np.max(np.abs(resid))) if resid.size else 0.0,
        "max_abs_obs": float(np.nanmax(np.abs(obs_arr))) if obs_arr.size else math.nan,
        "state_dim": state_dim,
        "neps": neps,
    }


def write_synthetic_csv(path: Path, obs_arr: np.ndarray, observables: list[str], nobs: int) -> None:
    dynare_csv_obs = np.vstack([obs_arr[0, :1, :], obs_arr[0]])
    synth_dates = pd.period_range("1973Q1", periods=nobs + 1, freq="Q").astype(str)
    synth_df = pd.DataFrame(dynare_csv_obs, columns=observables)
    synth_df.insert(0, "date", synth_dates)
    synth_df.to_csv(path, index=False)


def pydsge_eval_synthetic(mod: Any, raw_mode: np.ndarray, obs_arr: np.ndarray, observables: list[str], nobs: int, mod_text: str) -> dict[str, Any]:
    synthetic_data = pd.DataFrame(obs_arr[0], columns=observables)
    synthetic_data.index = mod.data.index[:nobs]
    loaded_synth = mod.load_data(synthetic_data, start=str(synthetic_data.index[0].date()), end=str(synthetic_data.index[-1].date()))
    mod.prep_estim(N=350, seed=0, verbose=False, linear=True)
    set_fixed_R_from_dynare(mod, mod_text, names_for_source=rel(LOCAL_MOD))
    lprior = float(mod.lprior(raw_mode))
    llike = float(mod.llike(raw_mode, mod.par_fix.copy(), True, False, mod.fdict["seed"]))
    lprob = float(mod.lprob(raw_mode, linear=True, verbose=False, lprob_seed="set"))
    return {
        "loaded_rows": int(getattr(loaded_synth, "shape", [0])[0]),
        "pydsge_lprior": lprior,
        "pydsge_llike": llike,
        "pydsge_raw_lprob": lprob,
        "pydsge_components_all_finite": bool(np.isfinite([lprior, llike, lprob]).all()),
    }


def write_markdown(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    interpretation = result.get("interpretation", "")
    worst = result.get("worst_abs_likelihood_residual", math.nan)
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D296 Phase Result: Active-Lambda Same-Surface Synthetic Validation",
                "",
                "Date: 2026-07-02",
                "",
                f"Verdict: `{verdict}`",
                "",
                interpretation,
                "",
                f"Worst absolute pydsge-Dynare likelihood residual: `{worst}`.",
                "",
                "Nonclaims: no posterior recovery, no publication-grade convergence, no exact OBC validation, no structural QE/CBL effect-size validation, no final full-BGS model recovery, and no paper-error claim.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "\n".join(
            [
                "# D296 Gap Ledger Update",
                "",
                f"Verdict: `{verdict}`.",
                "",
                result.get("gap_ledger_text", ""),
                "",
                f"Next frontier: `{result.get('next_frontier', 'UNKNOWN')}`.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior-PI Readout: D296",
                "",
                interpretation,
                "",
                f"Verdict: `{verdict}`.",
                f"Worst residual: `{worst}`.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "\n".join(
            [
                "# D296 Node 001: Active-Lambda Same-Surface Synthetic Validation",
                "",
                "Question: can the live active-lambda paper-shadow surface generate synthetic data and preserve same-object pydsge--Dynare likelihood parity?",
                "",
                f"Verdict: `{verdict}`.",
                "",
                f"Evidence: `{rel(RESULT_JSON)}`.",
                "",
            ]
        ),
        encoding="utf-8",
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-nonzero-seeds", type=int, default=2)
    args = parser.parse_args()

    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))
    os.environ.setdefault("XDG_CACHE_HOME", str(RUN / "xdg_cache"))
    for key in ["MPLCONFIGDIR", "NUMBA_CACHE_DIR", "XDG_CACHE_HOME"]:
        Path(os.environ[key]).mkdir(parents=True, exist_ok=True)
    for path in [RUN, LOCAL, LOGS, NODE_DIR]:
        path.mkdir(parents=True, exist_ok=True)

    result: dict[str, Any] = {
        "phase": "D296",
        "objective": "active-lambda same-surface generated-data likelihood parity",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "shock_scale_ladder": SHOCK_SCALE_LADDER,
        "parity_tolerance_log_units": PARITY_TOL,
        "runtime": vars(args),
        "nonclaims": [
            "no_posterior_recovery",
            "no_publication_grade_convergence",
            "no_exact_obc_validation",
            "no_structural_qe_cbl_effect_size_validation",
            "no_final_full_bgs_model_recovery",
            "no_paper_error_claim",
        ],
    }
    exit_code = 1
    try:
        required = [PLAN, D248_SCRIPT, D285_YAML, D285_DATA, D285_MODE, D285_MOD, D285_PACKAGE, D285_RESULT, D295_PROTOCOL]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            raise RuntimeError(f"missing required inputs: {missing}")

        d285 = json.loads(D285_RESULT.read_text(encoding="utf-8"))
        if d285.get("verdict") != "D285_ACTIVE_LAMBDA_MULTIPOINT_PYDSGE_DYNARE_BRIDGE_PASS":
            raise RuntimeError(f"D285 bridge is not passed: {d285.get('verdict')}")

        copy_inputs()
        mod_text = LOCAL_MOD.read_text(encoding="utf-8")
        mod, loaded, names, raw_mode, d139a = setup_active_lambda_model()
        observables = list(mod.observables)
        nobs = int(getattr(loaded, "shape", [186])[0])
        entries = dynare_estimated_entries(mod_text)
        write_order_table(entries, names)
        unresolved = [entry for entry in entries if entry[1] not in set(names)]
        if len(names) != EXPECTED_NDIM or len(raw_mode) != EXPECTED_NDIM or len(entries) != EXPECTED_NDIM or unresolved or "lamb_cbl" not in names:
            raise RuntimeError(
                f"active-lambda setup failed: names={len(names)} raw={len(raw_mode)} entries={len(entries)} "
                f"unresolved={unresolved[:5]} lamb_cbl={'lamb_cbl' in names}"
            )

        r_rows = set_fixed_R_from_dynare(mod, mod_text, names_for_source=rel(LOCAL_MOD))
        write_tsv(R_TSV, r_rows, ["observable", "default_R_diag", "fixed_R_diag", "dynare_stderr", "source"])
        shock_sigma, mapping_rows = sigma_mapping(mod, raw_mode, names, d139a)

        path_rows: list[dict[str, Any]] = []
        shock_rows: list[dict[str, Any]] = []
        obs_rows: list[dict[str, Any]] = []
        pydsge_rows: list[dict[str, Any]] = []
        dynare_rows: list[dict[str, Any]] = []
        summary_rows: list[dict[str, Any]] = []
        hashes: dict[str, str] = {
            "d285_yaml_sha256": sha256(D285_YAML),
            "d285_data_sha256": sha256(D285_DATA),
            "d285_mode_sha256": sha256(D285_MODE),
            "d285_mod_sha256": sha256(D285_MOD),
        }

        accepted_paths: list[dict[str, Any]] = []
        zero = simulate_path(mod, raw_mode, shock_sigma, nobs, ZERO_LABEL, "zero", 0.0)
        accepted_paths.append(zero)
        path_rows.append(
            {
                "label": ZERO_LABEL,
                "seed": "zero",
                "scale": 0.0,
                "status": "ACCEPT_ZERO_SHOCK" if zero["simulate_all_finite"] and not zero["simulate_flags_any"] else "REJECT_ZERO_SHOCK",
                "simulate_all_finite": zero["simulate_all_finite"],
                "simulate_flags_any": zero["simulate_flags_any"],
                "nonzero": zero["nonzero"],
                "max_abs_resid": zero["max_abs_resid"],
                "max_abs_obs": zero["max_abs_obs"],
            }
        )

        for seed_index, seed in enumerate(NONZERO_SEEDS[: max(0, args.max_nonzero_seeds)], start=1):
            chosen: dict[str, Any] | None = None
            for scale in SHOCK_SCALE_LADDER:
                label = f"d296s{seed_index}"
                try:
                    candidate = simulate_path(mod, raw_mode, shock_sigma, nobs, label, seed, scale)
                    status = "ACCEPT_FINITE_NONZERO" if candidate["simulate_all_finite"] and not candidate["simulate_flags_any"] and candidate["nonzero"] else "REJECT_NONFINITE_OR_FLAGGED"
                except Exception as exc:  # noqa: BLE001
                    candidate = {
                        "label": label,
                        "seed": seed,
                        "selected_scale": scale,
                        "simulate_all_finite": False,
                        "simulate_flags_any": "UNKNOWN",
                        "nonzero": "UNKNOWN",
                        "max_abs_resid": math.nan,
                        "max_abs_obs": math.nan,
                        "error_type": type(exc).__name__,
                        "error": str(exc),
                    }
                    status = "REJECT_EXCEPTION"
                path_rows.append(
                    {
                        "label": label,
                        "seed": seed,
                        "scale": scale,
                        "status": status,
                        "simulate_all_finite": candidate.get("simulate_all_finite", False),
                        "simulate_flags_any": candidate.get("simulate_flags_any", "UNKNOWN"),
                        "nonzero": candidate.get("nonzero", "UNKNOWN"),
                        "max_abs_resid": candidate.get("max_abs_resid", math.nan),
                        "max_abs_obs": candidate.get("max_abs_obs", math.nan),
                        "error_type": candidate.get("error_type", ""),
                        "error": candidate.get("error", ""),
                    }
                )
                if status == "ACCEPT_FINITE_NONZERO":
                    chosen = candidate
                    break
            if chosen is not None:
                accepted_paths.append(chosen)

        write_tsv(
            PATH_TSV,
            path_rows,
            ["label", "seed", "scale", "status", "simulate_all_finite", "simulate_flags_any", "nonzero", "max_abs_resid", "max_abs_obs", "error_type", "error"],
        )

        if len(accepted_paths) < 1 + min(args.max_nonzero_seeds, len(NONZERO_SEEDS)):
            raise RuntimeError(f"accepted only {len(accepted_paths)} synthetic paths; path attempts in {rel(PATH_TSV)}")

        for path in accepted_paths:
            label = str(path["label"])
            selected_scale = float(path["selected_scale"])
            seed = path["seed"]
            synth_csv = LOCAL / f"{label}_synthetic.csv"
            synth_mod = LOCAL / f"{label}.mod"
            write_synthetic_csv(synth_csv, path["obs"], observables, nobs)
            hashes[f"{label}_synthetic_csv_sha256"] = sha256(synth_csv)
            for mapping in mapping_rows:
                shock_idx = list(getattr(mod, "shocks", [])).index(mapping["shock"])
                draws = path["resid"][0, :, shock_idx]
                shock_rows.append(
                    {
                        "label": label,
                        "seed": seed,
                        "selected_scale": selected_scale,
                        "shock": mapping["shock"],
                        "sigma_parameter": mapping["sigma_parameter"],
                        "sigma_value": mapping["sigma_value"],
                        "draw_mean": float(np.mean(draws)),
                        "draw_std": float(np.std(draws)),
                        "draw_min": float(np.min(draws)),
                        "draw_max": float(np.max(draws)),
                    }
                )
            for obs_idx, obs in enumerate(observables):
                values = path["obs"][0, :, obs_idx]
                obs_rows.append(
                    {
                        "label": label,
                        "seed": seed,
                        "selected_scale": selected_scale,
                        "observable": obs,
                        "mean": float(np.mean(values)),
                        "std": float(np.std(values)),
                        "min": float(np.min(values)),
                        "max": float(np.max(values)),
                        "all_finite": bool(np.isfinite(values).all()),
                    }
                )

            pydsge_row = {
                "label": label,
                "seed": seed,
                "selected_scale": selected_scale,
                **pydsge_eval_synthetic(mod, raw_mode, path["obs"], observables, nobs, mod_text),
                "simulate_all_finite": path["simulate_all_finite"],
                "simulate_flags_any": path["simulate_flags_any"],
            }
            pydsge_rows.append(pydsge_row)
            synth_mod.write_text(patch_dynare_mod(mod_text, label, synth_csv.stem, LOCAL_MODE.stem, nobs), encoding="utf-8")
            hashes[f"{label}_synthetic_mod_sha256"] = sha256(synth_mod)
            dynare_row = run_dynare(label, synth_mod, float(pydsge_row["pydsge_llike"]))
            dynare_row.update({"seed": seed, "selected_scale": selected_scale, "synthetic_csv": rel(synth_csv), "mod_path": rel(synth_mod)})
            dynare_rows.append(dynare_row)
            summary_rows.append(
                {
                    "label": label,
                    "seed": seed,
                    "selected_scale": selected_scale,
                    "simulate_all_finite": path["simulate_all_finite"],
                    "simulate_flags_any": path["simulate_flags_any"],
                    "pydsge_components_all_finite": pydsge_row["pydsge_components_all_finite"],
                    "dynare_prior_status": dynare_row.get("dynare_prior_status"),
                    "dynare_returncode": dynare_row.get("dynare_returncode"),
                    "lower_level_returncode": dynare_row.get("lower_level_returncode"),
                    "lower_level_init_ok": dynare_row.get("lower_level_init_ok"),
                    "lower_level_info0": dynare_row.get("lower_level_info0"),
                    "pydsge_llike": pydsge_row["pydsge_llike"],
                    "dynare_implied_likelihood": dynare_row.get("dynare_implied_likelihood"),
                    "abs_likelihood_residual": dynare_row.get("abs_likelihood_residual"),
                    "status": "EVALUATED",
                }
            )

        write_tsv(SHOCK_TSV, shock_rows, ["label", "seed", "selected_scale", "shock", "sigma_parameter", "sigma_value", "draw_mean", "draw_std", "draw_min", "draw_max"])
        write_tsv(OBS_TSV, obs_rows, ["label", "seed", "selected_scale", "observable", "mean", "std", "min", "max", "all_finite"])
        write_tsv(PYDSGE_TSV, pydsge_rows, ["label", "seed", "selected_scale", "loaded_rows", "pydsge_lprior", "pydsge_llike", "pydsge_raw_lprob", "pydsge_components_all_finite", "simulate_all_finite", "simulate_flags_any"])
        write_tsv(
            DYNA_TSV,
            dynare_rows,
            [
                "label",
                "seed",
                "selected_scale",
                "parser_returncode",
                "parser_seconds",
                "dynare_returncode",
                "dynare_seconds",
                "dynare_initial_log_posterior_or_likelihood",
                "lower_level_returncode",
                "lower_level_seconds",
                "lower_level_init_ok",
                "lower_level_xparam_len",
                "lower_level_info0",
                "lower_level_direct_logpost",
                "lower_level_prior_logdensity",
                "lower_level_direct_loglik",
                "prior_definition_exists",
                "dynare_prior_returncode",
                "dynare_prior_seconds",
                "dynare_prior_dim",
                "dynare_prior_logdensity",
                "dynare_prior_info",
                "dynare_prior_status",
                "dynare_implied_likelihood",
                "pydsge_llike",
                "pydsge_minus_dynare_likelihood",
                "abs_likelihood_residual",
                "synthetic_csv",
                "mod_path",
                "stdout_log",
                "stderr_log",
                "lower_level_stdout_log",
                "lower_level_stderr_log",
            ],
        )
        write_tsv(
            SUMMARY_TSV,
            summary_rows,
            [
                "label",
                "seed",
                "selected_scale",
                "simulate_all_finite",
                "simulate_flags_any",
                "pydsge_components_all_finite",
                "dynare_prior_status",
                "dynare_returncode",
                "lower_level_returncode",
                "lower_level_init_ok",
                "lower_level_info0",
                "pydsge_llike",
                "dynare_implied_likelihood",
                "abs_likelihood_residual",
                "status",
            ],
        )

        generation_pass = all(bool(row["simulate_all_finite"]) and not bool(row["simulate_flags_any"]) for row in summary_rows)
        pydsge_pass = all(bool(row["pydsge_components_all_finite"]) for row in summary_rows)
        dynare_pass = all(
            row["lower_level_returncode"] == 0
            and row["lower_level_init_ok"] == "1"
            and float(row["lower_level_info0"]) == 0
            and row["dynare_prior_status"] == "OK"
            and math.isfinite(float(row["dynare_implied_likelihood"]))
            for row in summary_rows
        )
        residuals = [float(row["abs_likelihood_residual"]) for row in summary_rows if math.isfinite(float(row.get("abs_likelihood_residual", math.nan)))]
        worst_residual = max(residuals) if residuals else math.nan
        parity_pass = bool(math.isfinite(worst_residual) and worst_residual <= PARITY_TOL)

        if generation_pass and pydsge_pass and dynare_pass and parity_pass:
            verdict = "D296_ACTIVE_LAMBDA_SYNTHETIC_PARITY_PASS_RECOVERY_STILL_OPEN"
            interpretation = (
                "D296 generated active-lambda zero-shock and nonzero synthetic paths and replayed them in Dynare with same-object likelihood parity. "
                "This narrows the active-lambda selected-surface validation blocker to posterior/recovery validation rather than pydsge--Dynare generated-data likelihood-object mismatch."
            )
            next_frontier = "run active-lambda recovery/profile or posterior validation ladder, or integrate D296 as selected-surface parity evidence with recovery nonclaim"
            exit_code = 0
        elif not generation_pass or not pydsge_pass:
            verdict = "D296_ACTIVE_LAMBDA_SYNTHETIC_VALIDATION_BLOCKED"
            interpretation = "D296 blocked in active-lambda synthetic generation or pydsge generated-data evaluation."
            next_frontier = "localize active-lambda synthetic simulation/evaluation failure"
            exit_code = 1
        elif not dynare_pass:
            verdict = "D296_ACTIVE_LAMBDA_SYNTHETIC_VALIDATION_BLOCKED"
            interpretation = "D296 generated and evaluated active-lambda synthetic data in pydsge, but Dynare replay or prior extraction blocked."
            next_frontier = "repair active-lambda Dynare synthetic replay/prior extraction"
            exit_code = 1
        else:
            verdict = "D296_ACTIVE_LAMBDA_SYNTHETIC_PARITY_FAIL"
            interpretation = "D296 generated active-lambda synthetic data, but pydsge--Dynare generated-data likelihood parity failed."
            next_frontier = "audit active-lambda data window, fixed-R contract, and Dynare observable constants"
            exit_code = 2

        result.update(
            {
                "verdict": verdict,
                "interpretation": interpretation,
                "nobs": nobs,
                "observables": observables,
                "active_parameter_count": len(names),
                "active_lamb_cbl_index": names.index("lamb_cbl"),
                "accepted_path_count": len(accepted_paths),
                "generation_pass": generation_pass,
                "pydsge_pass": pydsge_pass,
                "dynare_pass": dynare_pass,
                "parity_pass": parity_pass,
                "worst_abs_likelihood_residual": worst_residual,
                "summary_rows": summary_rows,
                "artifacts": {
                    "manifest": rel(MANIFEST_JSON),
                    "parameter_order": rel(ORDER_TSV),
                    "synthetic_path_summary": rel(PATH_TSV),
                    "shock_sigma_mapping": rel(SHOCK_TSV),
                    "observable_summary": rel(OBS_TSV),
                    "measurement_covariance_contract": rel(R_TSV),
                    "pydsge_accounting": rel(PYDSGE_TSV),
                    "dynare_accounting": rel(DYNA_TSV),
                    "summary": rel(SUMMARY_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "senior_pi_readout": rel(SENIOR_READOUT),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": hashes,
                "next_frontier": next_frontier,
                "gap_ledger_text": (
                    f"D296 verdict `{verdict}`. If pass holds, active-lambda now has same-surface generated-data pydsge--Dynare parity evidence; "
                    "posterior/recovery, exact OBC, effect-size, Appendix I--L, and final full-BGS gates remain separate."
                ),
            }
        )
        MANIFEST_JSON.write_text(
            json.dumps(
                {
                    "phase": "D296",
                    "git_commit": result["git_commit"],
                    "plan": rel(PLAN),
                    "d285_result": rel(D285_RESULT),
                    "d295_protocol": rel(D295_PROTOCOL),
                    "python_executable": sys.executable,
                    "python_prefix": sys.prefix,
                    "nobs": nobs,
                    "observables": observables,
                    "shock_scale_ladder": SHOCK_SCALE_LADDER,
                    "nonclaims": result["nonclaims"],
                },
                indent=2,
                sort_keys=True,
                default=json_default,
            )
            + "\n",
            encoding="utf-8",
        )
        return exit_code
    except Exception as exc:  # noqa: BLE001
        result.update(
            {
                "verdict": "D296_ACTIVE_LAMBDA_SYNTHETIC_VALIDATION_BLOCKED",
                "error_type": type(exc).__name__,
                "error": str(exc),
                "traceback_tail": traceback.format_exc().splitlines()[-60:],
                "interpretation": "D296 blocked before completing active-lambda same-surface synthetic validation.",
                "next_frontier": "repair D296 setup/runtime before interpreting selected-surface synthetic validation",
                "gap_ledger_text": "D296 blocked before narrowing the active-lambda selected-surface validation blocker.",
            }
        )
        return 1
    finally:
        result["elapsed_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_markdown(result)
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
