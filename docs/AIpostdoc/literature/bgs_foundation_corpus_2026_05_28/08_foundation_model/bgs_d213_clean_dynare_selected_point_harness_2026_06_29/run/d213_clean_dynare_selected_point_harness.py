#!/usr/bin/env python3
"""D213 clean Dynare selected-point harness over the D198 matrix."""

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

D198 = BASE / "bgs_d198_scale_consistent_synthetic_truth_repair_2026_06_29"
D198_LOCAL = D198 / "local_inputs"
D198_MATRIX = D198 / "run/d198_dynare_selected_point_replay.tsv"

PLAN = ROOT / "docs/plans/bgs_d213_clean_dynare_selected_point_harness_plan_2026_06_29.md"
RESULT_JSON = RUN / "d213_clean_dynare_selected_point_harness_result.json"
MATRIX_TSV = RUN / "d213_clean_dynare_selected_point_matrix.tsv"
PHASE_RESULT = PKG / "d213_phase_result.md"
GAP_LEDGER = PKG / "d213_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d213.md"
NODE_CARD = NODE_DIR / "d213_node_001_clean_selected_point_harness.md"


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
    pattern = re.compile(r"^D213_([A-Z0-9_]+)=(.*)$")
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


def copy_row_inputs(label: str, csv_path: Path, mod_path: Path, mode_path: Path) -> tuple[Path, Path, Path, Path]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    local_csv = LOCAL / csv_path.name
    local_mod = LOCAL / mod_path.name
    local_mode = LOCAL / mode_path.name
    generated_source = D198_LOCAL / f"+{label}"
    generated_target = LOCAL / f"+{label}"
    for src, dst in [(csv_path, local_csv), (mod_path, local_mod), (mode_path, local_mode)]:
        if not dst.exists() or src.stat().st_size != dst.stat().st_size:
            shutil.copy2(src, dst)
    if generated_target.exists():
        shutil.rmtree(generated_target)
    shutil.copytree(generated_source, generated_target)
    return local_csv, local_mod, local_mode, generated_target


def make_init_only(label: str, generated_package: Path) -> Path:
    driver = generated_package / "driver.m"
    text = driver.read_text(encoding="utf-8", errors="replace")
    marker = "oo_recursive_=dynare_estimation(var_list_);"
    if marker not in text:
        raise RuntimeError(f"generated driver marker missing for {label}")
    prefix = text.split(marker)[0]
    init_path = LOCAL / f"d213_{label}_init_only.m"
    init_path.write_text(prefix + f"\ndisp('D213_INIT_ONLY_READY={label}');\n", encoding="utf-8")
    return init_path


def make_lower_script(label: str, init_path: Path) -> Path:
    script = f"""
setenv('XDG_RUNTIME_DIR','/tmp/d213-clean-{label}');
addpath('/usr/lib/dynare/matlab');
dynare_config();
warning('off', 'Octave:shadowed-function');
try
  run('{init_path.name}');
  global M_ options_ oo_ estim_params_ bayestopt_ dataset_ dataset_info
  if ~exist('var_list_', 'var')
    var_list_ = {{}};
  end
  M_.dname = 'd213_{label}_clean_objective';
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
  fprintf('D213_INIT_OK=1\\n');
  fprintf('D213_LABEL={label}\\n');
  fprintf('D213_XPARAM_LEN=%d\\n', length(xparam1));
  fprintf('D213_INFO0=%g\\n', info(1));
  fprintf('D213_DIRECT_FVAL=%.15g\\n', fval);
  fprintf('D213_DIRECT_LOGPOST=%.15g\\n', direct_logpost);
  fprintf('D213_PRIOR_LOGDENSITY=%.15g\\n', prior_logdensity);
  fprintf('D213_DIRECT_LOGLIK=%.15g\\n', direct_likelihood);
catch err
  fprintf('D213_INIT_OK=0\\n');
  fprintf('D213_LABEL={label}\\n');
  fprintf('D213_ERROR=%s\\n', err.message);
  exit(17);
end
disp('D213_AFTER_LOWER_LEVEL_MARKER');
"""
    path = LOCAL / f"d213_{label}_lower_level_driver.m"
    path.write_text(script.lstrip(), encoding="utf-8")
    return path


def classify(row: dict[str, str], returncode: int, seconds: float, stdout: Path, stderr: Path) -> dict[str, Any]:
    values = parse_key_values(stdout)
    label = row["label"]
    d198_objective = float(row["dynare_initial_log_posterior_or_likelihood"])
    pydsge_llike = float(row["pydsge_llike"])
    old_dynare_likelihood = float(row["dynare_implied_likelihood"])
    direct_logpost = as_float(values.get("DIRECT_LOGPOST"))
    prior_logdensity = as_float(values.get("PRIOR_LOGDENSITY"))
    direct_llike = as_float(values.get("DIRECT_LOGLIK"))
    info0 = as_float(values.get("INFO0"))
    objective_resid = direct_logpost - d198_objective if math.isfinite(direct_logpost) else math.nan
    old_dynare_llike_resid = direct_llike - old_dynare_likelihood if math.isfinite(direct_llike) else math.nan
    pydsge_resid = direct_llike - pydsge_llike if math.isfinite(direct_llike) else math.nan
    marker = "D213_AFTER_LOWER_LEVEL_MARKER" in stdout.read_text(encoding="utf-8", errors="replace") if stdout.exists() else False
    if (
        returncode == 0
        and values.get("INIT_OK") == "1"
        and math.isfinite(direct_logpost)
        and math.isfinite(direct_llike)
        and info0 == 0
        and abs(objective_resid) <= 1e-3
        and abs(pydsge_resid) <= 1e-3
        and marker
    ):
        classification = "clean_replay_pass"
    elif returncode == 0 and values.get("INIT_OK") == "1":
        classification = "clean_return_failed_numeric_gate"
    elif returncode == 17:
        classification = "lower_level_initialization_error"
    elif returncode == 124:
        classification = "timeout"
    else:
        classification = "unexpected_runtime_signature"
    return {
        "seed": row["seed"],
        "nobs": row["nobs"],
        "scale": row["scale"],
        "point": row["point"],
        "label": label,
        "returncode": returncode,
        "seconds": round(seconds, 3),
        "info0": info0,
        "d198_objective": d198_objective,
        "direct_logpost": direct_logpost,
        "objective_minus_d198": objective_resid,
        "prior_logdensity": prior_logdensity,
        "direct_likelihood": direct_llike,
        "d198_dynare_implied_likelihood": old_dynare_likelihood,
        "direct_minus_d198_dynare_likelihood": old_dynare_llike_resid,
        "pydsge_llike": pydsge_llike,
        "direct_minus_pydsge_likelihood": pydsge_resid,
        "abs_direct_minus_pydsge_likelihood": abs(pydsge_resid) if math.isfinite(pydsge_resid) else math.nan,
        "marker_seen": marker,
        "classification": classification,
        "stdout_log": rel(stdout),
        "stderr_log": rel(stderr),
        "stderr_fingerprint": stderr_fingerprint(stderr),
    }


def write_markdown(result: dict[str, Any], rows: list[dict[str, Any]]) -> None:
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    table = [
        "| seed | point | return code | objective residual | likelihood residual vs pydsge | classification |",
        "| --- | --- | ---: | ---: | ---: | --- |",
    ]
    for row in rows:
        table.append(
            f"| {row['seed']} | {row['point']} | {row['returncode']} | "
            f"{row['objective_minus_d198']} | {row['direct_minus_pydsge_likelihood']} | {row['classification']} |"
        )
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D213 Phase Result: Clean Dynare Selected-Point Harness",
                "",
                f"Verdict: `{result['verdict']}`",
                "",
                result["interpretation"],
                "",
                "Selected-point matrix:",
                "",
                *table,
                "",
                "Nonclaims: no posterior validity, no final BGS candidate selection, no committee readiness, no publication-grade synthetic recovery.",
                "",
                f"Plan: `{rel(PLAN)}`.",
                f"Matrix: `{rel(MATRIX_TSV)}`.",
                f"Result JSON: `{rel(RESULT_JSON)}`.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "\n".join(
            [
                "# D213 Gap Ledger Update",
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
                "# Senior PI Readout D213",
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
                "# D213 Node 001: Clean Selected-Point Dynare Harness",
                "",
                "Hypothesis: D212's clean lower-level Dynare objective path is reusable",
                "across the full D198 selected-point accepted-amplitude matrix.",
                "",
                f"Verdict: `{result['verdict']}`.",
                "",
                f"Evidence: `{rel(MATRIX_TSV)}` and `{rel(RESULT_JSON)}`.",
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
        "phase": "D213",
        "objective": "Clean Dynare selected-point harness over D198",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": [
            "no_posterior_mcmc_validity",
            "no_final_bgs_candidate_selection",
            "no_committee_submission_readiness",
            "no_publication_grade_synthetic_recovery",
        ],
    }
    missing_required = [rel(path) for path in [PLAN, D198_MATRIX] if not path.exists()]
    if missing_required:
        result.update(
            {
                "verdict": "D213_BLOCKED_MISSING_BASELINE_ARTIFACTS",
                "decision": "missing_baseline_artifacts",
                "missing_inputs": missing_required,
                "interpretation": "D213 cannot start because required plan or D198 matrix artifacts are missing.",
                "gap_ledger_text": "The clean Dynare harness preflight remains open.",
                "committee_implication": "No committee-facing claim changes.",
                "elapsed_seconds": time.time() - started,
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        write_markdown(result, [])
        return 1

    d198_rows = read_tsv(D198_MATRIX)
    rows: list[dict[str, Any]] = []
    missing_inputs: list[str] = []
    for drow in d198_rows:
        label = drow["label"]
        csv_path = ROOT / drow["synthetic_csv"]
        mod_path = ROOT / drow["mod_path"]
        mode_path = D198_LOCAL / f"{label}_mode.mat"
        generated_source = D198_LOCAL / f"+{label}"
        for path in [csv_path, mod_path, mode_path, generated_source / "driver.m"]:
            if not path.exists():
                missing_inputs.append(rel(path))
        if missing_inputs:
            continue
        _, _, _, generated_package = copy_row_inputs(label, csv_path, mod_path, mode_path)
        init_path = make_init_only(label, generated_package)
        lower_script = make_lower_script(label, init_path)
        rc, seconds = run_logged(
            ["octave", "--no-gui", "--quiet", lower_script.name],
            f"d213_{label}",
            900,
            LOCAL,
        )
        stdout = LOGS / f"d213_{label}_stdout.log"
        stderr = LOGS / f"d213_{label}_stderr.log"
        rows.append(classify(drow, rc, seconds, stdout, stderr))

    if missing_inputs:
        verdict = "D213_BLOCKED_MISSING_ROW_INPUTS"
        decision = "missing_row_inputs"
        interpretation = "D213 found missing D198 row inputs before completing the clean selected-point harness."
        gap_text = "The clean Dynare harness preflight remains open because required row inputs are missing."
        committee = "No committee-facing claim changes."
        exit_code = 1
    else:
        pass_rows = [row for row in rows if row["classification"] == "clean_replay_pass"]
        worst_obj = max((abs(row["objective_minus_d198"]) for row in rows), default=math.nan)
        worst_like = max((abs(row["direct_minus_pydsge_likelihood"]) for row in rows), default=math.nan)
        if len(pass_rows) == len(rows) == 12:
            verdict = "D213_CLEAN_DYNARE_SELECTED_POINT_HARNESS_PASS_LIMITED_B16"
            decision = "clean_dynare_route_promoted_to_d198_selected_point_harness"
            interpretation = (
                "D213 cleanly replayed all twelve D198 selected points through the lower-level "
                "Dynare objective path. Every row returned code 0, had Dynare info0=0, matched "
                f"the old printed objective within tolerance, and kept the pydsge-Dynare "
                f"likelihood residual below 1e-3. Worst objective residual: {worst_obj:.6g}; "
                f"worst clean Dynare minus pydsge likelihood residual: {worst_like:.6g}."
            )
            gap_text = (
                "The D207/D210 clean Dynare automation row is materially narrowed for the D198 "
                "limited-B16 accepted-amplitude selected-point matrix. The remaining synthetic "
                "blocker is no longer dirty selected-point Dynare teardown for these rows; it is "
                "candidate-surface selection plus posterior or accepted-equivalent known-truth "
                "validation for the selected final candidate."
            )
            committee = (
                "The report may say that the D198 limited-B16 selected-point synthetic bridge "
                "now has a clean-return Dynare replay harness. It still may not claim final BGS "
                "candidate validation or publication-grade synthetic recovery."
            )
            exit_code = 0
        else:
            verdict = "D213_CLEAN_DYNARE_SELECTED_POINT_HARNESS_PARTIAL_OR_FAIL"
            decision = "clean_dynare_route_not_promoted_to_full_d198_harness"
            interpretation = (
                f"D213 replayed {len(rows)} rows, with {len(pass_rows)} clean selected-point passes. "
                "At least one row failed the clean-return, objective, info-code, or pydsge-likelihood gate."
            )
            gap_text = "The clean Dynare automation row remains partial pending row-level repair."
            committee = "No broad committee-facing Dynare harness claim should be added."
            exit_code = 2

    result.update(
        {
            "verdict": verdict,
            "decision": decision,
            "row_count": len(rows),
            "pass_count": len([row for row in rows if row["classification"] == "clean_replay_pass"]),
            "missing_inputs": missing_inputs,
            "interpretation": interpretation,
            "gap_ledger_text": gap_text,
            "committee_implication": committee,
            "artifacts": {
                "plan": rel(PLAN),
                "matrix": rel(MATRIX_TSV),
                "phase_result": rel(PHASE_RESULT),
                "gap_ledger": rel(GAP_LEDGER),
                "senior_readout": rel(SENIOR_READOUT),
            },
            "elapsed_seconds": time.time() - started,
        }
    )
    fields = [
        "seed",
        "nobs",
        "scale",
        "point",
        "label",
        "returncode",
        "seconds",
        "info0",
        "d198_objective",
        "direct_logpost",
        "objective_minus_d198",
        "prior_logdensity",
        "direct_likelihood",
        "d198_dynare_implied_likelihood",
        "direct_minus_d198_dynare_likelihood",
        "pydsge_llike",
        "direct_minus_pydsge_likelihood",
        "abs_direct_minus_pydsge_likelihood",
        "marker_seen",
        "classification",
        "stdout_log",
        "stderr_log",
        "stderr_fingerprint",
    ]
    write_tsv(MATRIX_TSV, rows, fields)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    write_markdown(result, rows)
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
