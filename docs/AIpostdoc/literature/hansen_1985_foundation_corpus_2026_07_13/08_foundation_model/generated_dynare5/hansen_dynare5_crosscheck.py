#!/usr/bin/env python3
"""Generated-copy Dynare 5 cross-check for the Hansen (1985) pilot."""

from __future__ import annotations

import argparse
import csv
import hashlib
import importlib.util
import json
import math
import os
import platform
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

import numpy as np
import scipy
from scipy import io as scipy_io


HERE = Path(__file__).resolve().parent
IMPLEMENTATION_PATH = Path(__file__).resolve()
FOCUSED_TEST_PATH = HERE / "test_hansen_dynare5_crosscheck.py"
FOUNDATION_DIR = HERE.parent
CORPUS_DIR = FOUNDATION_DIR.parent
ROOT = HERE.parents[5]
SOURCE_DIR = CORPUS_DIR / "03_code_and_replication_sources"
SOURCE_MODEL = SOURCE_DIR / "Hansen_1985.mod"
SOURCE_HELPER = SOURCE_DIR / "get_simul_replications.m"
REFERENCE_PATH = FOUNDATION_DIR / "generated_reference" / "hansen_first_order_reconstruction.py"
PHASE03_SEED_MANIFEST = (
    FOUNDATION_DIR
    / "runs"
    / "phase03_first_order_cpu_2026_07_13"
    / "full"
    / "seed_manifest.json"
)
PHASE03_RUN_MANIFEST = PHASE03_SEED_MANIFEST.with_name("run_manifest.json")
PLAN_PATH = "docs/plans/audit_replicate_fresh_paper_pilot_phase04_hansen_dynare5_same_object_crosscheck_2026_07_13.md"
RESULT_PATH = "docs/AIpostdoc/results/audit_replicate_fresh_paper_pilot_phase04_hansen_dynare5_same_object_crosscheck_2026_07_13.md"
DYNARE_MATLAB = Path("/usr/lib/dynare/matlab")
OCTAVE = Path("/usr/bin/octave")
SOURCE_HASHES = {
    "model": "e2ce4e5faf0ce7392299c5636fe6222576fb8ca8c75b2799a8937011c642dcc3",
    "helper": "656f76aff86f3f3738853b589df5f17cd102d8962e86f02ca81e234d5a823280",
}
PHASE03_REFERENCE_SHA256 = "51b689183742b26142756712bd69de011dc77909d26765ea6ffd49d543bb8284"
MODEL_NAMES = {"divisible": "h85_div", "indivisible": "h85_ind"}
PATH_TOLERANCE = 1e-8
SHIFT_TOLERANCE = 1e-10
HP_TOLERANCE = 1e-8
SCIENTIFIC_ARTIFACTS = (
    "source_transformations.json",
    "environment.json",
    "shock_manifest.json",
    "dynare_policy.json",
    "measurement_classification.json",
    "raw_paths.npz",
    "raw_replication_moments.jsonl",
    "table1_crosscheck.csv",
    "capital_timing_diagnostic.csv",
    "validation_report.json",
    "decision_table.md",
    "post_run_red_team.md",
    "deterministic_rerun_comparison.json",
)
RERUN_SCIENTIFIC_PAYLOADS = (
    "source_transformations.json",
    "environment.json",
    "shock_manifest.json",
    "dynare_policy.json",
    "measurement_classification.json",
    "raw_paths.npz",
    "raw_replication_moments.jsonl",
    "table1_crosscheck.csv",
    "capital_timing_diagnostic.csv",
)
RERUN_COMPARISON_ARTIFACT = "deterministic_rerun_comparison.json"


def _load_reference() -> Any:
    spec = importlib.util.spec_from_file_location("hansen_phase03_reference", REFERENCE_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load reference module: {REFERENCE_PATH}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def sha256_bytes(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def canonical_json_bytes(value: Any) -> bytes:
    return (json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n").encode("utf-8")


def write_json(path: Path, value: Any) -> None:
    path.write_bytes(canonical_json_bytes(value))


def jsonable(value: Any) -> Any:
    if isinstance(value, np.ndarray):
        if np.iscomplexobj(value):
            return {
                "real": np.asarray(value.real).tolist(),
                "imag": np.asarray(value.imag).tolist(),
            }
        return value.tolist()
    if isinstance(value, (np.floating, np.integer, np.bool_)):
        return value.item()
    if isinstance(value, complex):
        return {"real": value.real, "imag": value.imag}
    if isinstance(value, dict):
        return {str(key): jsonable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [jsonable(item) for item in value]
    return value


def phase04_implementation_provenance() -> dict[str, Any]:
    return {
        "implementation_path": str(IMPLEMENTATION_PATH.relative_to(ROOT)),
        "implementation_sha256": sha256_file(IMPLEMENTATION_PATH),
        "focused_test_path": str(FOCUSED_TEST_PATH.relative_to(ROOT)),
        "focused_test_sha256": sha256_file(FOCUSED_TEST_PATH),
    }


def verify_phase03_reference() -> dict[str, Any]:
    observed = sha256_file(REFERENCE_PATH)
    manifest = json.loads(PHASE03_RUN_MANIFEST.read_text(encoding="utf-8"))
    manifest_declared = manifest.get("implementation_sha256")
    passed = observed == PHASE03_REFERENCE_SHA256 == manifest_declared
    if not passed:
        raise RuntimeError(
            "reviewed Phase 03 reference implementation hash mismatch: "
            f"expected={PHASE03_REFERENCE_SHA256}, observed={observed}, "
            f"manifest_declared={manifest_declared}"
        )
    return {
        "reference_path": str(REFERENCE_PATH.relative_to(ROOT)),
        "expected_implementation_sha256": PHASE03_REFERENCE_SHA256,
        "observed_implementation_sha256": observed,
        "reviewed_run_manifest_path": str(PHASE03_RUN_MANIFEST.relative_to(ROOT)),
        "reviewed_run_manifest_sha256": sha256_file(PHASE03_RUN_MANIFEST),
        "reviewed_run_manifest_declared_implementation_sha256": manifest_declared,
        "implementation_hash_pass": passed,
    }


# Refuse to import a silently drifted comparator.
PHASE03_REFERENCE_PROVENANCE = verify_phase03_reference()
REFERENCE = _load_reference()


def compare_deterministic_payload_hashes(
    first_hashes: dict[str, str], rerun_hashes: dict[str, str]
) -> dict[str, Any]:
    expected = set(RERUN_SCIENTIFIC_PAYLOADS)
    first_names = set(first_hashes)
    rerun_names = set(rerun_hashes)
    missing_from_first = sorted(expected - first_names)
    missing_from_rerun = sorted(expected - rerun_names)
    unexpected_in_first = sorted(first_names - expected)
    unexpected_in_rerun = sorted(rerun_names - expected)
    comparisons = {
        name: {
            "first_sha256": first_hashes.get(name),
            "rerun_sha256": rerun_hashes.get(name),
            "match": first_hashes.get(name) == rerun_hashes.get(name)
            and name in first_hashes
            and name in rerun_hashes,
        }
        for name in RERUN_SCIENTIFIC_PAYLOADS
    }
    passed = (
        not missing_from_first
        and not missing_from_rerun
        and not unexpected_in_first
        and not unexpected_in_rerun
        and all(item["match"] for item in comparisons.values())
    )
    return {
        "compared_artifact_count": len(comparisons),
        "matching_artifact_count": sum(item["match"] for item in comparisons.values()),
        "missing_from_first": missing_from_first,
        "missing_from_rerun": missing_from_rerun,
        "unexpected_in_first": unexpected_in_first,
        "unexpected_in_rerun": unexpected_in_rerun,
        "artifact_comparisons": comparisons,
        "deterministic_rerun_scientific_hashes_pass": passed,
    }


def verify_sources() -> dict[str, Any]:
    observed = {
        "model": sha256_file(SOURCE_MODEL),
        "helper": sha256_file(SOURCE_HELPER),
    }
    if observed != SOURCE_HASHES:
        raise RuntimeError(f"retrieved source hash mismatch: {observed}")
    return {
        "retrieved_originals_immutable": True,
        "source_paths": {
            "model": str(SOURCE_MODEL.relative_to(ROOT)),
            "helper": str(SOURCE_HELPER.relative_to(ROOT)),
        },
        "source_sha256": observed,
    }


def generate_model_text(source_text: str, branch: str) -> tuple[str, dict[str, Any]]:
    if branch not in MODEL_NAMES:
        raise ValueError(f"unknown branch: {branch}")
    macro_old = "@#define indivisible_labor=1"
    macro_new = f"@#define indivisible_labor={1 if branch == 'indivisible' else 0}"
    if source_text.count(macro_old) != 1:
        raise RuntimeError("pinned model macro anchor is not unique")
    cut_anchor = "\ncheck;\nsteady;\nstoch_simul"
    if source_text.count(cut_anchor) != 1:
        raise RuntimeError("pinned model execution-tail anchor is not unique")
    prefix = source_text[: source_text.index(cut_anchor)].replace(macro_old, macro_new)
    suffix = r'''

// Generated Phase 04 tail. The retrieved original remains unchanged.
check;
steady;
phase04_check_options = options_;
phase04_check_options.noprint = 1;
[phase04_check_eigenvalues, phase04_determinacy_result, phase04_check_info] = ...
    check(M_, phase04_check_options, oo_);
phase04_nsfwrd = M_.nsfwrd;
phase04_unstable_eigenvalue_count = sum(abs(phase04_check_eigenvalues) > 1+1e-6);
phase04_level_steady = oo_.steady_state;
stoch_simul(order=1, irf=0, loglinear, nomoments, noprint);

phase04_shocks = dlmread('phase04_shocks.csv', ',');
phase04_periods = rows(phase04_shocks);
phase04_replications = columns(phase04_shocks);
phase04_sim_options = options_;
phase04_sim_options.order = 1;
phase04_sim_options.loglinear = 1;
phase04_sim_options.logged_steady_state = 1;
phase04_paths = zeros(M_.endo_nbr, phase04_periods+1, phase04_replications);
for phase04_j = 1:phase04_replications
    phase04_paths(:,:,phase04_j) = simult_(M_, phase04_sim_options, oo_.dr.ys, oo_.dr, phase04_shocks(:,phase04_j), 1);
end

phase04_zero_shocks = zeros(4, M_.exo_nbr);
phase04_zero_path = simult_(M_, phase04_sim_options, oo_.dr.ys, oo_.dr, phase04_zero_shocks, 1);
phase04_first_shock = zeros(4, M_.exo_nbr);
phase04_first_shock(1,1) = sigma_eps;
phase04_first_impulse = simult_(M_, phase04_sim_options, oo_.dr.ys, oo_.dr, phase04_first_shock, 1);
phase04_second_shock = zeros(4, M_.exo_nbr);
phase04_second_shock(2,1) = sigma_eps;
phase04_second_impulse = simult_(M_, phase04_sim_options, oo_.dr.ys, oo_.dr, phase04_second_shock, 1);

phase04_y_pos = strmatch('y', M_.endo_names, 'exact');
[phase04_hp_trend, phase04_hp_cycle] = sample_hp_filter(phase04_paths(phase04_y_pos,2:end,1)', 1600);

options_.periods = phase04_periods;
options_.simul_replic = phase04_replications;
phase04_output_dir = [M_.dname filesep 'Output'];
if ~exist(phase04_output_dir, 'dir')
    mkdir(phase04_output_dir);
end
phase04_binary_path = [M_.dname filesep 'Output' filesep M_.fname '_simul'];
phase04_fid = fopen(phase04_binary_path, 'w');
if phase04_fid < 3
    error('Cannot create generated helper compatibility file');
end
for phase04_j = 1:phase04_replications
    fwrite(phase04_fid, phase04_paths(:,2:end,phase04_j), 'float64');
end
fclose(phase04_fid);
phase04_helper_paths = NaN(size(phase04_paths(:,2:end,:)));
phase04_helper_status = 0;
phase04_helper_error = '';
try
    phase04_helper_paths = get_simul_replications(M_, options_);
    phase04_helper_status = 1;
catch phase04_helper_exception
    phase04_helper_error = phase04_helper_exception.message;
end

phase04_dr_ys = oo_.dr.ys;
phase04_ghx = oo_.dr.ghx;
phase04_ghu = oo_.dr.ghu;
phase04_order_var = oo_.dr.order_var;
phase04_kstate = oo_.dr.kstate;
phase04_eigval = oo_.dr.eigval;
phase04_endo_names = M_.endo_names;
phase04_loglinear = phase04_sim_options.loglinear;
phase04_logged_steady_state = phase04_sim_options.logged_steady_state;
save('-mat7-binary', 'phase04_output.mat', 'phase04_paths', 'phase04_helper_paths', ...
     'phase04_helper_status', 'phase04_helper_error', ...
     'phase04_zero_path', 'phase04_first_impulse', 'phase04_second_impulse', ...
     'phase04_hp_cycle', 'phase04_hp_trend', 'phase04_dr_ys', ...
     'phase04_level_steady', 'phase04_ghx', 'phase04_ghu', ...
     'phase04_order_var', 'phase04_kstate', 'phase04_eigval', ...
     'phase04_check_eigenvalues', 'phase04_determinacy_result', ...
     'phase04_check_info', 'phase04_nsfwrd', ...
     'phase04_unstable_eigenvalue_count', ...
     'phase04_endo_names', 'phase04_loglinear', ...
     'phase04_logged_steady_state');
'''
    generated = prefix + suffix
    return generated, {
        "branch": branch,
        "source_sha256": sha256_bytes(source_text.encode("utf-8")),
        "macro_replacement": {"from": macro_old, "to": macro_new},
        "execution_tail_replaced_from_anchor": "check; steady; stoch_simul",
        "preserved_prefix_bytes_before_macro_replacement": len(source_text[: source_text.index(cut_anchor)].encode("utf-8")),
        "generated_tail_role": "fixed-shock direct simult export and helper compatibility witness",
    }


def draw_shocks(mode: str) -> tuple[np.ndarray, list[dict[str, Any]], tuple[int, ...], int, int]:
    if mode == "smoke":
        seeds = (REFERENCE.FULL_SEEDS[0],)
        replications = 2
    elif mode == "full":
        seeds = tuple(REFERENCE.FULL_SEEDS)
        replications = 100
    else:
        raise ValueError(f"unknown mode: {mode}")
    periods = 115
    batches = [REFERENCE._draw_primary_shocks(seed, replications, periods) for seed in seeds]
    shocks_by_path = np.concatenate(batches, axis=0)
    records: list[dict[str, Any]] = []
    offset = 0
    for seed, batch in zip(seeds, batches):
        records.append(
            {
                "seed": seed,
                "replications": replications,
                "periods": periods,
                "path_offset_zero_based": offset,
                "shock_array_sha256": sha256_bytes(batch.tobytes(order="C")),
                "paired_across_branches_and_implementations": True,
            }
        )
        offset += replications
    return shocks_by_path.T, records, seeds, replications, periods


def parse_names(value: Any) -> list[str]:
    array = np.asarray(value, dtype=object).reshape(-1)
    names: list[str] = []
    for item in array:
        if isinstance(item, np.ndarray):
            flat = np.asarray(item).reshape(-1)
            text = "".join(str(part) for part in flat)
        else:
            text = str(item)
        names.append(text.strip())
    return names


def ensure_path_cube(value: Any, replications: int) -> np.ndarray:
    array = np.asarray(value, dtype=float)
    if array.ndim == 2:
        array = array[:, :, np.newaxis]
    if array.ndim != 3 or array.shape[2] != replications:
        raise RuntimeError(f"unexpected path cube shape {array.shape}; expected {replications} replications")
    return array


def classify_measurement(paths: np.ndarray, zero_path: np.ndarray, dr_ys: np.ndarray, level_steady: np.ndarray) -> dict[str, Any]:
    dr_ys = np.asarray(dr_ys, dtype=float).reshape(-1)
    level_steady = np.asarray(level_steady, dtype=float).reshape(-1)
    zero_path = np.asarray(zero_path, dtype=float)
    log_level_score = float(np.max(np.abs(zero_path - dr_ys[:, np.newaxis])))
    direct_deviation_score = float(np.max(np.abs(zero_path)))
    steady_log_score = float(np.max(np.abs(dr_ys - np.log(level_steady))))
    level_score: float | None = None
    if np.all(zero_path > 0.0) and np.all(level_steady > 0.0):
        level_score = float(
            np.max(np.abs(np.log(zero_path / level_steady[:, np.newaxis])))
        )
    scores = {
        "log_levels": log_level_score,
        "log_deviations": direct_deviation_score,
        "levels": level_score,
    }
    finite_scores = {
        key: value
        for key, value in scores.items()
        if value is not None and math.isfinite(value)
    }
    classification = min(finite_scores, key=finite_scores.get)
    ordered = sorted(finite_scores.values())
    ambiguous = len(ordered) > 1 and abs(ordered[1] - ordered[0]) <= 1e-12
    return {
        "classification": classification,
        "ambiguous": ambiguous,
        "scores": scores,
        "dr_ys_vs_log_level_steady_max_abs": steady_log_score,
        "zero_path_shape": list(zero_path.shape),
        "saved_path_shape": list(paths.shape),
    }


def to_log_deviations(paths: np.ndarray, classification: str, dr_ys: np.ndarray, level_steady: np.ndarray) -> np.ndarray:
    if classification == "log_levels":
        return paths - np.asarray(dr_ys, dtype=float).reshape(-1, 1, 1)
    if classification == "log_deviations":
        return paths.copy()
    if classification == "levels":
        return np.log(paths / np.asarray(level_steady, dtype=float).reshape(-1, 1, 1))
    raise ValueError(f"unknown measurement classification: {classification}")


def logs_from_dynare_path(deviations: np.ndarray, names: list[str], replication: int) -> dict[str, np.ndarray]:
    position = {name: index for index, name in enumerate(names)}
    required = {"y", "c", "invest", "k", "h", "productivity", "lambda"}
    missing = sorted(required - set(position))
    if missing:
        raise RuntimeError(f"Dynare output lacks variables: {missing}")
    current = deviations[:, 1:, replication]
    capital_full = deviations[position["k"], :, replication]
    return {
        "output": current[position["y"]],
        "consumption": current[position["c"]],
        "investment": current[position["invest"]],
        "capital_paper": capital_full[:-1],
        "capital_code": capital_full[1:],
        "hours": current[position["h"]],
        "productivity": current[position["productivity"]],
        "technology": current[position["lambda"]],
    }


def expected_reference_logs(branch: str, shocks: np.ndarray) -> dict[str, np.ndarray]:
    return REFERENCE.simulate_logs(REFERENCE.solve_policy(branch), shocks)


def compare_paths(branch: str, deviations: np.ndarray, names: list[str], shocks: np.ndarray) -> dict[str, Any]:
    maxima: dict[str, float] = {
        key: 0.0
        for key in (
            "output",
            "consumption",
            "investment",
            "capital_paper",
            "capital_code",
            "hours",
            "productivity",
            "technology",
        )
    }
    shift_max = 0.0
    for replication in range(shocks.shape[1]):
        observed = logs_from_dynare_path(deviations, names, replication)
        expected = expected_reference_logs(branch, shocks[:, replication])
        for key in maxima:
            maxima[key] = max(
                maxima[key],
                float(np.max(np.abs(observed[key] - expected[key]))),
            )
        shift_max = max(
            shift_max,
            float(np.max(np.abs(observed["capital_paper"][1:] - observed["capital_code"][:-1]))),
            abs(float(observed["capital_paper"][0])),
        )
    return {
        "max_abs_by_series": maxima,
        "max_abs_all_series": max(maxima.values()),
        "capital_shift_max_abs": shift_max,
    }


def steady_state_comparison(branch: str, names: list[str], observed: np.ndarray) -> dict[str, Any]:
    reference = REFERENCE.steady_state(branch)
    expected = {
        "c": reference.consumption,
        "w": reference.wage,
        "r": reference.rental,
        "y": reference.output,
        "h": reference.hours,
        "k": reference.capital,
        "invest": reference.investment,
        "lambda": 1.0,
        "productivity": reference.productivity,
    }
    observed_by_name = {
        name: float(observed[index]) for index, name in enumerate(names)
    }
    differences = {
        name: abs(observed_by_name[name] - expected[name]) for name in expected
    }
    return {
        "expected": expected,
        "observed": observed_by_name,
        "max_abs_difference": max(differences.values()),
        "abs_difference_by_variable": differences,
    }


def run_octave(work_dir: Path, model_name: str) -> dict[str, Any]:
    runtime_dir = Path("/tmp") / f"hansen-phase04-{model_name}"
    runtime_dir.mkdir(parents=True, exist_ok=True)
    expression = (
        f"setenv('XDG_RUNTIME_DIR','{runtime_dir}'); "
        f"addpath('{DYNARE_MATLAB}'); "
        f"dynare {model_name}.mod noclearall nograph nointeractive nolog"
    )
    command = [str(OCTAVE), "--no-gui", "--quiet", "--eval", expression]
    started = time.monotonic()
    completed = subprocess.run(
        command,
        cwd=work_dir,
        check=False,
        capture_output=True,
        text=True,
        timeout=300,
        env={**os.environ, "CUDA_VISIBLE_DEVICES": "-1"},
    )
    wall_time = time.monotonic() - started
    (work_dir / "octave_stdout.log").write_text(completed.stdout, encoding="utf-8")
    (work_dir / "octave_stderr.log").write_text(completed.stderr, encoding="utf-8")
    if completed.returncode != 0:
        raise RuntimeError(
            f"Octave/Dynare failed for {model_name} with code {completed.returncode}; "
            f"see {work_dir / 'octave_stderr.log'}"
        )
    return {
        "command": command,
        "returncode": completed.returncode,
        "wall_time_seconds": wall_time,
        "stdout_path": str((work_dir / "octave_stdout.log").relative_to(ROOT)),
        "stderr_path": str((work_dir / "octave_stderr.log").relative_to(ROOT)),
    }


def run_branch(branch: str, output_dir: Path, shocks: np.ndarray) -> tuple[dict[str, Any], dict[str, np.ndarray]]:
    model_name = MODEL_NAMES[branch]
    work_dir = output_dir / "generated_work" / branch
    if work_dir.exists():
        shutil.rmtree(work_dir)
    work_dir.mkdir(parents=True, exist_ok=True)
    source_text = SOURCE_MODEL.read_text(encoding="utf-8")
    model_text, transformation = generate_model_text(source_text, branch)
    model_path = work_dir / f"{model_name}.mod"
    model_path.write_text(model_text, encoding="utf-8")
    helper_path = work_dir / SOURCE_HELPER.name
    shutil.copyfile(SOURCE_HELPER, helper_path)
    np.savetxt(work_dir / "phase04_shocks.csv", shocks, delimiter=",", fmt="%.17g")
    transformation.update(
        {
            "generated_model_path": str(model_path.relative_to(ROOT)),
            "generated_model_sha256": sha256_file(model_path),
            "generated_helper_path": str(helper_path.relative_to(ROOT)),
            "generated_helper_sha256": sha256_file(helper_path),
            "shock_csv_sha256": sha256_file(work_dir / "phase04_shocks.csv"),
        }
    )
    runtime = run_octave(work_dir, model_name)
    mat_path = work_dir / "phase04_output.mat"
    if not mat_path.is_file():
        raise RuntimeError(f"Dynare output missing: {mat_path}")
    loaded = scipy_io.loadmat(mat_path, squeeze_me=True, struct_as_record=False)
    replications = shocks.shape[1]
    paths = ensure_path_cube(loaded["phase04_paths"], replications)
    helper_paths = ensure_path_cube(loaded["phase04_helper_paths"], replications)
    helper_status = bool(int(np.asarray(loaded["phase04_helper_status"]).item()))
    helper_error = str(loaded.get("phase04_helper_error", "")).strip()
    names = parse_names(loaded["phase04_endo_names"])
    dr_ys = np.asarray(loaded["phase04_dr_ys"], dtype=float).reshape(-1)
    level_steady = np.asarray(loaded["phase04_level_steady"], dtype=float).reshape(-1)
    zero_path = np.asarray(loaded["phase04_zero_path"], dtype=float)
    measurement = classify_measurement(paths, zero_path, dr_ys, level_steady)
    deviations = to_log_deviations(paths, measurement["classification"], dr_ys, level_steady)
    parity = compare_paths(branch, deviations, names, shocks)
    steady_comparison = steady_state_comparison(branch, names, level_steady)
    helper_max = (
        float(np.max(np.abs(helper_paths - paths[:, 1:, :])))
        if helper_status
        else None
    )
    y_position = names.index("y")
    python_hp, hp_residual = REFERENCE.hp_cycle(deviations[y_position, 1:, 0])
    octave_hp = np.asarray(loaded["phase04_hp_cycle"], dtype=float).reshape(-1)
    hp_max = float(np.max(np.abs(python_hp - octave_hp)))
    first_impulse = np.asarray(loaded["phase04_first_impulse"], dtype=float)
    second_impulse = np.asarray(loaded["phase04_second_impulse"], dtype=float)
    impulse_first_deviation = to_log_deviations(
        first_impulse[:, :, np.newaxis], measurement["classification"], dr_ys, level_steady
    )[:, :, 0]
    impulse_second_deviation = to_log_deviations(
        second_impulse[:, :, np.newaxis], measurement["classification"], dr_ys, level_steady
    )[:, :, 0]
    shock_timing = {
        "first_row_shock_observation_one_output_abs": abs(float(impulse_first_deviation[y_position, 1])),
        "second_row_shock_observation_one_output_abs": abs(float(impulse_second_deviation[y_position, 1])),
        "first_row_shock_enters_observation_one": abs(float(impulse_first_deviation[y_position, 1])) > 1e-12,
        "second_row_shock_does_not_enter_observation_one": abs(float(impulse_second_deviation[y_position, 1])) <= 1e-12,
    }
    policy = {
        "endo_names": names,
        "dr_ys_log_levels": dr_ys,
        "level_steady_state": level_steady,
        "ghx": np.asarray(loaded["phase04_ghx"]),
        "ghu": np.asarray(loaded["phase04_ghu"]),
        "order_var_one_based": np.asarray(loaded["phase04_order_var"]),
        "kstate_one_based": np.asarray(loaded["phase04_kstate"]),
        "eigenvalues": np.asarray(loaded["phase04_eigval"]),
        "unstable_eigenvalue_count": int(
            np.asarray(loaded["phase04_unstable_eigenvalue_count"]).item()
        ),
        "forward_variable_count": int(np.asarray(loaded["phase04_nsfwrd"]).item()),
        "check_info": jsonable(np.asarray(loaded["phase04_check_info"])),
        "determinacy_pass": bool(
            int(np.asarray(loaded["phase04_determinacy_result"]).item()) == 1
            and int(np.asarray(loaded["phase04_unstable_eigenvalue_count"]).item())
            == int(np.asarray(loaded["phase04_nsfwrd"]).item())
        ),
        "steady_state_comparison": steady_comparison,
        "reference_transition": REFERENCE.solve_policy(branch).transition,
        "reference_controls_y_c_h": REFERENCE.solve_policy(branch).controls,
        "path_parity": parity,
    }
    record = {
        "branch": branch,
        "transformation": transformation,
        "runtime": runtime,
        "measurement": measurement,
        "policy": jsonable(policy),
        "helper_status": "pass" if helper_status else "compatibility_failure",
        "helper_error": helper_error or None,
        "helper_max_abs": helper_max,
        "external_hp_normal_equation_relative_residual": hp_residual,
        "octave_vs_external_hp_cycle_max_abs": hp_max,
        "shock_timing": shock_timing,
        "loglinear_flag": int(np.asarray(loaded["phase04_loglinear"]).item()),
        "logged_steady_state_flag": int(np.asarray(loaded["phase04_logged_steady_state"]).item()),
        "mat_sha256": sha256_file(mat_path),
    }
    arrays = {
        "paths": paths,
        "deviations": deviations,
        "helper_paths": helper_paths,
        "shocks": shocks,
    }
    return record, arrays


def build_rows(
    arrays_by_branch: dict[str, dict[str, np.ndarray]],
    seeds: tuple[int, ...],
    replications: int,
) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for branch in REFERENCE.BRANCHES:
        arrays = arrays_by_branch[branch]
        names = parse_names_for_arrays(arrays_by_branch, branch)
        for batch_index, seed in enumerate(seeds):
            for replication in range(replications):
                path_index = batch_index * replications + replication
                logs = logs_from_dynare_path(arrays["deviations"], names, path_index)
                moments, hp_residual = REFERENCE.replication_moments(logs)
                shock = arrays["shocks"][:, path_index]
                rows.append(
                    {
                        "branch": branch,
                        "batch_seed": seed,
                        "replication_index_zero_based": replication,
                        "path_index_zero_based": path_index,
                        "sensitivity": "dynare5_no_burn_in",
                        "generated_periods": int(shock.size),
                        "discarded_periods": 0,
                        "retained_periods": int(shock.size),
                        "shock_sha256": sha256_bytes(shock.tobytes(order="C")),
                        "max_hp_normal_equation_relative_residual": hp_residual,
                        **moments,
                    }
                )
    return rows


def parse_names_for_arrays(arrays_by_branch: dict[str, dict[str, np.ndarray]], branch: str) -> list[str]:
    value = arrays_by_branch[branch].get("names")
    if value is None:
        raise RuntimeError(f"missing names for {branch}")
    return [str(item) for item in value.tolist()]


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    if not rows:
        raise ValueError(f"cannot write empty CSV: {path}")
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def phase04_outcome(
    timing_rows: list[dict[str, Any]],
    numerical_vetoes_pass: bool,
    mode: str,
) -> tuple[str, bool, bool]:
    batch_rows = [
        row for row in timing_rows if str(row["scope"]).startswith("batch_")
    ]
    all_negative = len(batch_rows) == 10 and all(row["D"] < 0.0 for row in batch_rows)
    rejection_by_branch = {
        branch: sum(
            row["D"] >= 0.0 for row in batch_rows if row["branch"] == branch
        )
        >= 4
        for branch in REFERENCE.BRANCHES
    }
    both_reject = all(rejection_by_branch.values())
    if not numerical_vetoes_pass:
        return "METHOD_OR_RUNTIME_MISMATCH", all_negative, both_reject
    if mode == "smoke":
        return "SMOKE_PASS_NOT_SCIENTIFIC_OUTCOME", all_negative, both_reject
    if all_negative:
        return "SAME_OBJECT_SUPPORT", all_negative, both_reject
    if both_reject:
        return "SAME_OBJECT_REJECTION", all_negative, both_reject
    return "INCONCLUSIVE", all_negative, both_reject


def environment_record() -> dict[str, Any]:
    octave_version = subprocess.run(
        [str(OCTAVE), "--no-gui", "--quiet", "--eval", "disp(version)"],
        check=True,
        capture_output=True,
        text=True,
        timeout=30,
    ).stdout.strip()
    dynare_version = subprocess.run(
        [
            str(OCTAVE),
            "--no-gui",
            "--quiet",
            "--eval",
            f"addpath('{DYNARE_MATLAB}'); disp(dynare_version())",
        ],
        check=True,
        capture_output=True,
        text=True,
        timeout=30,
    ).stdout.strip()
    return {
        "python": sys.version,
        "platform": platform.platform(),
        "numpy": np.__version__,
        "scipy": scipy.__version__,
        "octave": octave_version,
        "dynare": dynare_version,
        "dynare_matlab_path": str(DYNARE_MATLAB),
        "cuda_visible_devices": os.environ.get("CUDA_VISIBLE_DEVICES"),
        "cpu_only_intentional": os.environ.get("CUDA_VISIBLE_DEVICES") == "-1",
        "conda_default_env": os.environ.get("CONDA_DEFAULT_ENV"),
    }


def git_value(*args: str) -> str | None:
    try:
        completed = subprocess.run(
            ["git", *args], cwd=ROOT, check=True, capture_output=True, text=True
        )
    except (OSError, subprocess.CalledProcessError):
        return None
    return completed.stdout.strip() or None


def run_fixed_scientific_execution(mode: str, output_dir: Path) -> dict[str, Any]:
    provenance = verify_sources()
    reference_provenance = verify_phase03_reference()
    implementation_provenance = phase04_implementation_provenance()
    shocks, shock_records, seeds, replications, periods = draw_shocks(mode)
    phase03_shock_manifest_match: bool | None = None
    if mode == "full":
        phase03_manifest = json.loads(PHASE03_SEED_MANIFEST.read_text(encoding="utf-8"))
        expected_hashes = [item["shock_array_sha256"] for item in phase03_manifest["batches"]]
        observed_hashes = [item["shock_array_sha256"] for item in shock_records]
        if observed_hashes != expected_hashes:
            raise RuntimeError("full shock arrays do not match the reviewed Phase 03 manifest")
        phase03_shock_manifest_match = True

    branch_records: dict[str, dict[str, Any]] = {}
    arrays_by_branch: dict[str, dict[str, np.ndarray]] = {}
    for branch in REFERENCE.BRANCHES:
        record, arrays = run_branch(branch, output_dir, shocks)
        names = record["policy"]["endo_names"]
        arrays["names"] = np.asarray(names, dtype=object)
        branch_records[branch] = record
        arrays_by_branch[branch] = arrays

    rows = build_rows(arrays_by_branch, seeds, replications)
    expected_rows = len(REFERENCE.BRANCHES) * len(seeds) * replications
    table_rows = REFERENCE._aggregate_table(rows, "dynare5_no_burn_in")
    timing_rows, pooled, phase03_style_classification = REFERENCE.timing_diagnostics(rows, seeds)

    path_parity_pass = all(
        branch_records[branch]["policy"]["path_parity"]["max_abs_all_series"] <= PATH_TOLERANCE
        for branch in REFERENCE.BRANCHES
    )
    determinacy_pass = all(
        branch_records[branch]["policy"]["determinacy_pass"]
        for branch in REFERENCE.BRANCHES
    )
    steady_state_pass = all(
        branch_records[branch]["policy"]["steady_state_comparison"]["max_abs_difference"]
        <= 1e-12
        for branch in REFERENCE.BRANCHES
    )
    shift_pass = all(
        branch_records[branch]["policy"]["path_parity"]["capital_shift_max_abs"] <= SHIFT_TOLERANCE
        for branch in REFERENCE.BRANCHES
    )
    measurement_pass = all(
        branch_records[branch]["measurement"]["classification"] == "log_levels"
        and not branch_records[branch]["measurement"]["ambiguous"]
        and branch_records[branch]["measurement"]["dr_ys_vs_log_level_steady_max_abs"] <= 1e-10
        for branch in REFERENCE.BRANCHES
    )
    helper_pass = all(
        branch_records[branch]["helper_status"] == "pass"
        and branch_records[branch]["helper_max_abs"] == 0.0
        for branch in REFERENCE.BRANCHES
    )
    octave_hp_pass = all(
        branch_records[branch]["external_hp_normal_equation_relative_residual"] <= 1e-10
        and branch_records[branch]["octave_vs_external_hp_cycle_max_abs"] <= HP_TOLERANCE
        for branch in REFERENCE.BRANCHES
    )
    maximum_row_hp_residual = max(
        row["max_hp_normal_equation_relative_residual"] for row in rows
    )
    all_row_hp_pass = maximum_row_hp_residual <= 1e-10
    hp_pass = octave_hp_pass and all_row_hp_pass
    timing_entry_pass = all(
        branch_records[branch]["shock_timing"]["first_row_shock_enters_observation_one"]
        and branch_records[branch]["shock_timing"]["second_row_shock_does_not_enter_observation_one"]
        for branch in REFERENCE.BRANCHES
    )
    row_count_pass = len(rows) == expected_rows
    finite_pass = all(
        np.all(np.isfinite(arrays_by_branch[branch]["paths"]))
        for branch in REFERENCE.BRANCHES
    )
    source_hash_pass = verify_sources()["source_sha256"] == SOURCE_HASHES
    phase03_reference_hash_pass = reference_provenance["implementation_hash_pass"]
    pre_rerun_numerical_vetoes_pass = all(
        (
            path_parity_pass,
            determinacy_pass,
            steady_state_pass,
            shift_pass,
            measurement_pass,
            hp_pass,
            timing_entry_pass,
            row_count_pass,
            finite_pass,
            source_hash_pass,
            phase03_reference_hash_pass,
        )
    )
    provisional_verdict, batch_signs_pass, rejection_predicate = phase04_outcome(
        timing_rows, pre_rerun_numerical_vetoes_pass, mode
    )

    validation = {
        "mode": mode,
        "source_hash_pass": source_hash_pass,
        "phase03_reference_implementation_hash_pass": phase03_reference_hash_pass,
        "phase03_reference_implementation_expected_sha256": PHASE03_REFERENCE_SHA256,
        "phase03_reference_implementation_observed_sha256": reference_provenance[
            "observed_implementation_sha256"
        ],
        "phase03_reviewed_run_manifest_sha256": reference_provenance[
            "reviewed_run_manifest_sha256"
        ],
        "phase03_full_shock_manifest_match": phase03_shock_manifest_match,
        "path_parity_pass": path_parity_pass,
        "path_tolerance": PATH_TOLERANCE,
        "determinacy_pass": determinacy_pass,
        "steady_state_comparison_pass": steady_state_pass,
        "steady_state_tolerance": 1e-12,
        "capital_shift_pass": shift_pass,
        "capital_shift_tolerance": SHIFT_TOLERANCE,
        "measurement_classification_pass": measurement_pass,
        "helper_exact_readback_pass": helper_pass,
        "helper_is_explanatory_not_veto": True,
        "helper_status_by_branch": {
            branch: {
                "status": branch_records[branch]["helper_status"],
                "error": branch_records[branch]["helper_error"],
            }
            for branch in REFERENCE.BRANCHES
        },
        "hp_cross_implementation_pass": hp_pass,
        "octave_external_hp_witness_pass": octave_hp_pass,
        "all_row_hp_normal_equation_pass": all_row_hp_pass,
        "maximum_row_hp_normal_equation_relative_residual": maximum_row_hp_residual,
        "hp_cycle_tolerance": HP_TOLERANCE,
        "shock_timing_pass": timing_entry_pass,
        "finite_paths_pass": finite_pass,
        "row_count": len(rows),
        "expected_row_count": expected_rows,
        "row_count_pass": row_count_pass,
        "all_batch_timing_losses_negative": batch_signs_pass,
        "same_object_rejection_predicate": rejection_predicate,
        "batch_timing_signs_are_primary_only_in_full_mode": True,
        "phase03_style_timing_classification": phase03_style_classification,
        "pre_rerun_numerical_vetoes_pass": pre_rerun_numerical_vetoes_pass,
    }

    write_json(
        output_dir / "source_transformations.json",
        {
            "provenance": provenance,
            "phase04_implementation_provenance": implementation_provenance,
            "phase03_reference_provenance": reference_provenance,
            "branches": {
                key: value["transformation"] for key, value in branch_records.items()
            },
        },
    )
    write_json(output_dir / "environment.json", environment_record())
    write_json(output_dir / "shock_manifest.json", {"mode": mode, "batches": shock_records})
    write_json(
        output_dir / "dynare_policy.json",
        {key: value["policy"] for key, value in branch_records.items()},
    )
    write_json(
        output_dir / "measurement_classification.json",
        {
            key: {
                "measurement": value["measurement"],
                "helper_status": value["helper_status"],
                "helper_error": value["helper_error"],
                "helper_max_abs": value["helper_max_abs"],
                "octave_vs_external_hp_cycle_max_abs": value[
                    "octave_vs_external_hp_cycle_max_abs"
                ],
                "shock_timing": value["shock_timing"],
            }
            for key, value in branch_records.items()
        },
    )
    np.savez_compressed(
        output_dir / "raw_paths.npz",
        shocks=shocks,
        **{
            f"{branch}_{kind}": arrays_by_branch[branch][kind]
            for branch in REFERENCE.BRANCHES
            for kind in ("paths", "deviations", "helper_paths")
        },
    )
    with (output_dir / "raw_replication_moments.jsonl").open(
        "w", encoding="utf-8"
    ) as handle:
        for row in rows:
            handle.write(canonical_json_bytes(row).decode("utf-8"))
    write_csv(output_dir / "table1_crosscheck.csv", table_rows)
    write_csv(output_dir / "capital_timing_diagnostic.csv", timing_rows)
    return {
        "validation": validation,
        "timing_rows": timing_rows,
        "seeds": seeds,
        "helper_pass": helper_pass,
        "provisional_verdict": provisional_verdict,
        "pre_rerun_numerical_vetoes_pass": pre_rerun_numerical_vetoes_pass,
        "batch_signs_pass": batch_signs_pass,
        "rejection_predicate": rejection_predicate,
        "reference_provenance": reference_provenance,
        "implementation_provenance": implementation_provenance,
    }


def payload_hashes(output_dir: Path) -> dict[str, str]:
    return {name: sha256_file(output_dir / name) for name in RERUN_SCIENTIFIC_PAYLOADS}


def write_final_scientific_records(
    output_dir: Path,
    validation: dict[str, Any],
    verdict: str,
    helper_pass: bool,
) -> None:
    numerical_vetoes_pass = validation["all_numerical_vetoes_pass"]
    path_parity_pass = validation["path_parity_pass"]
    (output_dir / "decision_table.md").write_text(
        "# Phase 04 Decision Table\n\n"
        "| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |\n"
        "| --- | --- | --- | --- | --- | --- |\n"
        f"| Dynare 5 path alignment | {'pass' if path_parity_pass else 'fail'} | {'clear' if path_parity_pass else 'triggered'} | version/runtime transfer | {'report' if path_parity_pass else 'diagnose'} | author-runtime identity |\n"
        f"| capital timing | {verdict} | {'clear' if numerical_vetoes_pass else 'triggered'} | rounded paper targets and modern first-order method | {'full fixed run or reader-facing package' if numerical_vetoes_pass else 'focused diagnosis'} | exact replication or paper error |\n"
        f"| deterministic rerun | {'pass' if validation['deterministic_rerun_scientific_hashes_pass'] else 'fail'} | {'clear' if validation['deterministic_rerun_scientific_hashes_pass'] else 'triggered'} | byte-level repeatability of declared payload | {'preserve certificate' if validation['deterministic_rerun_scientific_hashes_pass'] else 'diagnose'} | platform-general determinism |\n"
        f"| helper compatibility | {'pass' if helper_pass else 'fail'} | explanatory only | binary-format/version behavior | preserve witness | scientific truth |\n",
        encoding="utf-8",
    )
    (output_dir / "post_run_red_team.md").write_text(
        "# Phase 04 Post-Run Red Team\n\n"
        "- Strongest alternative explanation: agreement may be specific to Dynare 5 first-order loglinear semantics and does not recover Hansen's finite-neighborhood computation.\n"
        "- Result that would overturn the timing interpretation: a valid source-faithful original-method or author-runtime path where production-period capital does not improve the paired target-band loss.\n"
        "- Weakest evidence: rounded Table 1 Monte Carlo targets and unknown original random-number/initialization details.\n"
        "- Nonclaim: no exact replication, paper-error, author-runtime, Dynare 7.1, product-readiness, or final-truth conclusion.\n",
        encoding="utf-8",
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("smoke", "full"), required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    args.output_dir = args.output_dir.resolve()
    if os.environ.get("CUDA_VISIBLE_DEVICES") != "-1":
        parser.error("Phase 04 must run with CUDA_VISIBLE_DEVICES=-1")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()

    first_execution = run_fixed_scientific_execution(args.mode, args.output_dir)
    first_hashes = payload_hashes(args.output_dir)
    rerun_execution = run_fixed_scientific_execution(args.mode, args.output_dir)
    rerun_hashes = payload_hashes(args.output_dir)
    rerun_comparison = compare_deterministic_payload_hashes(first_hashes, rerun_hashes)
    rerun_comparison.update(
        {
            "schema_version": "hansen_phase04_deterministic_rerun_comparison.v1",
            "mode": args.mode,
            "execution_count": 2,
            "execution_contract": "two fresh Dynare solves and scientific-payload builds under one fixed canonical command",
            "hash_algorithm": "sha256",
            "derived_certification_files_excluded_to_avoid_circular_hashing": [
                "validation_report.json",
                "decision_table.md",
                "post_run_red_team.md",
                RERUN_COMPARISON_ARTIFACT,
                "run_manifest.json",
            ],
        }
    )
    write_json(args.output_dir / RERUN_COMPARISON_ARTIFACT, rerun_comparison)

    rerun_pass = rerun_comparison["deterministic_rerun_scientific_hashes_pass"]
    final_implementation_provenance = phase04_implementation_provenance()
    execution_code_hashes_unchanged = (
        first_execution["implementation_provenance"]
        == rerun_execution["implementation_provenance"]
        == final_implementation_provenance
    )
    numerical_vetoes_pass = bool(
        first_execution["pre_rerun_numerical_vetoes_pass"]
        and rerun_execution["pre_rerun_numerical_vetoes_pass"]
        and rerun_pass
        and execution_code_hashes_unchanged
    )
    verdict, batch_signs_pass, rejection_predicate = phase04_outcome(
        rerun_execution["timing_rows"], numerical_vetoes_pass, args.mode
    )
    validation = dict(rerun_execution["validation"])
    validation.update(
        {
            "first_execution_pre_rerun_numerical_vetoes_pass": first_execution[
                "pre_rerun_numerical_vetoes_pass"
            ],
            "rerun_execution_pre_rerun_numerical_vetoes_pass": rerun_execution[
                "pre_rerun_numerical_vetoes_pass"
            ],
            "deterministic_rerun_scientific_hashes_pass": rerun_pass,
            "phase04_execution_code_hashes_unchanged": execution_code_hashes_unchanged,
            "phase04_implementation_sha256": final_implementation_provenance[
                "implementation_sha256"
            ],
            "phase04_focused_test_sha256": final_implementation_provenance[
                "focused_test_sha256"
            ],
            "deterministic_rerun_compared_artifact_count": rerun_comparison[
                "compared_artifact_count"
            ],
            "deterministic_rerun_matching_artifact_count": rerun_comparison[
                "matching_artifact_count"
            ],
            "deterministic_rerun_comparison_file": str(
                (args.output_dir / RERUN_COMPARISON_ARTIFACT).relative_to(ROOT)
            ),
            "all_batch_timing_losses_negative": batch_signs_pass,
            "same_object_rejection_predicate": rejection_predicate,
            "all_numerical_vetoes_pass": numerical_vetoes_pass,
            "full_primary_criterion_pass": verdict == "SAME_OBJECT_SUPPORT",
            "phase04_verdict": verdict,
        }
    )
    write_json(args.output_dir / "validation_report.json", validation)
    write_final_scientific_records(
        args.output_dir, validation, verdict, rerun_execution["helper_pass"]
    )

    artifact_hashes = {
        name: sha256_file(args.output_dir / name)
        for name in SCIENTIFIC_ARTIFACTS
    }
    manifest = {
        "schema_version": "hansen_phase04_dynare5_run_manifest.v1",
        "mode": args.mode,
        "git_commit": git_value("rev-parse", "HEAD"),
        "git_status_short": git_value("status", "--short"),
        "command": [sys.executable, *sys.argv],
        "environment_file": str((args.output_dir / "environment.json").relative_to(ROOT)),
        "cpu_gpu_status": "CPU-only; CUDA_VISIBLE_DEVICES=-1 intentionally hides GPU devices",
        "data_version": "N/A; model simulation with pinned public source hashes",
        "seeds": list(rerun_execution["seeds"]),
        "wall_time_seconds": time.monotonic() - started,
        "output_dir": str(args.output_dir.relative_to(ROOT)),
        "plan_file": PLAN_PATH,
        "result_file": RESULT_PATH,
        "source_hashes": SOURCE_HASHES,
        "implementation_path": final_implementation_provenance[
            "implementation_path"
        ],
        "implementation_sha256": final_implementation_provenance[
            "implementation_sha256"
        ],
        "focused_test_path": final_implementation_provenance["focused_test_path"],
        "focused_test_sha256": final_implementation_provenance[
            "focused_test_sha256"
        ],
        "phase03_reference_provenance": rerun_execution["reference_provenance"],
        "deterministic_rerun_comparison_file": str(
            (args.output_dir / RERUN_COMPARISON_ARTIFACT).relative_to(ROOT)
        ),
        "artifact_sha256": artifact_hashes,
        "phase04_verdict": verdict,
        "scientific_nonclaim": "same source object under Dynare 5; not exact replication or Hansen's original algorithm",
    }
    write_json(args.output_dir / "run_manifest.json", manifest)
    print(json.dumps({"mode": args.mode, "verdict": verdict, "validation": validation}, indent=2, sort_keys=True))
    return 0 if numerical_vetoes_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())
