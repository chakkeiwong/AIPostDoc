#!/usr/bin/env python3
"""D285 multipoint pydsge/Dynare bridge for active-lambda surface."""

from __future__ import annotations

import argparse
import csv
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
from pathlib import Path
from typing import Any

import h5py
import numpy as np
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"
NODE_DIR = PKG / "node_cards"
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D279 = BASE / "bgs_d279_paper_shadow_active_lambda_runtime_preflight_2026_07_01"
D280 = BASE / "bgs_d280_active_lambda_clean_dynare_objective_extraction_2026_07_01"
D281 = BASE / "bgs_d281_active_lambda_posterior_mechanics_preflight_2026_07_01"
D282 = BASE / "bgs_d282_active_lambda_two_replicate_posterior_diagnostic_2026_07_01"
D283 = BASE / "bgs_d283_active_lambda_surface_of_record_update_2026_07_01"
D284 = BASE / "bgs_d284_active_lambda_selected_surface_obc_reopening_2026_07_01"

D279_LOCAL = D279 / "local_inputs"
D279_MOD = D279_LOCAL / "d279_paper_shadow_active_lambda_runtime.mod"
D279_DATA = D279_LOCAL / "BGS_est_data_d279_b16.csv"
D279_MODE = D279_LOCAL / "d279_paper_shadow_active_lambda_mode.mat"
D279_YAML = D279_LOCAL / "bgs_rnk_exo_l68a_d279_paper_shadow_active_lambda.yaml"
D279_PACKAGE = D279_LOCAL / "+d279_paper_shadow_active_lambda_runtime"
D279_DRIVER = D279_PACKAGE / "driver.m"
D280_RESULT = D280 / "run/d280_active_lambda_clean_dynare_objective_result.json"
D281_RUNNER = D281 / "run/d281_active_lambda_posterior_mechanics_preflight.py"
D282_RESULT = D282 / "run/d282_active_lambda_two_replicate_posterior_result.json"
D282_OUTPUT = D282 / "run/output"
D283_RESULT = D283 / "run/d283_active_lambda_surface_of_record_result.json"
D284_RESULT = D284 / "run/d284_active_lambda_selected_surface_obc_reopening_result.json"

PLAN = ROOT / "docs/plans/bgs_d285_active_lambda_multipoint_pydsge_dynare_bridge_plan_2026_07_01.md"
RESULT_JSON = RUN / "d285_active_lambda_multipoint_bridge_result.json"
MANIFEST_JSON = RUN / "d285_run_manifest.json"
POINT_TSV = RUN / "d285_multipoint_likelihood_bridge.tsv"
ORDER_TSV = RUN / "d285_dynare_parameter_order.tsv"
PHASE_RESULT = PKG / "d285_phase_result.md"
GAP_LEDGER = PKG / "d285_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d285.md"
NODE_CARD = NODE_DIR / "d285_node_001_active_lambda_multipoint_bridge.md"
INIT_ONLY = LOCAL / "d285_init_only.m"
BRIDGE_TOL = 1.0


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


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


def finite_float(value: Any) -> float | str:
    try:
        v = float(value)
    except Exception:
        return str(value)
    if math.isnan(v):
        return "nan"
    if math.isinf(v):
        return "inf" if v > 0 else "-inf"
    return v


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
    pattern = re.compile(r"^D285_([A-Z0-9_]+)=(.*)$")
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


def stderr_fingerprint(path: Path) -> str:
    if not path.exists():
        return "missing"
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return " | ".join(lines[:5]) if lines else "empty"


def copy_inputs() -> None:
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    shutil.copy2(D279_MOD, LOCAL / D279_MOD.name)
    shutil.copy2(D279_DATA, LOCAL / D279_DATA.name)
    shutil.copy2(D279_MODE, LOCAL / D279_MODE.name)
    shutil.copy2(D279_YAML, LOCAL / D279_YAML.name)
    target = LOCAL / D279_PACKAGE.name
    if target.exists():
        shutil.rmtree(target)
    shutil.copytree(D279_PACKAGE, target)


def make_init_only_script() -> None:
    text = (LOCAL / D279_PACKAGE.name / "driver.m").read_text(encoding="utf-8", errors="replace")
    marker = "oo_recursive_=dynare_estimation(var_list_);"
    if marker not in text:
        raise RuntimeError("generated D279 driver marker not found")
    prefix = text.split(marker)[0]
    extra = "\n".join(
        [
            "disp('D285_INIT_ONLY_READY');",
            "save('-mat', 'd285_init_workspace.mat', 'M_', 'options_', 'oo_', 'estim_params_', 'bayestopt_', 'var_list_');",
            "",
        ]
    )
    INIT_ONLY.write_text(prefix + extra, encoding="utf-8")


def dynare_estimated_entries(text: str) -> list[tuple[str, str]]:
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
        if parts[0].split(None, 1)[0] == "stderr" and len(parts[0].split(None, 1)) == 2:
            mode_name = parts[0].split(None, 1)[1]
            shock_name = mode_name[2:] if mode_name.startswith("e_") else mode_name
            rows.append((mode_name, "sig_" + shock_name))
        else:
            rows.append((parts[0], parts[0]))
    return rows


def setup_active_lambda_model() -> tuple[Any, Any, list[str], np.ndarray]:
    d281 = load_module(D281_RUNNER, "d285_d281")
    d281.D279_YAML = LOCAL / D279_YAML.name
    d281.D279_DATA = LOCAL / D279_DATA.name
    d281.D279_MODE = LOCAL / D279_MODE.name
    d281.D279_MOD = LOCAL / D279_MOD.name
    d281.RUN = RUN
    d281.LOCAL = LOCAL
    d281.OUTPUT = RUN / "output"
    d281.NODE_DIR = NODE_DIR
    mod, loaded, names, raw_mode, _d139a = d281.setup_active_lambda_model()
    return mod, loaded, names, np.asarray(raw_mode, dtype=float)


def selected_points(names: list[str], raw_mode: np.ndarray, max_points: int) -> list[dict[str, Any]]:
    points: list[dict[str, Any]] = [{"label": "active_lambda_mode", "source": "D279_D281_mode", "point": raw_mode.copy(), "log_prob_source": ""}]
    hdfs = sorted(D282_OUTPUT.glob("d282_active_lambda_replicate_seed*_96w192s_2p.h5"))
    all_chain: list[np.ndarray] = []
    for hdf_path in hdfs:
        with h5py.File(hdf_path, "r") as handle:
            chain = np.asarray(handle["mcmc/chain"])
            log_prob = np.asarray(handle["mcmc/log_prob"])
        all_chain.append(chain.reshape(-1, chain.shape[-1]))
        finite = np.isfinite(log_prob)
        if finite.any():
            flat = int(np.nanargmax(np.where(finite, log_prob, -np.inf).reshape(-1)))
            step, walker = np.unravel_index(flat, log_prob.shape)
            seed_match = re.search(r"seed(\d+)", hdf_path.name)
            seed = seed_match.group(1) if seed_match else hdf_path.stem
            points.append(
                {
                    "label": f"d282_seed{seed}_best_log_prob",
                    "source": rel(hdf_path),
                    "point": chain[step, walker, :].astype(float),
                    "log_prob_source": float(log_prob[step, walker]),
                    "step": int(step),
                    "walker": int(walker),
                }
            )
    if all_chain:
        pooled = np.concatenate(all_chain, axis=0)
        median = np.nanmedian(pooled, axis=0)
        points.append({"label": "d282_pooled_coordinate_median", "source": "D282 pooled coordinate median", "point": median.astype(float), "log_prob_source": ""})
    # Keep labels stable and avoid duplicates by vector identity within a small tolerance.
    unique: list[dict[str, Any]] = []
    for point in points:
        if len(point["point"]) != len(names):
            continue
        if not any(np.allclose(point["point"], other["point"], rtol=0, atol=1e-12) for other in unique):
            unique.append(point)
        if len(unique) >= max_points:
            break
    return unique


def pydsge_eval(mod: Any, point: np.ndarray) -> dict[str, Any]:
    try:
        lprior = float(mod.lprior(point))
        llike = float(mod.llike(point, mod.par_fix.copy(), True, False, mod.fdict["seed"]))
        lprob = float(mod.lprob(point, linear=True, verbose=False, lprob_seed="set"))
        finite = bool(np.isfinite([lprior, llike, lprob]).all())
        error = ""
    except Exception as exc:  # noqa: BLE001
        lprior = math.nan
        llike = math.nan
        lprob = math.nan
        finite = False
        error = f"{type(exc).__name__}:{exc}"
    return {"pydsge_lprior": lprior, "pydsge_llike": llike, "pydsge_lprob": lprob, "pydsge_finite": finite, "pydsge_error": error}


def dynare_vector(point: np.ndarray, names: list[str], entries: list[tuple[str, str]]) -> tuple[np.ndarray, list[dict[str, Any]]]:
    by_name = {name: float(point[idx]) for idx, name in enumerate(names)}
    values: list[float] = []
    rows: list[dict[str, Any]] = []
    for idx, (dynare_name, raw_name) in enumerate(entries):
        if raw_name not in by_name:
            raise RuntimeError(f"Dynare estimated parameter {dynare_name}/{raw_name} not found in pydsge names")
        values.append(by_name[raw_name])
        rows.append({"dynare_index": idx, "dynare_name": dynare_name, "pydsge_name": raw_name})
    return np.asarray(values, dtype=float), rows


def write_point_driver(label: str, point_mat: Path) -> Path:
    script = LOCAL / f"d285_eval_{label}.m"
    text = f"""
setenv('XDG_RUNTIME_DIR','/tmp/d285-active-lambda-{label}');
addpath('/usr/lib/dynare/matlab');
dynare_config();
warning('off', 'Octave:shadowed-function');
try
  run('d285_init_only.m');
  point_payload = load('{point_mat.name}');
  xparam1_override = point_payload.d285_xparam1(:);
  global M_ options_ oo_ estim_params_ bayestopt_ dataset_ dataset_info
  if ~exist('var_list_', 'var')
    var_list_ = {{}};
  end
  M_.dname = 'd285_active_lambda_{label}';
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
  xparam1 = xparam1_override;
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
  fprintf('D285_LABEL={label}\\n');
  fprintf('D285_INIT_OK=1\\n');
  fprintf('D285_XPARAM_LEN=%d\\n', length(xparam1));
  fprintf('D285_INFO0=%g\\n', info(1));
  fprintf('D285_DIRECT_FVAL=%.15g\\n', fval);
  fprintf('D285_DIRECT_LOGPOST=%.15g\\n', direct_logpost);
  fprintf('D285_PRIOR_LOGDENSITY=%.15g\\n', prior_logdensity);
  fprintf('D285_DIRECT_LOGLIK=%.15g\\n', direct_likelihood);
  save('-mat', 'd285_{label}_workspace.mat', 'M_', 'options_', 'oo_', 'estim_params_', 'bayestopt_', 'dataset_', 'dataset_info', 'xparam1', 'bounds', 'fval', 'info', 'direct_logpost', 'prior_logdensity', 'direct_likelihood');
catch err
  fprintf('D285_LABEL={label}\\n');
  fprintf('D285_INIT_OK=0\\n');
  fprintf('D285_ERROR=%s\\n', err.message);
  exit(17);
end
disp('D285_AFTER_LOWER_LEVEL_MARKER');
"""
    script.write_text(text.lstrip(), encoding="utf-8")
    return script


def classify_row(row: dict[str, Any], values: dict[str, str], rc: int, seconds: float, stdout: Path, stderr: Path) -> dict[str, Any]:
    direct_llike = as_float(values.get("DIRECT_LOGLIK"))
    residual = float(row["pydsge_llike"]) - direct_llike if math.isfinite(float(row["pydsge_llike"])) and math.isfinite(direct_llike) else math.nan
    info0 = as_float(values.get("INFO0"))
    marker = "D285_AFTER_LOWER_LEVEL_MARKER" in stdout.read_text(encoding="utf-8", errors="replace") if stdout.exists() else False
    if rc == 0 and values.get("INIT_OK") == "1" and info0 == 0 and math.isfinite(direct_llike) and abs(residual) <= BRIDGE_TOL:
        classification = "multipoint_bridge_pass"
    elif rc == 0 and values.get("INIT_OK") == "1" and math.isfinite(direct_llike):
        classification = "dynare_finite_but_residual_or_info_veto"
    elif rc == 17:
        classification = "dynare_initialization_error"
    elif rc == 124:
        classification = "timeout"
    else:
        classification = "unexpected_runtime_signature"
    row.update(
        {
            "dynare_returncode": rc,
            "dynare_seconds": round(seconds, 3),
            "dynare_init_ok": values.get("INIT_OK", "missing"),
            "dynare_xparam_len": values.get("XPARAM_LEN", ""),
            "dynare_info0": info0,
            "dynare_direct_logpost": as_float(values.get("DIRECT_LOGPOST")),
            "dynare_prior_logdensity": as_float(values.get("PRIOR_LOGDENSITY")),
            "dynare_direct_loglik": direct_llike,
            "pydsge_minus_dynare_likelihood": residual,
            "abs_likelihood_residual": abs(residual) if math.isfinite(residual) else math.nan,
            "marker_seen": marker,
            "classification": classification,
            "stdout_log": rel(stdout),
            "stderr_log": rel(stderr),
            "stderr_fingerprint": stderr_fingerprint(stderr),
        }
    )
    return row


def write_records(result: dict[str, Any]) -> None:
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    verdict = result.get("verdict", "UNKNOWN")
    passed = verdict == "D285_ACTIVE_LAMBDA_MULTIPOINT_PYDSGE_DYNARE_BRIDGE_PASS"
    bottom = (
        "D285 strengthens the selected-surface pydsge/Dynare code-consistency gate: all evaluated active-lambda points pass the inherited likelihood-residual tolerance."
        if passed
        else "D285 does not close the selected-surface pydsge/Dynare multipoint bridge; see the point table for the first failing point."
    )
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D285 Phase Result: Active-Lambda Multipoint pydsge/Dynare Bridge",
                "",
                f"Verdict: `{verdict}`",
                "",
                bottom,
                "",
                f"Point table: `{rel(POINT_TSV)}`.",
                f"Parameter order table: `{rel(ORDER_TSV)}`.",
                f"Manifest: `{rel(MANIFEST_JSON)}`.",
                "",
                "Nonclaims: no global implementation identity, no exact OBC validation, no publication-grade convergence, no final BGS truth, and no paper-error claim.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "\n".join(
            [
                "# D285 Gap Ledger Update",
                "",
                "| gap | D285 status | next action |",
                "| --- | --- | --- |",
                f"| selected-surface pydsge/Dynare multipoint bridge | `{verdict}` | {'report bounded multipoint code consistency; global identity still nonclaim' if passed else 'inspect failing point/order/objective route'} |",
                f"| exact OBC/effect-size gate | `still_blocked_by_D284` | build exact comparator or approximation bound if effect-size claims remain in scope |",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior-PI Readout: D285",
                "",
                bottom,
                "",
                f"Evaluated points: `{result.get('point_count')}`; passed points: `{result.get('pass_count')}`; worst residual: `{result.get('worst_abs_likelihood_residual')}`.",
                "",
                "This is stronger than D280's one-point bridge, but it is still bounded evidence. It does not rescue the D284 OBC blocker.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "\n".join(
            [
                "# D285 Node 001: Active-Lambda Multipoint Bridge",
                "",
                "Hypothesis: D280's one-point pydsge/Dynare likelihood bridge extends to selected D282 active-lambda posterior diagnostic points.",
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
    parser.add_argument("--max-points", type=int, default=4)
    args = parser.parse_args()
    started = time.time()
    for path in [RUN, LOCAL, LOGS, NODE_DIR, RUN / "output"]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D285",
        "objective": "active-lambda multipoint pydsge/Dynare likelihood bridge",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "runtime": vars(args),
        "non_claims": [
            "no_global_code_identity",
            "no_exact_obc_validation",
            "no_publication_grade_convergence",
            "no_final_bgs_truth",
            "no_paper_error_claim",
        ],
    }
    try:
        required = [PLAN, D279_MOD, D279_DATA, D279_MODE, D279_YAML, D279_PACKAGE, D279_DRIVER, D280_RESULT, D281_RUNNER, D282_RESULT, D283_RESULT, D284_RESULT]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result["verdict"] = "D285_ACTIVE_LAMBDA_MULTIPOINT_PYDSGE_DYNARE_BRIDGE_BLOCKED"
            result["missing_inputs"] = missing
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            write_records(result)
            return 1

        copy_inputs()
        make_init_only_script()
        mod_text = (LOCAL / D279_MOD.name).read_text(encoding="utf-8")
        entries = dynare_estimated_entries(mod_text)
        mod, loaded, names, raw_mode = setup_active_lambda_model()
        points = selected_points(names, raw_mode, max(1, args.max_points))
        if len(points) < 3:
            raise RuntimeError(f"selected only {len(points)} usable points; need at least 3")
        order_rows: list[dict[str, Any]] = []
        point_rows: list[dict[str, Any]] = []
        for point_info in points:
            label = re.sub(r"[^A-Za-z0-9_]", "_", str(point_info["label"]))
            point = np.asarray(point_info["point"], dtype=float)
            xparam, order = dynare_vector(point, names, entries)
            if not order_rows:
                order_rows = order
                write_tsv(ORDER_TSV, order_rows, ["dynare_index", "dynare_name", "pydsge_name"])
            point_mat = LOCAL / f"d285_point_{label}.mat"
            sio.savemat(point_mat, {"d285_xparam1": xparam.reshape(-1, 1)})
            py = pydsge_eval(mod, point)
            row: dict[str, Any] = {
                "point_label": label,
                "point_source": point_info.get("source", ""),
                "point_step": point_info.get("step", ""),
                "point_walker": point_info.get("walker", ""),
                "source_log_prob": point_info.get("log_prob_source", ""),
                "lambda_cbl": float(point[names.index("lamb_cbl")]) if "lamb_cbl" in names else math.nan,
                **py,
                "point_mat": rel(point_mat),
            }
            script = write_point_driver(label, point_mat)
            rc, seconds = run_logged(["octave", "--no-gui", "--quiet", script.name], f"d285_{label}", 900, LOCAL)
            stdout = LOGS / f"d285_{label}_stdout.log"
            stderr = LOGS / f"d285_{label}_stderr.log"
            values = parse_key_values(stdout)
            row = classify_row(row, values, rc, seconds, stdout, stderr)
            point_rows.append(row)
            write_tsv(
                POINT_TSV,
                point_rows,
                [
                    "point_label",
                    "point_source",
                    "point_step",
                    "point_walker",
                    "source_log_prob",
                    "lambda_cbl",
                    "pydsge_lprior",
                    "pydsge_llike",
                    "pydsge_lprob",
                    "pydsge_finite",
                    "pydsge_error",
                    "dynare_returncode",
                    "dynare_seconds",
                    "dynare_init_ok",
                    "dynare_xparam_len",
                    "dynare_info0",
                    "dynare_direct_logpost",
                    "dynare_prior_logdensity",
                    "dynare_direct_loglik",
                    "pydsge_minus_dynare_likelihood",
                    "abs_likelihood_residual",
                    "marker_seen",
                    "classification",
                    "point_mat",
                    "stdout_log",
                    "stderr_log",
                    "stderr_fingerprint",
                ],
            )

        pass_rows = [row for row in point_rows if row.get("classification") == "multipoint_bridge_pass"]
        finite_residuals = [float(row["abs_likelihood_residual"]) for row in point_rows if math.isfinite(float(row.get("abs_likelihood_residual", math.nan)))]
        all_pass = len(pass_rows) == len(point_rows) and len(point_rows) >= 3
        result.update(
            {
                "point_count": len(point_rows),
                "pass_count": len(pass_rows),
                "worst_abs_likelihood_residual": max(finite_residuals) if finite_residuals else math.nan,
                "point_table": rel(POINT_TSV),
                "order_table": rel(ORDER_TSV),
                "manifest": rel(MANIFEST_JSON),
                "loaded_shape": list(getattr(loaded, "shape", [])),
                "active_parameter_count": len(names),
                "active_lamb_cbl_index": names.index("lamb_cbl") if "lamb_cbl" in names else "missing",
                "run_seconds": round(time.time() - started, 3),
            }
        )
        result["verdict"] = (
            "D285_ACTIVE_LAMBDA_MULTIPOINT_PYDSGE_DYNARE_BRIDGE_PASS"
            if all_pass
            else "D285_ACTIVE_LAMBDA_MULTIPOINT_PYDSGE_DYNARE_BRIDGE_BLOCKED"
        )
        MANIFEST_JSON.write_text(
            json.dumps(
                {
                    "phase": "D285",
                    "git_commit": result["git_commit"],
                    "plan": rel(PLAN),
                    "d280_result": rel(D280_RESULT),
                    "d282_result": rel(D282_RESULT),
                    "d284_result": rel(D284_RESULT),
                    "points": [{k: v for k, v in point.items() if k != "point"} for point in points],
                    "entries_count": len(entries),
                    "loaded_shape": result["loaded_shape"],
                },
                indent=2,
                sort_keys=True,
                default=json_default,
            )
            + "\n",
            encoding="utf-8",
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_records(result)
        return 0 if all_pass else 2
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D285_ACTIVE_LAMBDA_MULTIPOINT_PYDSGE_DYNARE_BRIDGE_BLOCKED"
        result["exception"] = f"{type(exc).__name__}:{exc}"
        result["run_seconds"] = round(time.time() - started, 3)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_records(result)
        raise


if __name__ == "__main__":
    raise SystemExit(main())
