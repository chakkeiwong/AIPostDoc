#!/usr/bin/env python3
"""Generated-copy Aguiar-Gopinath Table 5 runtime harness.

Static mode never starts Octave or Dynare. Runtime additionally requires
``--execute-models`` and enforces the frozen two-process preflight before the
remaining 18 paired-seed processes.
"""

from __future__ import annotations

import argparse
import csv
from dataclasses import asdict, dataclass
import difflib
import hashlib
import json
import math
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import time
from typing import Any, Mapping, Sequence

import numpy as np
from scipy.io import loadmat
from scipy.stats import t as student_t


HERE = Path(__file__).resolve().parent
FOUNDATION_DIR = HERE.parent
CORPUS_DIR = FOUNDATION_DIR.parent
ROOT = HERE.parents[5]
SOURCE_MODEL = (
    CORPUS_DIR
    / "03_code_and_replication_sources"
    / "Aguiar_Gopinath_2007.mod"
)
SOURCE_SHA256 = "4e16b74227230481b6fe92715d8555c919962cf97bdb9ede4aa55dea4aec7d07"
PAPER_SHA256 = "ddd00c11e7ae0ab60d5a9bbee0b6092b2df53d0e76a406343e1816148b33d21d"
PLAN_PATH = (
    "docs/plans/"
    "audit_replicate_aguiar_gopinath_source_closure_and_runtime_contract_2026_07_14.md"
)
PLAN_SHA256 = "2c08c41751b0abed8462c588630d7090f021a0c5cc7258d41b5428f97fa7fa92"
CONTRACT_PATH = (
    "docs/AIpostdoc/literature/"
    "aguiar_gopinath_2007_foundation_corpus_2026_07_14/"
    "07_derivation_notes/table5_spec1_runtime_evidence_contract.md"
)
CONTRACT_SHA256 = "f8c471a8c15ac10e7f3779bb8c3311f054492068bfbd9f48bd32a7c94481b4cf"
RESULT_PATH = (
    "docs/AIpostdoc/results/"
    "audit_replicate_aguiar_gopinath_table5_runtime_2026_07_14.md"
)
OCTAVE = Path("/usr/bin/octave")
DYNARE_PREPROCESSOR = Path("/usr/bin/dynare-preprocessor")
DYNARE_MATLAB = Path("/usr/lib/dynare/matlab")
MODEL_FILENAME = "Aguiar_Gopinath_2007.mod"
OUTPUT_MAT = "phase_ag07_table5_output.mat"
TIMEOUT_SECONDS = 180
PERIODS = 100_000
HP_LAMBDA = 1600
SEEDS = tuple(range(2026071401, 2026071411))
BRANCH_BETAS = {
    "paper_beta_0p98": 0.98,
    "code_beta_1_over_1p02": 1 / 1.02,
}
BRANCH_BETA_TEXT = {
    "paper_beta_0p98": "beta = 0.98;",
    "code_beta_1_over_1p02": "beta = 1/1.02;",
}
SOURCE_BETA_LINE = "beta = 1/1.02;"
TAIL_ANCHOR = "\n//%%%%%%%%%%%%%%%%% replicate Figure 3, p. 88-89 %%%%%%%%%%%%%%%%%%%%%%%%%"
MOMENT_KEYS = (
    "sigma_y",
    "sigma_delta_y",
    "sigma_c_over_sigma_y",
    "sigma_i_over_sigma_y",
    "sigma_nx_over_sigma_y",
    "rho_y",
    "rho_delta_y",
    "rho_y_nx",
    "rho_y_c",
    "rho_y_i",
)
PAPER_TARGETS = {
    "sigma_y": 2.40,
    "sigma_delta_y": 1.73,
    "sigma_c_over_sigma_y": 1.26,
    "sigma_i_over_sigma_y": 2.60,
    "sigma_nx_over_sigma_y": 0.71,
    "rho_y": 0.78,
    "rho_delta_y": 0.13,
    "rho_y_nx": -0.66,
    "rho_y_c": 0.94,
    "rho_y_i": 0.92,
}
FITTED_KEYS = {"sigma_y", "sigma_c_over_sigma_y"}
EXPECTED_MODEL_PREFIX_SHA256 = (
    "bce2bf916db990a9cbf7295c6bbd6adfdda808c4553545860df5f1e6174a1ec9"
)
IMPLEMENTATION_PATH = Path(__file__).resolve()
FOCUSED_TEST_PATH = IMPLEMENTATION_PATH.with_name(
    "test_aguiar_gopinath_table5_runtime.py"
)


@dataclass(frozen=True)
class Case:
    branch: str
    seed: int

    @property
    def case_id(self) -> str:
        return f"{self.branch}__seed_{self.seed}"

    @property
    def beta(self) -> float:
        return BRANCH_BETAS[self.branch]


def sha256_bytes(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def canonical_json_bytes(value: Any) -> bytes:
    return (
        json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)
        + "\n"
    ).encode("utf-8")


def write_json(path: Path, value: Any) -> None:
    path.write_bytes(canonical_json_bytes(value))


def repo_path(path: Path) -> str:
    resolved = path.resolve()
    try:
        return str(resolved.relative_to(ROOT.resolve()))
    except ValueError:
        return str(resolved)


def verify_sources() -> dict[str, Any]:
    observed = {
        "model": sha256_file(SOURCE_MODEL),
        "plan": sha256_file(ROOT / PLAN_PATH),
        "contract": sha256_file(ROOT / CONTRACT_PATH),
    }
    expected = {
        "model": SOURCE_SHA256,
        "plan": PLAN_SHA256,
        "contract": CONTRACT_SHA256,
    }
    if observed != expected:
        raise RuntimeError(f"pinned source/plan/contract mismatch: {observed}")
    return {
        "retrieved_original_immutable": True,
        "observed_sha256": observed,
        "paper_sha256": PAPER_SHA256,
    }


def all_cases() -> tuple[Case, ...]:
    return tuple(Case(branch, seed) for seed in SEEDS for branch in BRANCH_BETAS)


def preflight_cases() -> tuple[Case, ...]:
    return tuple(Case(branch, SEEDS[0]) for branch in BRANCH_BETAS)


def remaining_cases() -> tuple[Case, ...]:
    preflight_ids = {case.case_id for case in preflight_cases()}
    return tuple(case for case in all_cases() if case.case_id not in preflight_ids)


def validate_case_graph() -> dict[str, Any]:
    full = all_cases()
    preflight = preflight_cases()
    remaining = remaining_cases()
    all_ids = [case.case_id for case in full]
    paired = all(
        {case.branch for case in full if case.seed == seed} == set(BRANCH_BETAS)
        for seed in SEEDS
    )
    accepted = bool(
        len(full) == 20
        and len(preflight) == 2
        and len(remaining) == 18
        and len(set(all_ids)) == 20
        and paired
        and tuple(case.seed for case in preflight) == (SEEDS[0], SEEDS[0])
    )
    return {
        "all_case_count": len(full),
        "preflight_case_count": len(preflight),
        "remaining_case_count": len(remaining),
        "unique_case_count": len(set(all_ids)),
        "paired_seed_inventory_pass": paired,
        "accepted": accepted,
    }


def _source_text() -> str:
    return SOURCE_MODEL.read_text(encoding="utf-8")


def generated_tail(case: Case) -> str:
    return f'''\n
// Generated Table 5 diagnostic tail. Retrieved original remains unchanged.
resid;
steady;
phase_ag07_static_residuals = resid(1);
phase_ag07_solve_tolf = options_.solve_tolf;
phase_ag07_check_options = options_;
phase_ag07_check_options.noprint = 1;
[phase_ag07_check_eigenvalues, phase_ag07_determinacy_result, phase_ag07_check_info] = ...
    check(M_, phase_ag07_check_options, oo_);
phase_ag07_unstable_eigenvalue_count = sum(abs(phase_ag07_check_eigenvalues) > 1+1e-6);
phase_ag07_forward_variable_count = M_.nsfwrd;

shocks;
var eps_g; stderr 2.81/100;
var eps_z; stderr 0.48/100;
end;

// Dynare initialization resets RNG state; seed immediately before simulation.
rand('state', {case.seed});
randn('state', {case.seed});
stoch_simul(irf=0,order=1,periods={PERIODS},nomoments,nofunctions,nograph,noprint) log_y delta_y c invest nx;
send_endogenous_variables_to_workspace;
// Dynare 5 exports simulated endogenous variables as rows in Octave.
// Use workspace-only aliases because the preprocessor forbids reassignment
// to declared endogenous symbols outside the model block.
phase_ag07_g = transpose(g);
phase_ag07_log_y = transpose(log_y);
phase_ag07_log_c = transpose(log_c);
phase_ag07_log_i = transpose(log_i);
phase_ag07_delta_y = transpose(delta_y);
phase_ag07_nx = transpose(nx);

log_Gamma_0=0;
log_Gamma(1,1)=phase_ag07_g(1,1)+log_Gamma_0;
log_y_nonstationary = zeros(options_.periods,1);
log_c_nonstationary = zeros(options_.periods,1);
log_i_nonstationary = zeros(options_.periods,1);
for ii=2:options_.periods
    log_Gamma(ii,1)=phase_ag07_g(ii,1)+log_Gamma(ii-1,1);
    log_y_nonstationary(ii,1)=phase_ag07_log_y(ii,1)+log_Gamma(ii-1,1);
    log_c_nonstationary(ii,1)=phase_ag07_log_c(ii,1)+log_Gamma(ii-1,1);
    log_i_nonstationary(ii,1)=phase_ag07_log_i(ii,1)+log_Gamma(ii-1,1);
end

[ytrend,ycyclical]=sample_hp_filter([log_y_nonstationary log_c_nonstationary log_i_nonstationary phase_ag07_nx],{HP_LAMBDA});
standard_devs=std(ycyclical)*100;
standard_dev_first_diff=std(phase_ag07_delta_y)*100;
relative_standard_devs=standard_devs./standard_devs(1);
autocorrelations(1,1)=corr(ycyclical(2:end,1),ycyclical(1:end-1,1));
autocorrelations(2,1)=corr(phase_ag07_delta_y(2:end,1),phase_ag07_delta_y(1:end-1,1));
correlations=corr(ycyclical(:,1),ycyclical(:,2:end));

phase_ag07_moments = [standard_devs(1,1), standard_dev_first_diff, ...
    relative_standard_devs(2), relative_standard_devs(3), ...
    relative_standard_devs(4), autocorrelations(1,1), ...
    autocorrelations(2,1), correlations(3), correlations(1), correlations(2)];
phase_ag07_seed = {case.seed};
phase_ag07_beta = beta;
phase_ag07_mexico = 1;
phase_ag07_periods = options_.periods;
phase_ag07_hp_lambda = {HP_LAMBDA};
phase_ag07_cyclical_rows = rows(ycyclical);
phase_ag07_cyclical_columns = columns(ycyclical);
phase_ag07_steady_state = oo_.steady_state;
phase_ag07_eigenvalues = oo_.dr.eigval;
save('-mat7-binary', '{OUTPUT_MAT}', ...
    'phase_ag07_moments', 'phase_ag07_seed', 'phase_ag07_beta', ...
    'phase_ag07_mexico', 'phase_ag07_periods', 'phase_ag07_hp_lambda', ...
    'phase_ag07_cyclical_rows', 'phase_ag07_cyclical_columns', ...
    'phase_ag07_static_residuals', 'phase_ag07_solve_tolf', ...
    'phase_ag07_check_eigenvalues', 'phase_ag07_determinacy_result', ...
    'phase_ag07_check_info', 'phase_ag07_unstable_eigenvalue_count', ...
    'phase_ag07_forward_variable_count', 'phase_ag07_steady_state', ...
    'phase_ag07_eigenvalues');
'''


def generate_model_text(case: Case) -> tuple[str, dict[str, Any]]:
    source = _source_text()
    if source.count(SOURCE_BETA_LINE) != 1:
        raise RuntimeError("source beta anchor is not unique")
    if source.count(TAIL_ANCHOR) != 1:
        raise RuntimeError("source Figure 3 tail anchor is not unique")
    prefix = source[: source.index(TAIL_ANCHOR)]
    prefix_hash = sha256_bytes(prefix.encode("utf-8"))
    if prefix_hash != EXPECTED_MODEL_PREFIX_SHA256:
        raise RuntimeError(f"source prefix hash mismatch: {prefix_hash}")
    replaced = prefix.replace(SOURCE_BETA_LINE, BRANCH_BETA_TEXT[case.branch], 1)
    generated = replaced.rstrip() + "\n" + generated_tail(case)
    return generated, {
        "case": asdict(case),
        "case_id": case.case_id,
        "source_sha256": SOURCE_SHA256,
        "preserved_prefix_sha256_before_beta_replacement": prefix_hash,
        "beta_replacement": {
            "from": SOURCE_BETA_LINE,
            "to": BRANCH_BETA_TEXT[case.branch],
        },
        "tail_replaced_from_anchor": TAIL_ANCHOR.strip(),
        "allowed_changes": [
            "select frozen beta branch",
            "remove Figure 3 and plotting work",
            "inject Octave RNG states immediately before Table 5 simulation",
            "normalize Dynare 5 Octave workspace rows to columns",
            "retain source Table 5 transformations and export structured evidence",
        ],
    }


def source_to_generated_diff(case: Case, generated: str) -> str:
    return "".join(
        difflib.unified_diff(
            _source_text().splitlines(keepends=True),
            generated.splitlines(keepends=True),
            fromfile=f"source/{MODEL_FILENAME}",
            tofile=f"generated/{case.case_id}/{MODEL_FILENAME}",
        )
    )


def validate_generated_text(case: Case, generated: str) -> dict[str, Any]:
    source = _source_text()
    source_prefix = source[: source.index(TAIL_ANCHOR)]
    generated_prefix = generated[: generated.index("// Generated Table 5 diagnostic tail")]
    expected_prefix = source_prefix.replace(
        SOURCE_BETA_LINE, BRANCH_BETA_TEXT[case.branch], 1
    ).rstrip() + "\n\n\n"
    checks = {
        "prefix_only_beta_change": generated_prefix == expected_prefix,
        "source_beta_absent_for_paper_branch": (
            case.branch != "paper_beta_0p98" or SOURCE_BETA_LINE not in generated_prefix
        ),
        "figure3_absent": "replicate Figure 3" not in generated,
        "plotting_absent": "figure('Name'" not in generated,
        "single_simulation": generated.count("stoch_simul(") == 1,
        "periods_frozen": f"periods={PERIODS}" in generated,
        "hp_lambda_frozen": f"sample_hp_filter([log_y_nonstationary log_c_nonstationary log_i_nonstationary phase_ag07_nx],{HP_LAMBDA})" in generated,
        "mexico_shocks_frozen": "stderr 2.81/100" in generated and "stderr 0.48/100" in generated,
        "canada_shocks_absent": "stderr 0.88/100" not in generated and "stderr 0.78/100" not in generated,
        "seed_immediately_before_simulation": (
            f"rand('state', {case.seed});\nrandn('state', {case.seed});\nstoch_simul("
            in generated
        ),
        "octave_orientation_normalized": all(
            f"phase_ag07_{name} = transpose({name});" in generated
            for name in ("g", "log_y", "log_c", "log_i", "delta_y", "nx")
        ),
        "structured_export_present": f"save('-mat7-binary', '{OUTPUT_MAT}'" in generated,
    }
    return {**checks, "accepted": all(checks.values())}


def validate_generated_preprocessor(case_dir: Path) -> dict[str, Any]:
    command = [
        str(DYNARE_PREPROCESSOR),
        MODEL_FILENAME,
        "mexext=mex",
        "matlabroot=/usr",
    ]
    try:
        completed = subprocess.run(
            command,
            cwd=case_dir,
            check=False,
            capture_output=True,
            text=True,
            timeout=30,
        )
        timed_out = False
    except subprocess.TimeoutExpired as exc:
        completed = subprocess.CompletedProcess(
            command,
            124,
            stdout=exc.stdout.decode() if isinstance(exc.stdout, bytes) else (exc.stdout or ""),
            stderr=exc.stderr.decode() if isinstance(exc.stderr, bytes) else (exc.stderr or ""),
        )
        timed_out = True
    stdout_path = case_dir / "dynare_preprocessor_stdout.log"
    stderr_path = case_dir / "dynare_preprocessor_stderr.log"
    stdout_path.write_text(completed.stdout, encoding="utf-8")
    stderr_path.write_text(completed.stderr, encoding="utf-8")
    result = {
        "command": command,
        "returncode": completed.returncode,
        "timed_out": timed_out,
        "stdout_path": repo_path(stdout_path),
        "stderr_path": repo_path(stderr_path),
        "no_octave_or_model_execution": True,
    }
    result["accepted"] = not timed_out and completed.returncode == 0
    return result


def build_static_artifacts(output_dir: Path) -> dict[str, Any]:
    output_dir = output_dir.resolve()
    if output_dir.exists():
        raise FileExistsError(f"static output already exists: {output_dir}")
    if SOURCE_MODEL.parent.resolve() == output_dir or SOURCE_MODEL.parent.resolve() in output_dir.parents:
        raise ValueError("generated output must not be inside retrieved source directory")
    output_dir.mkdir(parents=True)
    provenance = verify_sources()
    records: dict[str, Any] = {}
    validations: dict[str, Any] = {}
    generated_root = output_dir / "generated_models"
    for case in all_cases():
        case_dir = generated_root / case.case_id
        case_dir.mkdir(parents=True)
        text, record = generate_model_text(case)
        validation = validate_generated_text(case, text)
        if not validation["accepted"]:
            raise RuntimeError(f"generated model validation failed: {case.case_id}")
        model_path = case_dir / MODEL_FILENAME
        model_path.write_text(text, encoding="utf-8")
        diff_path = case_dir / "source_to_generated.diff"
        diff_path.write_text(source_to_generated_diff(case, text), encoding="utf-8")
        preprocessor_validation = validate_generated_preprocessor(case_dir)
        if not preprocessor_validation["accepted"]:
            raise RuntimeError(f"generated model preprocessing failed: {case.case_id}")
        record.update(
            {
                "generated_model_path": repo_path(model_path),
                "generated_model_sha256": sha256_file(model_path),
                "diff_path": repo_path(diff_path),
                "diff_sha256": sha256_file(diff_path),
                "preprocessor_validation": preprocessor_validation,
            }
        )
        records[case.case_id] = record
        validations[case.case_id] = validation
    graph = validate_case_graph()
    static_validation = {
        "schema_version": "aguiar_gopinath_table5_static_validation.v1",
        "source_hashes_pass": True,
        "case_graph": graph,
        "generated_case_count": len(records),
        "all_generated_allowlist_checks_pass": all(
            row["accepted"] for row in validations.values()
        ),
        "all_generated_preprocessor_checks_pass": all(
            row["preprocessor_validation"]["accepted"] for row in records.values()
        ),
        "no_model_execution": True,
    }
    static_validation["accepted"] = bool(
        graph["accepted"]
        and len(records) == 20
        and static_validation["all_generated_allowlist_checks_pass"]
        and static_validation["all_generated_preprocessor_checks_pass"]
    )
    write_json(output_dir / "case_graph.json", {
        "all_cases": [asdict(case) | {"case_id": case.case_id} for case in all_cases()],
        "preflight_cases": [asdict(case) | {"case_id": case.case_id} for case in preflight_cases()],
        "remaining_cases": [asdict(case) | {"case_id": case.case_id} for case in remaining_cases()],
    })
    write_json(output_dir / "static_validation.json", static_validation)
    manifest = {
        "schema_version": "aguiar_gopinath_table5_static_manifest.v1",
        "status": "static_generated_copies_validated_no_model_execution",
        "command": [sys.executable, *sys.argv],
        "plan_path": PLAN_PATH,
        "plan_sha256": PLAN_SHA256,
        "contract_path": CONTRACT_PATH,
        "contract_sha256": CONTRACT_SHA256,
        "source_provenance": provenance,
        "implementation_path": repo_path(IMPLEMENTATION_PATH),
        "implementation_sha256": sha256_file(IMPLEMENTATION_PATH),
        "focused_test_path": repo_path(FOCUSED_TEST_PATH),
        "focused_test_sha256": sha256_file(FOCUSED_TEST_PATH),
        "generated_records": records,
        "case_graph_sha256": sha256_file(output_dir / "case_graph.json"),
        "static_validation_sha256": sha256_file(output_dir / "static_validation.json"),
        "runtime_environment_expected": {
            "octave": "6.4.0",
            "dynare": "5.0",
            "dynare_matlab_path": str(DYNARE_MATLAB),
            "cpu_only": True,
            "timeout_seconds_per_process": TIMEOUT_SECONDS,
        },
        "nonclaim": "generated-copy and no-model checks only; no numerical or scientific runtime result",
    }
    write_json(output_dir / "static_manifest.json", manifest)
    return {"manifest": manifest, "validation": static_validation}


def _scalar(loaded: Mapping[str, Any], key: str) -> float:
    return float(np.asarray(loaded[key]).squeeze())


def load_runtime_payload(mat_path: Path, case: Case, returncode: int) -> dict[str, Any]:
    loaded = loadmat(mat_path, squeeze_me=True)
    moments = np.asarray(loaded["phase_ag07_moments"], dtype=float).reshape(-1)
    residuals = np.asarray(loaded["phase_ag07_static_residuals"], dtype=float).reshape(-1)
    eigvals = np.asarray(loaded["phase_ag07_check_eigenvalues"], dtype=complex).reshape(-1)
    payload = {
        "schema_version": "aguiar_gopinath_table5_process_payload.v1",
        "case_id": case.case_id,
        "branch": case.branch,
        "expected_seed": case.seed,
        "observed_seed": int(_scalar(loaded, "phase_ag07_seed")),
        "expected_beta": case.beta,
        "observed_beta": _scalar(loaded, "phase_ag07_beta"),
        "country": "mexico" if int(_scalar(loaded, "phase_ag07_mexico")) == 1 else "not_mexico",
        "periods": int(_scalar(loaded, "phase_ag07_periods")),
        "hp_lambda": int(_scalar(loaded, "phase_ag07_hp_lambda")),
        "cyclical_shape": [
            int(_scalar(loaded, "phase_ag07_cyclical_rows")),
            int(_scalar(loaded, "phase_ag07_cyclical_columns")),
        ],
        "moments": dict(zip(MOMENT_KEYS, (float(value) for value in moments), strict=True)),
        "static_residuals": [float(value) for value in residuals],
        "max_abs_static_residual": float(np.max(np.abs(residuals))),
        "solve_tolf": _scalar(loaded, "phase_ag07_solve_tolf"),
        "determinacy_result": int(_scalar(loaded, "phase_ag07_determinacy_result")),
        "check_info": np.asarray(loaded["phase_ag07_check_info"]).tolist(),
        "unstable_eigenvalue_count": int(_scalar(loaded, "phase_ag07_unstable_eigenvalue_count")),
        "forward_variable_count": int(_scalar(loaded, "phase_ag07_forward_variable_count")),
        "check_eigenvalues": [[float(value.real), float(value.imag)] for value in eigvals],
        "steady_state_finite": bool(np.all(np.isfinite(np.asarray(loaded["phase_ag07_steady_state"], dtype=float)))),
        "process_returncode": returncode,
    }
    return payload


def validate_runtime_payload(case: Case, payload: Mapping[str, Any]) -> dict[str, Any]:
    moments = payload.get("moments", {})
    residual = float(payload.get("max_abs_static_residual", math.inf))
    tolerance = float(payload.get("solve_tolf", math.nan))
    checks = {
        "case_id_match": payload.get("case_id") == case.case_id,
        "branch_match": payload.get("branch") == case.branch,
        "seed_match": payload.get("observed_seed") == case.seed,
        "beta_match": math.isclose(float(payload.get("observed_beta", math.nan)), case.beta, rel_tol=0, abs_tol=1e-14),
        "country_match": payload.get("country") == "mexico",
        "periods_match": payload.get("periods") == PERIODS,
        "hp_lambda_match": payload.get("hp_lambda") == HP_LAMBDA,
        "cyclical_shape_match": payload.get("cyclical_shape") == [PERIODS, 4],
        "moment_inventory_match": isinstance(moments, Mapping) and set(moments) == set(MOMENT_KEYS),
        "moments_finite": isinstance(moments, Mapping) and all(math.isfinite(float(value)) for value in moments.values()),
        "steady_state_finite": payload.get("steady_state_finite") is True,
        "residual_tolerance_finite_positive": math.isfinite(tolerance) and tolerance > 0,
        "static_residual_pass": math.isfinite(residual) and math.isfinite(tolerance) and residual <= tolerance,
        "determinacy_pass": (
            payload.get("determinacy_result") == 1
            and payload.get("unstable_eigenvalue_count") == payload.get("forward_variable_count")
        ),
        "process_returncode_zero": payload.get("process_returncode") == 0,
    }
    return {**checks, "accepted": all(checks.values())}


def octave_command(work_dir: Path) -> list[str]:
    runtime_dir = Path("/tmp") / f"aguiar-gopinath-table5-{work_dir.name}"
    expression = (
        f"setenv('XDG_RUNTIME_DIR','{runtime_dir}'); "
        f"addpath('{DYNARE_MATLAB}'); "
        f"dynare {MODEL_FILENAME} noclearall nograph nointeractive nolog"
    )
    return [str(OCTAVE), "--no-gui", "--quiet", "--eval", expression]


def run_case(case: Case, generated_root: Path, output_root: Path) -> dict[str, Any]:
    work_dir = output_root / case.case_id
    if work_dir.exists():
        raise FileExistsError(f"case directory already exists: {work_dir}")
    shutil.copytree(generated_root / case.case_id, work_dir)
    command = octave_command(work_dir)
    started = time.monotonic()
    try:
        completed = subprocess.run(
            command,
            cwd=work_dir,
            check=False,
            capture_output=True,
            text=True,
            timeout=TIMEOUT_SECONDS,
            env={**os.environ, "CUDA_VISIBLE_DEVICES": "-1"},
        )
        timed_out = False
    except subprocess.TimeoutExpired as exc:
        completed = subprocess.CompletedProcess(
            command,
            124,
            stdout=exc.stdout.decode() if isinstance(exc.stdout, bytes) else (exc.stdout or ""),
            stderr=exc.stderr.decode() if isinstance(exc.stderr, bytes) else (exc.stderr or ""),
        )
        timed_out = True
    wall_time = time.monotonic() - started
    stdout_path = work_dir / "octave_stdout.log"
    stderr_path = work_dir / "octave_stderr.log"
    stdout_path.write_text(completed.stdout, encoding="utf-8")
    stderr_path.write_text(completed.stderr, encoding="utf-8")
    record = {
        "schema_version": "aguiar_gopinath_table5_process_record.v1",
        "case": asdict(case),
        "case_id": case.case_id,
        "command": command,
        "process_returncode": completed.returncode,
        "timed_out": timed_out,
        "wall_time_seconds": wall_time,
        "timeout_seconds": TIMEOUT_SECONDS,
        "work_dir": repo_path(work_dir),
        "generated_model_sha256": sha256_file(work_dir / MODEL_FILENAME),
        "stdout_path": repo_path(stdout_path),
        "stderr_path": repo_path(stderr_path),
    }
    write_json(work_dir / "process_record.json", record)
    if timed_out:
        raise RuntimeError(f"timeout veto: {case.case_id}")
    if completed.returncode != 0:
        raise RuntimeError(f"process exit veto: {case.case_id}")
    mat_path = work_dir / OUTPUT_MAT
    if not mat_path.is_file():
        raise RuntimeError(f"missing output veto: {case.case_id}")
    payload = load_runtime_payload(mat_path, case, completed.returncode)
    validation = validate_runtime_payload(case, payload)
    write_json(work_dir / "runtime_payload.json", payload)
    write_json(work_dir / "runtime_validation.json", validation)
    record.update(
        {
            "mat_sha256": sha256_file(mat_path),
            "runtime_payload_sha256": sha256_file(work_dir / "runtime_payload.json"),
            "runtime_validation_sha256": sha256_file(work_dir / "runtime_validation.json"),
            "runtime_validation_accepted": validation["accepted"],
        }
    )
    write_json(work_dir / "process_record.json", record)
    if not validation["accepted"]:
        raise RuntimeError(f"runtime numerical veto: {case.case_id}")
    return payload


def summarize_values(values: Sequence[float]) -> dict[str, float]:
    array = np.asarray(values, dtype=float)
    if array.size != 10 or not np.all(np.isfinite(array)):
        raise ValueError("summary requires ten finite paired-seed values")
    mean = float(np.mean(array))
    sd = float(np.std(array, ddof=1))
    se = sd / math.sqrt(array.size)
    critical = float(student_t.ppf(0.975, df=array.size - 1))
    return {
        "mean": mean,
        "sd": sd,
        "se": se,
        "ci95_low": mean - critical * se,
        "ci95_high": mean + critical * se,
    }


def compatibility_label(summary: Mapping[str, float], paper_value: float) -> str:
    paper_low = paper_value - 0.005
    paper_high = paper_value + 0.005
    ci_low = summary["ci95_low"]
    ci_high = summary["ci95_high"]
    if ci_low >= paper_low and ci_high < paper_high:
        return "compatible"
    if ci_high < paper_low or ci_low >= paper_high:
        return "discrepant"
    return "monte_carlo_inconclusive"


def summarize_runtime(payloads: Mapping[str, Mapping[str, Any]]) -> dict[str, Any]:
    expected_ids = {case.case_id for case in all_cases()}
    if set(payloads) != expected_ids:
        raise ValueError("runtime payload inventory does not match frozen graph")
    branch_rows: dict[str, Any] = {}
    classification_rows: list[dict[str, Any]] = []
    for branch in BRANCH_BETAS:
        branch_rows[branch] = {}
        for key in MOMENT_KEYS:
            values = [
                float(payloads[Case(branch, seed).case_id]["moments"][key])
                for seed in SEEDS
            ]
            summary = summarize_values(values)
            classification = compatibility_label(summary, PAPER_TARGETS[key])
            branch_rows[branch][key] = {
                "seed_values": values,
                **summary,
                "paper_value": PAPER_TARGETS[key],
                "paper_rounding_interval": [PAPER_TARGETS[key] - 0.005, PAPER_TARGETS[key] + 0.005],
                "role": "fitted_calibration_check" if key in FITTED_KEYS else "diagnostic",
                "classification": classification,
            }
            classification_rows.append(
                {
                    "branch": branch,
                    "moment": key,
                    "role": "fitted_calibration_check" if key in FITTED_KEYS else "diagnostic",
                    "paper_value": PAPER_TARGETS[key],
                    **summary,
                    "classification": classification,
                }
            )
    paired_deltas: dict[str, Any] = {}
    for key in MOMENT_KEYS:
        values = [
            float(payloads[Case("code_beta_1_over_1p02", seed).case_id]["moments"][key])
            - float(payloads[Case("paper_beta_0p98", seed).case_id]["moments"][key])
            for seed in SEEDS
        ]
        paired_deltas[key] = {"seed_values": values, **summarize_values(values)}
    return {
        "schema_version": "aguiar_gopinath_table5_runtime_result.v1",
        "status": "numerically_valid_simulated_comparator_complete",
        "process_inventory_pass": True,
        "all_runtime_vetoes_pass": True,
        "branch_moment_summaries": branch_rows,
        "paired_code_minus_paper_beta_deltas": paired_deltas,
        "classification_rows": classification_rows,
        "nonclaims": [
            "simulation is not the paper theoretical-moment object",
            "fitted rows are calibration checks not independent validation",
            "interval classification is diagnostic not proof of exact replication",
            "no GMM data decomposition paper-error universal-capability or product claim",
        ],
    }


def _write_csv(path: Path, rows: Sequence[Mapping[str, Any]]) -> None:
    if not rows:
        path.write_text("", encoding="utf-8")
        return
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def git_value(*args: str) -> str | None:
    try:
        completed = subprocess.run(
            ["git", *args], cwd=ROOT, check=True, capture_output=True, text=True
        )
    except (OSError, subprocess.CalledProcessError):
        return None
    return completed.stdout.strip() or None


def write_partial_manifest(
    output_dir: Path,
    attempted: Sequence[str],
    accepted: Sequence[str],
    failure: str,
    started: float,
) -> None:
    write_json(
        output_dir / "partial_run_manifest.json",
        {
            "schema_version": "aguiar_gopinath_table5_partial_manifest.v1",
            "status": "stopped_on_first_veto",
            "attempted_case_ids": list(attempted),
            "accepted_case_ids": list(accepted),
            "failure": failure,
            "wall_time_seconds": time.monotonic() - started,
            "expansion_started": len(attempted) > 2,
            "process_budget": 20,
            "no_retry": True,
        },
    )


def run_authorized_full(output_dir: Path, execute_models: bool) -> int:
    if not execute_models:
        raise PermissionError("model execution is disarmed; --execute-models is required")
    if os.environ.get("CUDA_VISIBLE_DEVICES") != "-1":
        raise RuntimeError("CUDA_VISIBLE_DEVICES=-1 must be set before startup")
    if output_dir.exists():
        raise FileExistsError(f"runtime output already exists: {output_dir}")
    started = time.monotonic()
    static_root = output_dir / "static_substrate"
    static = build_static_artifacts(static_root)
    if not static["validation"]["accepted"]:
        raise RuntimeError("static substrate veto")
    attempted: list[str] = []
    accepted: list[str] = []
    payloads: dict[str, Mapping[str, Any]] = {}
    preflight_root = output_dir / "preflight"
    try:
        for case in preflight_cases():
            attempted.append(case.case_id)
            payloads[case.case_id] = run_case(
                case, static_root / "generated_models", preflight_root
            )
            accepted.append(case.case_id)
    except RuntimeError as exc:
        write_partial_manifest(output_dir, attempted, accepted, str(exc), started)
        raise
    preflight_certificate = {
        "schema_version": "aguiar_gopinath_table5_preflight_certificate.v1",
        "accepted": len(accepted) == 2,
        "case_ids": accepted,
        "payload_sha256": {
            case_id: sha256_bytes(canonical_json_bytes(payloads[case_id]))
            for case_id in accepted
        },
        "expansion_authorized_by_same_frozen_command": True,
        "nonclaim": "one paired seed is a numerical preflight only",
    }
    write_json(output_dir / "preflight_certificate.json", preflight_certificate)
    if not preflight_certificate["accepted"]:
        raise RuntimeError("preflight certificate veto")
    remaining_root = output_dir / "remaining"
    try:
        for case in remaining_cases():
            attempted.append(case.case_id)
            payloads[case.case_id] = run_case(
                case, static_root / "generated_models", remaining_root
            )
            accepted.append(case.case_id)
    except RuntimeError as exc:
        write_partial_manifest(output_dir, attempted, accepted, str(exc), started)
        raise
    result = summarize_runtime(payloads)
    write_json(output_dir / "runtime_result.json", result)
    _write_csv(output_dir / "moment_classification.csv", result["classification_rows"])
    artifact_names = (
        "preflight_certificate.json",
        "runtime_result.json",
        "moment_classification.csv",
    )
    manifest = {
        "schema_version": "aguiar_gopinath_table5_run_manifest.v1",
        "status": "complete_all_20_processes_numerically_valid",
        "git_commit": git_value("rev-parse", "HEAD"),
        "git_status_short": git_value("status", "--short"),
        "command": [sys.executable, *sys.argv],
        "environment": {
            "python": sys.version,
            "platform": platform.platform(),
            "octave_expected": "6.4.0",
            "dynare_expected": "5.0",
            "dynare_matlab_path": str(DYNARE_MATLAB),
            "cuda_visible_devices": os.environ.get("CUDA_VISIBLE_DEVICES"),
            "cpu_only_intentional": os.environ.get("CUDA_VISIBLE_DEVICES") == "-1",
        },
        "paired_seeds": list(SEEDS),
        "processes_attempted": len(attempted),
        "processes_accepted": len(accepted),
        "preflight_processes": 2,
        "conditional_remaining_processes": 18,
        "one_process_at_a_time": True,
        "timeout_seconds_per_process": TIMEOUT_SECONDS,
        "periods_per_process": PERIODS,
        "hp_lambda": HP_LAMBDA,
        "data_version": "published Table 5 panel A specification 1 printed values; no empirical dataset executed",
        "wall_time_seconds": time.monotonic() - started,
        "output_dir": repo_path(output_dir),
        "plan_path": PLAN_PATH,
        "plan_sha256": PLAN_SHA256,
        "contract_path": CONTRACT_PATH,
        "contract_sha256": CONTRACT_SHA256,
        "source_model_sha256": SOURCE_SHA256,
        "paper_sha256": PAPER_SHA256,
        "implementation_path": repo_path(IMPLEMENTATION_PATH),
        "implementation_sha256": sha256_file(IMPLEMENTATION_PATH),
        "focused_test_path": repo_path(FOCUSED_TEST_PATH),
        "focused_test_sha256": sha256_file(FOCUSED_TEST_PATH),
        "artifact_sha256": {
            name: sha256_file(output_dir / name) for name in artifact_names
        },
        "all_runtime_vetoes_pass": True,
        "scientific_nonclaim": "numerically valid finite-simulation comparator, not exact paper theoretical-moment or GMM/data replication",
    }
    write_json(output_dir / "run_manifest.json", manifest)
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("static", "full"), default="static")
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--execute-models", action="store_true")
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    args = parse_args(argv)
    if args.mode == "static":
        if args.execute_models:
            raise ValueError("--execute-models is invalid in static mode")
        result = build_static_artifacts(args.output_dir)
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0 if result["validation"]["accepted"] else 1
    return run_authorized_full(args.output_dir, args.execute_models)


if __name__ == "__main__":
    raise SystemExit(main())
