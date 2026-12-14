#!/usr/bin/env python3
"""D212 clean Dynare objective extraction repair for the BGS synthetic replay."""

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

D208 = BASE / "bgs_d208_dynare_teardown_returncode_localizer_2026_06_29"
D208_LOCAL = D208 / "local_inputs"
D208_RUN = D208 / "run"
BASE_MOD = D208_LOCAL / "d208_base_copy.mod"
BASE_CSV = D208_LOCAL / "d198s19603_corrected.csv"
BASE_MODE = D208_LOCAL / "d198s19603_scale_consistent_truth_mode.mat"
BASE_TSV = D208_RUN / "d208_dynare_teardown_variant_matrix.tsv"
BASE_DRIVER = D208_LOCAL / "+d208_base_copy/driver.m"
BASE_GENERATED_PACKAGE = D208_LOCAL / "+d208_base_copy"

PLAN = ROOT / "docs/plans/bgs_d212_dynare_clean_objective_extraction_repair_plan_2026_06_29.md"
RESULT_JSON = RUN / "d212_dynare_clean_objective_extraction_repair_result.json"
ROUTES_TSV = RUN / "d212_dynare_objective_routes.tsv"
PHASE_RESULT = PKG / "d212_phase_result.md"
GAP_LEDGER = PKG / "d212_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d212.md"
NODE_CARD = NODE_DIR / "d212_node_001_clean_dynare_objective_extraction.md"
INIT_ONLY = LOCAL / "d212_init_only.m"
LOWER_SCRIPT = LOCAL / "d212_lower_level_objective_driver.m"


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


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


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
    pattern = re.compile(r"^D212_([A-Z0-9_]+)=(.*)$")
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
    shutil.copy2(BASE_MOD, LOCAL / "d212_base_copy.mod")
    shutil.copy2(BASE_CSV, LOCAL / BASE_CSV.name)
    shutil.copy2(BASE_MODE, LOCAL / BASE_MODE.name)
    generated_target = LOCAL / BASE_GENERATED_PACKAGE.name
    if generated_target.exists():
        shutil.rmtree(generated_target)
    shutil.copytree(BASE_GENERATED_PACKAGE, generated_target)


def baseline_objective() -> float:
    rows = read_tsv(BASE_TSV)
    for row in rows:
        if row.get("variant") == "base_copy":
            return float(row["initial_objective"])
    raise RuntimeError("D208 base_copy row not found")


def make_init_only_script() -> None:
    text = BASE_DRIVER.read_text(encoding="utf-8", errors="replace")
    marker = "oo_recursive_=dynare_estimation(var_list_);"
    if marker not in text:
        raise RuntimeError("generated D208 driver marker not found")
    prefix = text.split(marker)[0]
    # Keep generated initialization, options, priors, varobs, data/mode settings,
    # and dynamic/static function metadata; stop before full estimation.
    extra = "\n".join(
        [
            "disp('D212_INIT_ONLY_READY');",
            "save('-mat', 'd212_init_workspace.mat', 'M_', 'options_', 'oo_', 'estim_params_', 'bayestopt_', 'var_list_');",
            "",
        ]
    )
    INIT_ONLY.write_text(prefix + extra, encoding="utf-8")


def make_lower_level_script() -> None:
    script = r"""
setenv('XDG_RUNTIME_DIR','/tmp/d212-clean-objective');
addpath('/usr/lib/dynare/matlab');
dynare_config();
warning('off', 'Octave:shadowed-function');
try
  run('d212_init_only.m');
  global M_ options_ oo_ estim_params_ bayestopt_ dataset_ dataset_info
  if ~exist('var_list_', 'var')
    var_list_ = {};
  end
  M_.dname = 'd212_clean_objective';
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
  fprintf('D212_INIT_OK=1\n');
  fprintf('D212_XPARAM_LEN=%d\n', length(xparam1));
  fprintf('D212_INFO0=%g\n', info(1));
  fprintf('D212_DIRECT_FVAL=%.15g\n', fval);
  fprintf('D212_DIRECT_LOGPOST=%.15g\n', direct_logpost);
  fprintf('D212_PRIOR_LOGDENSITY=%.15g\n', prior_logdensity);
  fprintf('D212_DIRECT_LOGLIK=%.15g\n', direct_likelihood);
  fprintf('D212_EVAL_STATUS=%s\n', eval_status);
  fprintf('D212_EVAL_LOGLIK=%.15g\n', eval_likelihood);
  fprintf('D212_EVAL_LOGPOST=%.15g\n', eval_posterior);
  save('-mat', 'd212_lower_level_objective_workspace.mat', 'M_', 'options_', 'oo_', 'estim_params_', 'bayestopt_', 'dataset_', 'dataset_info', 'xparam1', 'bounds', 'fval', 'info', 'direct_logpost', 'prior_logdensity', 'direct_likelihood', 'eval_likelihood', 'eval_posterior', 'eval_status');
catch err
  fprintf('D212_INIT_OK=0\n');
  fprintf('D212_ERROR=%s\n', err.message);
  exit(17);
end
disp('D212_AFTER_LOWER_LEVEL_MARKER');
"""
    LOWER_SCRIPT.write_text(script.lstrip(), encoding="utf-8")


def classify_row(
    route: str,
    returncode: int,
    values: dict[str, str],
    baseline: float,
    seconds: float,
    stdout: Path,
    stderr: Path,
) -> dict[str, Any]:
    direct = as_float(values.get("DIRECT_LOGPOST"))
    eval_post = as_float(values.get("EVAL_LOGPOST"))
    info0 = as_float(values.get("INFO0"))
    residual = direct - baseline if math.isfinite(direct) else math.nan
    marker = "D212_AFTER_LOWER_LEVEL_MARKER" in stdout.read_text(encoding="utf-8", errors="replace") if stdout.exists() else False
    if returncode == 0 and values.get("INIT_OK") == "1" and math.isfinite(direct) and abs(residual) <= 1e-3 and info0 == 0:
        classification = "clean_exit_same_objective"
    elif returncode == 0 and values.get("INIT_OK") == "1" and math.isfinite(direct):
        classification = "clean_exit_objective_mismatch_or_info_warning"
    elif returncode == 17:
        classification = "lower_level_initialization_error"
    elif returncode == 124:
        classification = "timeout"
    else:
        classification = "unexpected_runtime_signature"
    return {
        "route": route,
        "returncode": returncode,
        "seconds": round(seconds, 3),
        "baseline_objective": baseline,
        "direct_logpost": direct,
        "objective_minus_baseline": residual,
        "info0": info0,
        "prior_logdensity": as_float(values.get("PRIOR_LOGDENSITY")),
        "direct_loglik": as_float(values.get("DIRECT_LOGLIK")),
        "eval_status": values.get("EVAL_STATUS", "missing"),
        "eval_loglik": as_float(values.get("EVAL_LOGLIK")),
        "eval_logpost": eval_post,
        "marker_seen": marker,
        "classification": classification,
        "stdout_log": rel(stdout),
        "stderr_log": rel(stderr),
        "stderr_fingerprint": stderr_fingerprint(stderr),
    }


def write_markdown(result: dict[str, Any], rows: list[dict[str, Any]]) -> None:
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    table = [
        "| route | return code | direct log posterior | residual | info0 | marker | classification |",
        "| --- | ---: | ---: | ---: | ---: | --- | --- |",
    ]
    for row in rows:
        table.append(
            f"| {row['route']} | {row['returncode']} | {row['direct_logpost']} | "
            f"{row['objective_minus_baseline']} | {row['info0']} | {row['marker_seen']} | {row['classification']} |"
        )

    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D212 Phase Result: Dynare Clean Objective Extraction Repair",
                "",
                f"Verdict: `{result['verdict']}`",
                "",
                result["interpretation"],
                "",
                "Route matrix:",
                "",
                *table,
                "",
                "Nonclaims: no posterior validity, no final BGS candidate selection, no full independent Dynare replication, no publication-grade synthetic recovery, no committee-submission readiness.",
                "",
                f"Plan: `{rel(PLAN)}`.",
                f"Matrix: `{rel(ROUTES_TSV)}`.",
                f"Result JSON: `{rel(RESULT_JSON)}`.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "\n".join(
            [
                "# D212 Gap Ledger Update",
                "",
                f"Decision: `{result['decision']}`.",
                "",
                result["gap_ledger_text"],
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior PI Readout D212",
                "",
                result["interpretation"],
                "",
                "Committee implication:",
                "",
                result["committee_implication"],
                "",
            ]
        ),
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "\n".join(
            [
                "# D212 Node 001: Clean Dynare Objective Extraction",
                "",
                "Hypothesis: the D208 `-11` return code is caused by full-estimation",
                "reporting or teardown after the selected objective is available, so a",
                "lower-level Dynare initialization plus likelihood call can preserve the",
                "same objective and return cleanly.",
                "",
                f"Verdict: `{result['verdict']}`.",
                "",
                f"Evidence: `{rel(ROUTES_TSV)}` and `{rel(RESULT_JSON)}`.",
                "",
            ]
        ),
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D212",
        "objective": "Dynare clean objective extraction repair",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": [
            "no_posterior_mcmc_validity",
            "no_final_bgs_candidate_selection",
            "no_full_independent_dynare_replication",
            "no_publication_grade_synthetic_recovery",
            "no_committee_submission_readiness",
        ],
    }
    required = [BASE_MOD, BASE_CSV, BASE_MODE, BASE_TSV, BASE_DRIVER, BASE_GENERATED_PACKAGE, PLAN]
    missing = [rel(path) for path in required if not path.exists()]
    if missing:
        result.update(
            {
                "verdict": "D212_BLOCKED_MISSING_BASELINE_ARTIFACTS",
                "decision": "missing_baseline_artifacts",
                "missing_inputs": missing,
                "interpretation": "D212 cannot run because required D208/D198 baseline artifacts are missing.",
                "gap_ledger_text": "The Dynare automation blocker remains open because D212 could not start.",
                "committee_implication": "No committee-facing Dynare automation claim changes.",
                "elapsed_seconds": time.time() - started,
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        write_markdown(result, [])
        return 1

    baseline = baseline_objective()
    copy_inputs()
    make_init_only_script()
    make_lower_level_script()

    rc, seconds = run_logged(
        ["octave", "--no-gui", "--quiet", LOWER_SCRIPT.name],
        "d212_lower_level_objective",
        900,
        LOCAL,
    )
    stdout = LOGS / "d212_lower_level_objective_stdout.log"
    stderr = LOGS / "d212_lower_level_objective_stderr.log"
    values = parse_key_values(stdout)
    rows = [classify_row("lower_level_dsge_likelihood", rc, values, baseline, seconds, stdout, stderr)]

    clean = [row for row in rows if row["classification"] == "clean_exit_same_objective"]
    if clean:
        verdict = "D212_DYNARE_CLEAN_OBJECTIVE_EXTRACTION_REPAIRED_SELECTED_POINT"
        decision = "clean_lower_level_dynare_objective_path_found"
        interpretation = (
            "D212 found a package-local lower-level Dynare objective path that returns cleanly "
            "and reproduces the D208/D198 selected-point log posterior within the declared "
            "tolerance. The repair uses Dynare's generated model structures, "
            "`dynare_estimation_init`, `initial_estimation_checks`, and `dsge_likelihood`, "
            "but bypasses the full `estimation(...)` reporting tail that returned -11 in D208."
        )
        gap_text = (
            "The D207 Dynare automation row is narrowed for the seed-19603 selected-point "
            "objective: this objective is now reproducible through a clean-return package-local "
            "Dynare path. The row is not fully closed for committee submission until the same "
            "clean path is promoted into the accepted-amplitude validation harness and applied "
            "to the selected final candidate surface."
        )
        committee = (
            "The report may replace the strongest D208-only wording for this objective with a "
            "clean lower-level Dynare extraction statement. It still may not claim posterior "
            "validation, final BGS code, or publication-grade synthetic validation."
        )
        exit_code = 0
    else:
        verdict = "D212_DYNARE_CLEAN_OBJECTIVE_EXTRACTION_NOT_REPAIRED"
        decision = "dirty_dynare_teardown_remains_runtime_limitation"
        interpretation = (
            "D212 did not find a clean-return lower-level Dynare objective path matching the "
            "D208/D198 selected-point objective. The D208 objective remains usable as a printed "
            "selected number, but not as a clean independent automation pipeline."
        )
        gap_text = (
            "The D207 Dynare automation row remains partial. Committee-facing evidence should "
            "continue to separate selected-number agreement from clean independent Dynare "
            "automation."
        )
        committee = "No committee-facing Dynare automation claim changes."
        exit_code = 2

    result.update(
        {
            "verdict": verdict,
            "decision": decision,
            "baseline_objective": baseline,
            "route_count": len(rows),
            "clean_route_count": len(clean),
            "interpretation": interpretation,
            "gap_ledger_text": gap_text,
            "committee_implication": committee,
            "artifacts": {
                "plan": rel(PLAN),
                "matrix": rel(ROUTES_TSV),
                "phase_result": rel(PHASE_RESULT),
                "gap_ledger": rel(GAP_LEDGER),
                "senior_readout": rel(SENIOR_READOUT),
                "init_only_script": rel(INIT_ONLY),
                "lower_level_script": rel(LOWER_SCRIPT),
            },
            "elapsed_seconds": time.time() - started,
        }
    )
    fields = [
        "route",
        "returncode",
        "seconds",
        "baseline_objective",
        "direct_logpost",
        "objective_minus_baseline",
        "info0",
        "prior_logdensity",
        "direct_loglik",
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
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
