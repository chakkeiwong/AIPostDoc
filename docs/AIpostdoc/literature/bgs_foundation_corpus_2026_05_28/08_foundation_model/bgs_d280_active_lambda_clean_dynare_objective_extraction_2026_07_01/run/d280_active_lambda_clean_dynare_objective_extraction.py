#!/usr/bin/env python3
"""D280 clean Dynare objective extraction for D279 active-lambda surface."""

from __future__ import annotations

import csv
import json
import math
import platform
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"
NODE_DIR = PKG / "node_cards"

D279 = BASE / "bgs_d279_paper_shadow_active_lambda_runtime_preflight_2026_07_01"
D279_LOCAL = D279 / "local_inputs"
D279_RUN = D279 / "run"
D279_MOD = D279_LOCAL / "d279_paper_shadow_active_lambda_runtime.mod"
D279_DATA = D279_LOCAL / "BGS_est_data_d279_b16.csv"
D279_MODE = D279_LOCAL / "d279_paper_shadow_active_lambda_mode.mat"
D279_PACKAGE = D279_LOCAL / "+d279_paper_shadow_active_lambda_runtime"
D279_DRIVER = D279_PACKAGE / "driver.m"
D279_RESULT = D279_RUN / "d279_paper_shadow_active_lambda_result.json"

PLAN = ROOT / "docs/plans/bgs_d280_active_lambda_clean_dynare_objective_extraction_plan_2026_07_01.md"
RESULT_JSON = RUN / "d280_active_lambda_clean_dynare_objective_result.json"
ROUTES_TSV = RUN / "d280_dynare_objective_routes.tsv"
PHASE_RESULT = PKG / "d280_phase_result.md"
GAP_LEDGER = PKG / "d280_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d280.md"
NODE_CARD = NODE_DIR / "d280_node_001_clean_dynare_objective_for_active_lambda.md"
INIT_ONLY = LOCAL / "d280_init_only.m"
LOWER_SCRIPT = LOCAL / "d280_lower_level_objective_driver.m"

LIKELIHOOD_RESIDUAL_TOL = 1.0


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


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


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def run_logged(cmd: list[str], label: str, timeout_seconds: int, cwd: Path) -> tuple[int, float]:
    LOGS.mkdir(parents=True, exist_ok=True)
    started = time.time()
    try:
        proc = subprocess.run(
            cmd,
            cwd=str(cwd),
            capture_output=True,
            text=True,
            timeout=timeout_seconds,
            check=False,
        )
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
    pattern = re.compile(r"^D280_([A-Z0-9_]+)=(.*)$")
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


def d279_pydsge_likelihood() -> float:
    payload = json.loads(D279_RESULT.read_text(encoding="utf-8"))
    return float(payload["pydsge_row"]["pydsge_llike"])


def copy_inputs() -> None:
    LOCAL.mkdir(parents=True, exist_ok=True)
    shutil.copy2(D279_MOD, LOCAL / D279_MOD.name)
    shutil.copy2(D279_DATA, LOCAL / D279_DATA.name)
    shutil.copy2(D279_MODE, LOCAL / D279_MODE.name)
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
            "disp('D280_INIT_ONLY_READY');",
            "save('-mat', 'd280_init_workspace.mat', 'M_', 'options_', 'oo_', 'estim_params_', 'bayestopt_', 'var_list_');",
            "",
        ]
    )
    INIT_ONLY.write_text(prefix + extra, encoding="utf-8")


def make_lower_level_script() -> None:
    script = r"""
setenv('XDG_RUNTIME_DIR','/tmp/d280-active-lambda-clean-objective');
addpath('/usr/lib/dynare/matlab');
dynare_config();
warning('off', 'Octave:shadowed-function');
try
  run('d280_init_only.m');
  global M_ options_ oo_ estim_params_ bayestopt_ dataset_ dataset_info
  if ~exist('var_list_', 'var')
    var_list_ = {};
  end
  M_.dname = 'd280_active_lambda_clean_objective';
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
  eval_likelihood = NaN;
  eval_posterior = NaN;
  eval_status = 'not_run';
  try
    [eval_likelihood, eval_params] = evaluate_likelihood(xparam1, M_, estim_params_, oo_, options_, bayestopt_);
    eval_posterior = evaluate_posterior_kernel(xparam1, M_, estim_params_, oo_, options_, bayestopt_);
    eval_status = 'ok';
  catch eval_err
    eval_status = ['error:' eval_err.message];
  end
  fprintf('D280_INIT_OK=1\n');
  fprintf('D280_XPARAM_LEN=%d\n', length(xparam1));
  fprintf('D280_INFO0=%g\n', info(1));
  fprintf('D280_DIRECT_FVAL=%.15g\n', fval);
  fprintf('D280_DIRECT_LOGPOST=%.15g\n', direct_logpost);
  fprintf('D280_PRIOR_LOGDENSITY=%.15g\n', prior_logdensity);
  fprintf('D280_DIRECT_LOGLIK=%.15g\n', direct_likelihood);
  fprintf('D280_EVAL_STATUS=%s\n', eval_status);
  fprintf('D280_EVAL_LOGLIK=%.15g\n', eval_likelihood);
  fprintf('D280_EVAL_LOGPOST=%.15g\n', eval_posterior);
  save('-mat', 'd280_lower_level_objective_workspace.mat', 'M_', 'options_', 'oo_', 'estim_params_', 'bayestopt_', 'dataset_', 'dataset_info', 'xparam1', 'bounds', 'fval', 'info', 'direct_logpost', 'prior_logdensity', 'direct_likelihood', 'eval_likelihood', 'eval_posterior', 'eval_status');
catch err
  fprintf('D280_INIT_OK=0\n');
  fprintf('D280_ERROR=%s\n', err.message);
  exit(17);
end
disp('D280_AFTER_LOWER_LEVEL_MARKER');
"""
    LOWER_SCRIPT.write_text(script.lstrip(), encoding="utf-8")


def classify_row(returncode: int, seconds: float, values: dict[str, str], pydsge_llike: float, stdout: Path, stderr: Path) -> dict[str, Any]:
    direct_logpost = as_float(values.get("DIRECT_LOGPOST"))
    prior = as_float(values.get("PRIOR_LOGDENSITY"))
    direct_llike = as_float(values.get("DIRECT_LOGLIK"))
    eval_llike = as_float(values.get("EVAL_LOGLIK"))
    info0 = as_float(values.get("INFO0"))
    residual = pydsge_llike - direct_llike if math.isfinite(direct_llike) else math.nan
    marker = "D280_AFTER_LOWER_LEVEL_MARKER" in stdout.read_text(encoding="utf-8", errors="replace") if stdout.exists() else False
    if returncode == 0 and values.get("INIT_OK") == "1" and info0 == 0 and math.isfinite(direct_llike) and abs(residual) <= LIKELIHOOD_RESIDUAL_TOL:
        classification = "clean_exit_same_surface_likelihood_pass"
    elif returncode == 0 and values.get("INIT_OK") == "1" and math.isfinite(direct_llike):
        classification = "clean_exit_likelihood_residual_or_info_veto"
    elif returncode == 17:
        classification = "lower_level_initialization_error"
    elif returncode == 124:
        classification = "timeout"
    else:
        classification = "unexpected_runtime_signature"
    return {
        "route": "lower_level_dsge_likelihood",
        "returncode": returncode,
        "seconds": round(seconds, 3),
        "pydsge_likelihood": pydsge_llike,
        "direct_logpost": direct_logpost,
        "prior_logdensity": prior,
        "direct_loglik": direct_llike,
        "pydsge_minus_dynare_likelihood": residual,
        "abs_likelihood_residual": abs(residual) if math.isfinite(residual) else math.nan,
        "info0": info0,
        "eval_status": values.get("EVAL_STATUS", "missing"),
        "eval_loglik": eval_llike,
        "eval_logpost": as_float(values.get("EVAL_LOGPOST")),
        "marker_seen": marker,
        "classification": classification,
        "stdout_log": rel(stdout),
        "stderr_log": rel(stderr),
        "stderr_fingerprint": stderr_fingerprint(stderr),
    }


def write_markdown(result: dict[str, Any], rows: list[dict[str, Any]]) -> None:
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    table = [
        "| route | return code | pydsge likelihood | Dynare likelihood | residual | info0 | classification |",
        "| --- | ---: | ---: | ---: | ---: | ---: | --- |",
    ]
    for row in rows:
        table.append(
            f"| {row['route']} | {row['returncode']} | {row['pydsge_likelihood']} | {row['direct_loglik']} | "
            f"{row['pydsge_minus_dynare_likelihood']} | {row['info0']} | {row['classification']} |"
        )
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D280 Phase Result: Active-Lambda Clean Dynare Objective Extraction",
                "",
                f"Verdict: `{result['verdict']}`",
                "",
                result["interpretation"],
                "",
                *table,
                "",
                f"Route table: `{rel(ROUTES_TSV)}`.",
                f"Result JSON: `{rel(RESULT_JSON)}`.",
                "",
                "Nonclaims: no posterior convergence, no final BGS truth, no exact OBC validation, no headline QE/CBL replication, and no paper-error claim.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D280 Gap Ledger Update\n\n"
        + result["gap_ledger_text"]
        + "\n\n"
        + f"Next frontier: `{result['next_frontier']}`.\n",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text("# Senior-PI Readout: D280\n\n" + result["senior_pi_readout"] + "\n", encoding="utf-8")
    NODE_CARD.write_text(
        "# D280 Node 001: Clean Dynare Objective For Active Lambda\n\n"
        "Hypothesis: D279's high-level Dynare `-11` is a wrapper teardown problem, not a same-surface likelihood failure.\n\n"
        f"Verdict: `{result['verdict']}`.\n\n"
        f"Evidence: `{rel(ROUTES_TSV)}` and `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D280",
        "objective": "clean Dynare objective extraction for D279 active-lambda paper-shadow surface",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": [
            "no_posterior_convergence",
            "no_final_bgs_truth",
            "no_exact_obc_validation",
            "no_headline_qe_cbl_replication",
            "no_paper_error_claim",
        ],
    }
    required = [PLAN, D279_MOD, D279_DATA, D279_MODE, D279_PACKAGE, D279_DRIVER, D279_RESULT]
    missing = [rel(path) for path in required if not path.exists()]
    if missing:
        result.update(
            {
                "verdict": "D280_ACTIVE_LAMBDA_CLEAN_DYNARE_OBJECTIVE_BLOCKED",
                "interpretation": "D280 cannot start because required D279 artifacts are missing.",
                "missing": missing,
                "gap_ledger_text": "D279 Dynare bridge remains blocked by missing artifacts.",
                "next_frontier": "restore D279 package-local artifacts",
                "senior_pi_readout": "D280 did not run because required D279 artifacts are missing.",
                "elapsed_seconds": round(time.time() - started, 6),
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        write_markdown(result, [])
        return 1

    pydsge_llike = d279_pydsge_likelihood()
    copy_inputs()
    make_init_only_script()
    make_lower_level_script()
    rc, seconds = run_logged(["octave", "--no-gui", "--quiet", LOWER_SCRIPT.name], "d280_lower_level_objective", 900, LOCAL)
    stdout = LOGS / "d280_lower_level_objective_stdout.log"
    stderr = LOGS / "d280_lower_level_objective_stderr.log"
    values = parse_key_values(stdout)
    rows = [classify_row(rc, seconds, values, pydsge_llike, stdout, stderr)]
    passed = [row for row in rows if row["classification"] == "clean_exit_same_surface_likelihood_pass"]
    if passed:
        verdict = "D280_ACTIVE_LAMBDA_CLEAN_DYNARE_OBJECTIVE_PASS"
        interpretation = "D280 repaired the D279 bridge blocker: the lower-level Dynare route exits cleanly and matches the pydsge likelihood within the inherited tolerance."
        next_frontier = "promote D279 active-lambda paper-shadow surface to bounded posterior/mechanics preflight while preserving OBC and final-replication nonclaims"
        exit_code = 0
    else:
        verdict = "D280_ACTIVE_LAMBDA_CLEAN_DYNARE_OBJECTIVE_BLOCKED"
        interpretation = "D280 did not find a clean same-surface Dynare likelihood route for D279."
        next_frontier = "audit lower-level Dynare initialization, objective function, and mode/prior mapping before posterior work"
        exit_code = 2
    result.update(
        {
            "verdict": verdict,
            "interpretation": interpretation,
            "route_count": len(rows),
            "pass_count": len(passed),
            "pydsge_likelihood": pydsge_llike,
            "worst_abs_likelihood_residual": max((row["abs_likelihood_residual"] for row in rows), default=math.nan),
            "gap_ledger_text": f"D280 verdict `{verdict}`. D279 active-lambda bridge {'is repaired' if passed else 'remains blocked'}; final scientific replication still requires posterior, OBC/effect-size, robustness, and final verdict gates.",
            "next_frontier": next_frontier,
            "senior_pi_readout": interpretation + " This remains a preflight result, not final scientific replication.",
            "artifacts": {
                "plan": rel(PLAN),
                "matrix": rel(ROUTES_TSV),
                "phase_result": rel(PHASE_RESULT),
                "gap_ledger": rel(GAP_LEDGER),
                "senior_readout": rel(SENIOR_READOUT),
                "init_only_script": rel(INIT_ONLY),
                "lower_level_script": rel(LOWER_SCRIPT),
            },
            "elapsed_seconds": round(time.time() - started, 6),
        }
    )
    fields = [
        "route",
        "returncode",
        "seconds",
        "pydsge_likelihood",
        "direct_logpost",
        "prior_logdensity",
        "direct_loglik",
        "pydsge_minus_dynare_likelihood",
        "abs_likelihood_residual",
        "info0",
        "eval_status",
        "eval_loglik",
        "eval_logpost",
        "marker_seen",
        "classification",
        "stdout_log",
        "stderr_log",
        "stderr_fingerprint",
    ]
    write_tsv(ROUTES_TSV, rows, fields)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    write_markdown(result, rows)
    print(json.dumps(result, indent=2, sort_keys=True))
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
