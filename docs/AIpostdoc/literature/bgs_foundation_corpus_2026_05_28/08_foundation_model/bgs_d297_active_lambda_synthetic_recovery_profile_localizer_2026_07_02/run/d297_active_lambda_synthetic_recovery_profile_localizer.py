#!/usr/bin/env python3
"""D297 active-lambda synthetic recovery/profile localizer."""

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
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"
NODE_DIR = PKG / "node_cards"

D248_SCRIPT = BASE / "bgs_d248_paper_shadow_zero_shock_synthetic_known_truth_preflight_2026_06_30/run/d248_paper_shadow_zero_shock_synthetic_preflight.py"
D296_SCRIPT = BASE / "bgs_d296_active_lambda_same_surface_synthetic_validation_2026_07_02/run/d296_active_lambda_same_surface_synthetic_validation.py"
D296 = BASE / "bgs_d296_active_lambda_same_surface_synthetic_validation_2026_07_02"
D296_RESULT = D296 / "run/d296_active_lambda_same_surface_synthetic_validation_result.json"
D296_SUMMARY = D296 / "run/d296_synthetic_parity_summary.tsv"
D296_YAML = D296 / "local_inputs/bgs_rnk_exo_l68a_d296_active_lambda_copy.yaml"
D296_MODE = D296 / "local_inputs/d296_active_lambda_true_mode.mat"
D296_MOD = D296 / "local_inputs/d296_active_lambda_runtime_source.mod"

PLAN = ROOT / "docs/plans/bgs_d297_active_lambda_synthetic_recovery_profile_localizer_plan_2026_07_02.md"
RESULT_JSON = RUN / "d297_active_lambda_recovery_profile_result.json"
TRUTH_TSV = RUN / "d297_truth_point_evaluations.tsv"
PROFILE_TSV = RUN / "d297_profile_grid.tsv"
WINNER_TSV = RUN / "d297_profile_winners.tsv"
DYNA_TSV = RUN / "d297_selected_dynare_replay.tsv"
CLASS_TSV = RUN / "d297_recovery_profile_classification.tsv"
MANIFEST_JSON = RUN / "d297_run_manifest.json"

SYNTH_YAML = LOCAL / "bgs_rnk_exo_l68a_d297_active_lambda_copy.yaml"
SYNTH_MODE = LOCAL / "d297_active_lambda_true_mode.mat"
LOCAL_MOD = LOCAL / "d297_active_lambda_runtime_source.mod"

PHASE_RESULT = PKG / "d297_phase_result.md"
GAP_LEDGER = PKG / "d297_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d297.md"
NODE_CARD = NODE_DIR / "d297_node_001_active_lambda_recovery_profile.md"

PROFILE_PARAMS = [
    "sig_z",
    "sig_i",
    "sig_r",
    "sig_qe_b",
    "sig_qe_k",
    "sig_cbl",
    "phi_pi",
    "rho",
    "mean_Pi",
    "trend",
    "lamb_cbl",
    "LEV",
    "pac",
    "theta",
]
PROFILE_FRACS = [-0.20, -0.15, -0.10, -0.075, -0.05, -0.03, 0.0, 0.03, 0.05, 0.075, 0.10, 0.15, 0.20]
RECOVERY_GAP_TOL = 0.50
PARITY_TOL = 1.0
EXPECTED_NDIM = 46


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


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def git_commit() -> str:
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), check=False, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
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


def copy_inputs() -> None:
    LOCAL.mkdir(parents=True, exist_ok=True)
    shutil.copy2(D296_YAML, SYNTH_YAML)
    shutil.copy2(D296_MODE, SYNTH_MODE)
    shutil.copy2(D296_MOD, LOCAL_MOD)


def setup_model_for_csv(csv_path: Path) -> tuple[Any, list[str], np.ndarray, Any, list[str]]:
    d248 = load_module(D248_SCRIPT, f"d297_d248_{csv_path.stem}")
    d248.SYNTH_YAML = SYNTH_YAML
    d248.SYNTH_MODE = SYNTH_MODE
    d248.D246_DATA = csv_path
    d248.RUN = RUN
    d248.LOCAL = LOCAL
    d248.LOGS = LOGS
    mod, _loaded, names, raw_mode, d139a = d248.setup_d246_model()
    raw = pd.read_csv(csv_path)
    data = raw.drop(columns=["date"])
    periods = pd.PeriodIndex(raw["date"].astype(str), freq="Q")
    data.index = periods.to_timestamp(how="start")
    data = data.iloc[1:].copy()
    loaded = mod.load_data(data, start=str(data.index[0].date()), end=str(data.index[-1].date()))
    if int(getattr(loaded, "shape", [0])[0]) != 186:
        raise RuntimeError(f"unexpected loaded rows for {csv_path}: {getattr(loaded, 'shape', None)}")
    mod.prep_estim(N=350, seed=0, verbose=False, linear=True)
    d296 = load_module(D296_SCRIPT, f"d297_d296_{csv_path.stem}")
    d296.set_fixed_R_from_dynare(mod, LOCAL_MOD.read_text(encoding="utf-8"), names_for_source=rel(LOCAL_MOD))
    return mod, list(names), np.asarray(raw_mode, dtype=float), d139a, list(mod.observables)


def evaluate(mod: Any, raw: np.ndarray) -> dict[str, Any]:
    try:
        lprior = float(mod.lprior(raw))
        llike = float(mod.llike(raw, mod.par_fix.copy(), True, False, mod.fdict["seed"]))
        lprob = float(mod.lprob(raw, linear=True, verbose=False, lprob_seed="set"))
        finite = bool(np.isfinite([lprior, llike, lprob]).all())
        return {"lprior": lprior, "llike": llike, "lprob": lprob, "finite": finite, "error": ""}
    except Exception as exc:  # noqa: BLE001
        return {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "finite": False, "error": f"{type(exc).__name__}: {exc}"}


def support_adjust(vec: np.ndarray, names: list[str], idx: int) -> None:
    name = names[idx]
    if name.startswith("sig") or name in {"tpr_beta", "kap_tau", "lamb_cbl", "pac", "LEV"}:
        vec[idx] = max(float(vec[idx]), 1e-8)
    if name.startswith("rho") or name in {"h", "i_p", "i_w", "zeta_p", "zeta_w"}:
        vec[idx] = min(max(float(vec[idx]), 0.011), 0.989)
    if name == "phi_pi":
        vec[idx] = min(max(float(vec[idx]), 1.0), 3.0)
    if name == "theta":
        vec[idx] = min(max(float(vec[idx]), 0.501), 0.979)
    if not np.isfinite(vec[idx]):
        raise RuntimeError(f"nonfinite candidate value for {name}")


def profile_vec(raw_base: np.ndarray, names: list[str], param: str, frac: float) -> np.ndarray:
    out = raw_base.copy()
    idx = names.index(param)
    out[idx] = float(raw_base[idx]) * (1.0 + frac)
    support_adjust(out, names, idx)
    return out


def scale_consistent_truth(raw_full: np.ndarray, names: list[str], scale: float, shock_sigmas: list[str]) -> np.ndarray:
    out = raw_full.copy()
    for name in shock_sigmas:
        if name in names:
            idx = names.index(name)
            out[idx] = max(float(raw_full[idx]) * scale, 1e-8)
    return out


def truth_row(label: str, seed: Any, scale: float, point: str, ev: dict[str, Any], full_ev: dict[str, Any], scale_ev: dict[str, Any]) -> dict[str, Any]:
    return {
        "label": label,
        "seed": seed,
        "scale": scale,
        "point": point,
        "lprior": ev["lprior"],
        "llike": ev["llike"],
        "lprob": ev["lprob"],
        "finite": ev["finite"],
        "lprior_gap_vs_full_truth": ev["lprior"] - full_ev["lprior"],
        "llike_gap_vs_full_truth": ev["llike"] - full_ev["llike"],
        "lprob_gap_vs_full_truth": ev["lprob"] - full_ev["lprob"],
        "lprior_gap_vs_scale_truth": ev["lprior"] - scale_ev["lprior"],
        "llike_gap_vs_scale_truth": ev["llike"] - scale_ev["llike"],
        "lprob_gap_vs_scale_truth": ev["lprob"] - scale_ev["lprob"],
        "lprob_gap_vs_scale_truth_per_obs": (ev["lprob"] - scale_ev["lprob"]) / 186.0,
        "error": ev.get("error", ""),
    }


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


def write_dynare_mode(path: Path, raw_vector: np.ndarray, prior_names: list[str], entries: list[tuple[str, str]], template_mode: Path) -> None:
    template = sio.loadmat(template_mode)
    raw_by_name = {name: float(raw_vector[idx]) for idx, name in enumerate(prior_names)}
    dynare_names: list[str] = []
    values: list[float] = []
    for dynare_name, pydsge_name in entries:
        if pydsge_name not in raw_by_name:
            raise RuntimeError(f"Dynare estimated parameter {dynare_name}/{pydsge_name} missing from pydsge names")
        dynare_names.append(dynare_name)
        values.append(raw_by_name[pydsge_name])
    arr = np.empty((len(dynare_names), 1), dtype=object)
    for idx, name in enumerate(dynare_names):
        arr[idx, 0] = name
    sio.savemat(
        path,
        {
            "parameter_names": arr,
            "xparam1": np.asarray(values, dtype=float).reshape(-1, 1),
            "hh": np.asarray(template.get("hh", np.eye(len(values))), dtype=float),
            "fval": np.asarray([[np.nan]]),
        },
    )


def patch_dynare_mod(source: str, label: str, data_stem: str, mode_stem: str) -> str:
    text = source
    text = re.sub(r"datafile\s*=\s*'[^']+'", f"datafile='{data_stem}'", text)
    text = re.sub(r"mode_file\s*=\s*'[^']+'", f"mode_file='{mode_stem}'", text)
    text = re.sub(r"first_obs\s*=\s*[^,\)]+", "first_obs=2", text)
    text = re.sub(r"nobs\s*=\s*[^,\)]+", "nobs=186", text)
    text = re.sub(r"mh_replic\s*=\s*[^,\)]+", "mh_replic=0", text)
    text = re.sub(r"mode_compute\s*=\s*[^,\)]+", "mode_compute=0", text)
    text = re.sub(r"cova_compute\s*=\s*[^,\)]+", "cova_compute=0", text)
    return (
        f"// D297 active-lambda selected recovery/profile replay: {label}.\n"
        "// Package-local bounded no-MCMC objective replay.\n"
        + text
    )


def make_init_only_script(label: str) -> Path:
    driver = LOCAL / f"+{label}" / "driver.m"
    text = driver.read_text(encoding="utf-8", errors="replace")
    marker = "oo_recursive_=dynare_estimation(var_list_);"
    if marker not in text:
        raise RuntimeError(f"generated Dynare driver marker not found for {label}")
    script = LOCAL / f"{label}_init_only.m"
    script.write_text(
        text.split(marker)[0]
        + "\n".join(
            [
                f"disp('D297_INIT_ONLY_READY_{label}');",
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
setenv('XDG_RUNTIME_DIR','/tmp/d297-{label}-lower-level');
addpath('/usr/lib/dynare/matlab');
dynare_config();
warning('off', 'Octave:shadowed-function');
try
  run('{init_script.name}');
  global M_ options_ oo_ estim_params_ bayestopt_ dataset_ dataset_info
  if ~exist('var_list_', 'var')
    var_list_ = {{}};
  end
  M_.dname = 'd297_{label}_lower_level';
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
  fprintf('D296_DIRECT_LOGPOST=%.15g\\n', direct_logpost);
  fprintf('D296_PRIOR_LOGDENSITY=%.15g\\n', prior_logdensity);
  fprintf('D296_DIRECT_LOGLIK=%.15g\\n', direct_likelihood);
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


def run_dynare_selected(label: str, mod_path: Path, pydsge_llike: float) -> dict[str, Any]:
    parser_rc, parser_seconds = run_logged(["/usr/bin/dynare-preprocessor", mod_path.name, "onlyjson", "json=parse", "notime"], f"{label}_parser", 90, LOCAL)
    dynare_rc: int | str = "SKIPPED"
    dynare_seconds: float | str = "SKIPPED"
    lower_rc: int | str = "SKIPPED"
    lower_seconds: float | str = "SKIPPED"
    values: dict[str, str] = {}
    if parser_rc == 0:
        dynare_rc, dynare_seconds = run_logged(
            [
                "octave",
                "--no-gui",
                "--quiet",
                "--eval",
                f"setenv('XDG_RUNTIME_DIR','/tmp/d297-{label}'); addpath('/usr/lib/dynare/matlab'); dynare {mod_path.name} noclearall nograph nointeractive",
            ],
            f"{label}_dynare",
            600,
            LOCAL,
        )
        init_script = make_init_only_script(label)
        lower_script = make_lower_level_script(label, init_script)
        lower_rc, lower_seconds = run_logged(["octave", "--no-gui", "--quiet", lower_script.name], f"{label}_lower_level", 900, LOCAL)
        values = parse_key_values(LOGS / f"{label}_lower_level_stdout.log")
    dyn_llike = as_float(values.get("DIRECT_LOGLIK"))
    residual = pydsge_llike - dyn_llike if math.isfinite(dyn_llike) else math.nan
    return {
        "label": label,
        "parser_returncode": parser_rc,
        "parser_seconds": round(parser_seconds, 3),
        "dynare_returncode": dynare_rc,
        "dynare_seconds": round(dynare_seconds, 3) if isinstance(dynare_seconds, float) else dynare_seconds,
        "lower_level_returncode": lower_rc,
        "lower_level_seconds": round(lower_seconds, 3) if isinstance(lower_seconds, float) else lower_seconds,
        "lower_level_init_ok": values.get("LOWER_INIT_OK", "missing"),
        "lower_level_xparam_len": values.get("XPARAM_LEN", ""),
        "lower_level_info0": as_float(values.get("INFO0")),
        "lower_level_direct_logpost": as_float(values.get("DIRECT_LOGPOST")),
        "lower_level_prior_logdensity": as_float(values.get("PRIOR_LOGDENSITY")),
        "dynare_implied_likelihood": dyn_llike,
        "pydsge_llike": pydsge_llike,
        "pydsge_minus_dynare_likelihood": residual,
        "abs_likelihood_residual": abs(residual) if math.isfinite(residual) else math.nan,
        "stdout_log": rel(LOGS / f"{label}_dynare_stdout.log"),
        "stderr_log": rel(LOGS / f"{label}_dynare_stderr.log"),
        "lower_level_stdout_log": rel(LOGS / f"{label}_lower_level_stdout.log"),
        "lower_level_stderr_log": rel(LOGS / f"{label}_lower_level_stderr.log"),
    }


def write_markdown(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("verdict_explanation", "")
    PHASE_RESULT.write_text(
        "# D297 Active-Lambda Synthetic Recovery/Profile Localizer Phase Result\n\n"
        "Date: 2026-07-02\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"{explanation}\n\n"
        "D297 is a bounded local recovery/profile diagnostic. It is not publication-grade known-truth recovery, posterior convergence, final full-BGS validation, exact OBC validation, structural QE/CBL effect-size validation, or paper-error evidence.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D297 Gap Ledger Update\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Next frontier: `{result.get('next_frontier', 'UNKNOWN')}`.\n",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text("# Senior-PI Readout D297\n\n" f"Verdict: `{verdict}`.\n\n{explanation}\n", encoding="utf-8")
    NODE_CARD.write_text(
        "# D297 Node 001: Active-Lambda Recovery/Profile Localizer\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Evidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-paths", type=int, default=2)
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
        "phase": "D297",
        "objective": "active-lambda synthetic recovery/profile localization after D296",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "profile_params": PROFILE_PARAMS,
        "profile_fracs": PROFILE_FRACS,
        "recovery_gap_tolerance": RECOVERY_GAP_TOL,
        "parity_tolerance_log_units": PARITY_TOL,
        "runtime": vars(args),
        "nonclaims": [
            "no_publication_grade_known_truth_recovery",
            "no_posterior_convergence",
            "no_final_full_bgs_validation",
            "no_exact_obc_validation",
            "no_structural_qe_cbl_effect_size_validation",
            "no_paper_error_claim",
        ],
    }
    try:
        required = [PLAN, D248_SCRIPT, D296_SCRIPT, D296_RESULT, D296_SUMMARY, D296_YAML, D296_MODE, D296_MOD]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            raise RuntimeError(f"missing required inputs: {missing}")
        d296 = json.loads(D296_RESULT.read_text(encoding="utf-8"))
        if d296.get("verdict") != "D296_ACTIVE_LAMBDA_SYNTHETIC_PARITY_PASS_RECOVERY_STILL_OPEN":
            raise RuntimeError(f"D296 precondition not passed: {d296.get('verdict')}")
        copy_inputs()
        mod_text = LOCAL_MOD.read_text(encoding="utf-8")
        entries = dynare_estimated_entries(mod_text)

        truth_rows: list[dict[str, Any]] = []
        profile_rows: list[dict[str, Any]] = []
        winner_rows: list[dict[str, Any]] = []
        dynare_rows: list[dict[str, Any]] = []
        selected_replays: list[dict[str, Any]] = []
        summary_rows = [row for row in read_tsv(D296_SUMMARY) if row.get("seed") != "zero" and row.get("status") == "EVALUATED"]
        if not summary_rows:
            raise RuntimeError("no nonzero D296 paths available")

        for path_index, row in enumerate(summary_rows[: args.max_paths], start=1):
            label = row["label"]
            seed = row["seed"]
            scale = float(row["selected_scale"])
            csv_path = D296 / "local_inputs" / f"{label}_synthetic.csv"
            if not csv_path.exists():
                raise RuntimeError(f"missing D296 synthetic CSV: {csv_path}")
            local_csv = LOCAL / f"{label}_synthetic.csv"
            shutil.copy2(csv_path, local_csv)
            mod, names, raw_full, d139a, observables = setup_model_for_csv(local_csv)
            if len(names) != EXPECTED_NDIM or len(raw_full) != EXPECTED_NDIM:
                raise RuntimeError(f"unexpected active parameter count for {label}: names={len(names)} raw={len(raw_full)}")
            shock_sigmas = sorted(set(d139a.SHOCK_NAME_MAP.values()))
            raw_scale = scale_consistent_truth(raw_full, names, scale, shock_sigmas)
            ev_full = evaluate(mod, raw_full)
            ev_scale = evaluate(mod, raw_scale)
            if not ev_full["finite"] or not ev_scale["finite"]:
                raise RuntimeError(f"nonfinite truth evaluation for {label}: full={ev_full.get('error')} scale={ev_scale.get('error')}")
            truth_rows.append(truth_row(label, seed, scale, "full_sigma_truth", ev_full, ev_full, ev_scale))
            truth_rows.append(truth_row(label, seed, scale, "scale_consistent_truth", ev_scale, ev_full, ev_scale))
            selected_replays.extend(
                [
                    {"label": f"d297p{path_index}_full", "source_label": label, "seed": seed, "scale": scale, "point": "full_sigma_truth", "raw": raw_full, "ev": ev_full, "names": names, "csv": local_csv},
                    {"label": f"d297p{path_index}_scale", "source_label": label, "seed": seed, "scale": scale, "point": "scale_consistent_truth", "raw": raw_scale, "ev": ev_scale, "names": names, "csv": local_csv},
                ]
            )

            finite_profiles: list[dict[str, Any]] = []
            for param in PROFILE_PARAMS:
                if param not in names:
                    continue
                for frac in PROFILE_FRACS:
                    raw = profile_vec(raw_scale, names, param, frac)
                    ev = evaluate(mod, raw)
                    profile_row = {
                        "label": label,
                        "seed": seed,
                        "scale": scale,
                        "profile": "around_scale_consistent_truth",
                        "param": param,
                        "frac": frac,
                        "value": raw[names.index(param)],
                        "lprior": ev["lprior"],
                        "llike": ev["llike"],
                        "lprob": ev["lprob"],
                        "finite": ev["finite"],
                        "lprior_gap_vs_scale_truth": ev["lprior"] - ev_scale["lprior"],
                        "llike_gap_vs_scale_truth": ev["llike"] - ev_scale["llike"],
                        "lprob_gap_vs_scale_truth": ev["lprob"] - ev_scale["lprob"],
                        "lprob_gap_vs_scale_truth_per_obs": (ev["lprob"] - ev_scale["lprob"]) / 186.0,
                        "error": ev.get("error", ""),
                    }
                    profile_rows.append(profile_row)
                    if profile_row["finite"]:
                        finite_profiles.append(profile_row)
            if not finite_profiles:
                raise RuntimeError(f"all profile rows nonfinite for {label}")
            best = max(finite_profiles, key=lambda item: float(item["lprob"]))
            winner_rows.append(
                {
                    "label": label,
                    "seed": seed,
                    "scale": scale,
                    "best_param": best["param"],
                    "best_frac": best["frac"],
                    "best_value": best["value"],
                    "best_lprior": best["lprior"],
                    "best_llike": best["llike"],
                    "best_lprob": best["lprob"],
                    "best_minus_scale_truth_lprior": best["lprior_gap_vs_scale_truth"],
                    "best_minus_scale_truth_llike": best["llike_gap_vs_scale_truth"],
                    "best_minus_scale_truth_lprob": best["lprob_gap_vs_scale_truth"],
                    "best_minus_scale_truth_lprob_per_obs": best["lprob_gap_vs_scale_truth_per_obs"],
                }
            )
            selected_replays.append(
                {
                    "label": f"d297p{path_index}_winner",
                    "source_label": label,
                    "seed": seed,
                    "scale": scale,
                    "point": f"profile_best_{best['param']}_{best['frac']}",
                    "raw": profile_vec(raw_scale, names, str(best["param"]), float(best["frac"])),
                    "ev": {"llike": best["llike"]},
                    "names": names,
                    "csv": local_csv,
                }
            )
            try:
                if hasattr(mod, "pool"):
                    mod.pool.close()
            except Exception:
                pass

        for replay in selected_replays:
            label = replay["label"]
            mode_path = LOCAL / f"{label}_mode.mat"
            mod_path = LOCAL / f"{label}.mod"
            write_dynare_mode(mode_path, replay["raw"], replay["names"], entries, SYNTH_MODE)
            mod_path.write_text(patch_dynare_mod(mod_text, label, Path(replay["csv"]).stem, mode_path.stem), encoding="utf-8")
            drow = run_dynare_selected(label, mod_path, float(replay["ev"]["llike"]))
            drow.update(
                {
                    "source_label": replay["source_label"],
                    "seed": replay["seed"],
                    "scale": replay["scale"],
                    "point": replay["point"],
                    "synthetic_csv": rel(replay["csv"]),
                    "mode_path": rel(mode_path),
                    "mod_path": rel(mod_path),
                }
            )
            dynare_rows.append(drow)

        write_tsv(
            TRUTH_TSV,
            truth_rows,
            [
                "label",
                "seed",
                "scale",
                "point",
                "lprior",
                "llike",
                "lprob",
                "finite",
                "lprior_gap_vs_full_truth",
                "llike_gap_vs_full_truth",
                "lprob_gap_vs_full_truth",
                "lprior_gap_vs_scale_truth",
                "llike_gap_vs_scale_truth",
                "lprob_gap_vs_scale_truth",
                "lprob_gap_vs_scale_truth_per_obs",
                "error",
            ],
        )
        write_tsv(
            PROFILE_TSV,
            profile_rows,
            [
                "label",
                "seed",
                "scale",
                "profile",
                "param",
                "frac",
                "value",
                "lprior",
                "llike",
                "lprob",
                "finite",
                "lprior_gap_vs_scale_truth",
                "llike_gap_vs_scale_truth",
                "lprob_gap_vs_scale_truth",
                "lprob_gap_vs_scale_truth_per_obs",
                "error",
            ],
        )
        write_tsv(
            WINNER_TSV,
            winner_rows,
            [
                "label",
                "seed",
                "scale",
                "best_param",
                "best_frac",
                "best_value",
                "best_lprior",
                "best_llike",
                "best_lprob",
                "best_minus_scale_truth_lprior",
                "best_minus_scale_truth_llike",
                "best_minus_scale_truth_lprob",
                "best_minus_scale_truth_lprob_per_obs",
            ],
        )
        write_tsv(
            DYNA_TSV,
            dynare_rows,
            [
                "source_label",
                "seed",
                "scale",
                "point",
                "label",
                "parser_returncode",
                "parser_seconds",
                "dynare_returncode",
                "dynare_seconds",
                "lower_level_returncode",
                "lower_level_seconds",
                "lower_level_init_ok",
                "lower_level_xparam_len",
                "lower_level_info0",
                "lower_level_direct_logpost",
                "lower_level_prior_logdensity",
                "dynare_implied_likelihood",
                "pydsge_llike",
                "pydsge_minus_dynare_likelihood",
                "abs_likelihood_residual",
                "synthetic_csv",
                "mode_path",
                "mod_path",
                "stdout_log",
                "stderr_log",
                "lower_level_stdout_log",
                "lower_level_stderr_log",
            ],
        )

        residuals = [float(row["abs_likelihood_residual"]) for row in dynare_rows if math.isfinite(float(row["abs_likelihood_residual"]))]
        worst_residual = max(residuals) if residuals else math.inf
        replay_pass = all(
            row["lower_level_returncode"] == 0
            and row["lower_level_init_ok"] == "1"
            and float(row["lower_level_info0"]) == 0
            and math.isfinite(float(row["dynare_implied_likelihood"]))
            for row in dynare_rows
        ) and worst_residual <= PARITY_TOL
        max_profile_gap = max(float(row["best_minus_scale_truth_lprob"]) for row in winner_rows) if winner_rows else math.inf
        max_profile_gap_per_obs = max(float(row["best_minus_scale_truth_lprob_per_obs"]) for row in winner_rows) if winner_rows else math.inf
        mean_scale_over_full = float(np.mean([float(row["lprob_gap_vs_full_truth"]) for row in truth_rows if row["point"] == "scale_consistent_truth"]))
        winner_dimensions = sorted({str(row["best_param"]) for row in winner_rows})
        lower_sigma_winners = all(str(row["best_param"]).startswith("sig_") and float(row["best_frac"]) < 0.0 for row in winner_rows)

        class_row = {
            "selected_path_count": len(winner_rows),
            "selected_dynare_replay_pass": replay_pass,
            "worst_abs_likelihood_residual": worst_residual,
            "max_profile_best_minus_scale_truth_lprob": max_profile_gap,
            "max_profile_best_minus_scale_truth_lprob_per_obs": max_profile_gap_per_obs,
            "mean_scale_truth_minus_full_truth_lprob": mean_scale_over_full,
            "winner_dimensions": ",".join(winner_dimensions),
            "lower_sigma_winners": lower_sigma_winners,
            "recovery_gap_tolerance": RECOVERY_GAP_TOL,
        }
        write_tsv(CLASS_TSV, [class_row], list(class_row.keys()))

        if not replay_pass:
            verdict = "D297_ACTIVE_LAMBDA_RECOVERY_PROFILE_BLOCKED"
            explanation = f"Selected truth/winner Dynare replay failed or exceeded tolerance; worst residual {worst_residual:.6g}."
            next_frontier = "repair D297 selected-point Dynare replay before interpreting recovery/profile geometry"
            exit_code = 1
        elif max_profile_gap <= RECOVERY_GAP_TOL:
            verdict = "D297_ACTIVE_LAMBDA_RECOVERY_PROFILE_NO_MATERIAL_WINNER"
            explanation = (
                f"On {len(winner_rows)} active-lambda D296 nonzero paths, no bounded profile point beats scale-consistent truth by more than {RECOVERY_GAP_TOL} posterior units. "
                f"Selected Dynare replay passes with worst residual {worst_residual:.3g}."
            )
            next_frontier = "upgrade to longer active-lambda known-truth or posterior validation if committee requires recovery evidence"
            exit_code = 0
        else:
            verdict = "D297_ACTIVE_LAMBDA_RECOVERY_PROFILE_GEOMETRY_OPEN"
            explanation = (
                f"On {len(winner_rows)} active-lambda D296 nonzero paths, bounded profile winners beat scale-consistent truth by up to {max_profile_gap:.6g} posterior units "
                f"({max_profile_gap_per_obs:.6g} per observation). Winner dimensions: {', '.join(winner_dimensions)}. "
                f"Selected Dynare replay passes with worst residual {worst_residual:.3g}."
            )
            next_frontier = "classify active-lambda profile winners with longer samples/reference distribution before any known-truth recovery claim"
            exit_code = 0

        result.update(
            {
                "verdict": verdict,
                "verdict_explanation": explanation,
                "selected_path_count": len(winner_rows),
                "selected_dynare_replay_pass": replay_pass,
                "worst_abs_likelihood_residual": worst_residual,
                "max_profile_best_minus_scale_truth_lprob": max_profile_gap,
                "max_profile_best_minus_scale_truth_lprob_per_obs": max_profile_gap_per_obs,
                "mean_scale_truth_minus_full_truth_lprob": mean_scale_over_full,
                "winner_dimensions": winner_dimensions,
                "lower_sigma_winners": lower_sigma_winners,
                "winner_rows": winner_rows,
                "artifacts": {
                    "manifest": rel(MANIFEST_JSON),
                    "truth_points": rel(TRUTH_TSV),
                    "profile_grid": rel(PROFILE_TSV),
                    "profile_winners": rel(WINNER_TSV),
                    "selected_dynare_replay": rel(DYNA_TSV),
                    "classification": rel(CLASS_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "senior_pi_readout": rel(SENIOR_READOUT),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {
                    "d296_result_sha256": sha256(D296_RESULT),
                    "d296_summary_sha256": sha256(D296_SUMMARY),
                    "d296_yaml_sha256": sha256(D296_YAML),
                    "d296_mode_sha256": sha256(D296_MODE),
                    "d296_mod_sha256": sha256(D296_MOD),
                },
                "next_frontier": next_frontier,
            }
        )
        MANIFEST_JSON.write_text(
            json.dumps(
                {
                    "phase": "D297",
                    "git_commit": result["git_commit"],
                    "plan": rel(PLAN),
                    "d296_result": rel(D296_RESULT),
                    "profile_params": PROFILE_PARAMS,
                    "profile_fracs": PROFILE_FRACS,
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
                "verdict": "D297_ACTIVE_LAMBDA_RECOVERY_PROFILE_BLOCKED",
                "error_type": type(exc).__name__,
                "error": str(exc),
                "traceback_tail": traceback.format_exc().splitlines()[-60:],
                "verdict_explanation": "D297 blocked before completing active-lambda recovery/profile localization.",
                "next_frontier": "repair D297 setup/runtime before interpreting active-lambda recovery geometry",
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
