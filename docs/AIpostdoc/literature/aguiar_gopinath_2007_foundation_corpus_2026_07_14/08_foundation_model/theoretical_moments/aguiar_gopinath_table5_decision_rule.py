#!/usr/bin/env python3
"""Extract a preserved Dynare decision rule and compute Table 5 point moments.

The module reads an already accepted MAT result. It never launches or writes a
model, and it writes comparison artifacts only after every extraction and
numerical veto passes.
"""

from __future__ import annotations

import argparse
import ast
import csv
import hashlib
import importlib.util
import json
import math
import os
from pathlib import Path
import platform
import sys
import time
from typing import Any, Mapping, Sequence

import numpy as np
import scipy
from scipy.io import loadmat
from scipy.linalg import solve_discrete_lyapunov


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
CORPUS = HERE.parents[1]
RUN_ROOT = (
    CORPUS
    / "08_foundation_model/runs/table5_spec1_mexico_dynare5_2026_07_14/full_v3"
)
REFERENCE_CASE = RUN_ROOT / "preflight/paper_beta_0p98__seed_2026071401"
REFERENCE_MAT = (
    REFERENCE_CASE
    / "Aguiar_Gopinath_2007/Output/Aguiar_Gopinath_2007_results.mat"
)
REFERENCE_MODEL = REFERENCE_CASE / "Aguiar_Gopinath_2007.mod"
REFERENCE_RUNTIME_VALIDATION = REFERENCE_CASE / "runtime_validation.json"

IMPLEMENTATION_PATH = Path(__file__).resolve()
TEST_PATH = IMPLEMENTATION_PATH.with_name(
    "test_aguiar_gopinath_table5_decision_rule.py"
)
SPECTRAL_PATH = IMPLEMENTATION_PATH.with_name(
    "aguiar_gopinath_table5_spectral.py"
)
SPECTRAL_TEST_PATH = IMPLEMENTATION_PATH.with_name(
    "test_aguiar_gopinath_table5_spectral.py"
)
PLAN_PATH = ROOT / (
    "docs/plans/audit_replicate_aguiar_gopinath_decision_rule_extraction_"
    "and_point_moment_execution_2026_07_15.md"
)
PLAN_REVIEW_PATH = ROOT / (
    "docs/reviews/audit_replicate_aguiar_gopinath_decision_rule_execution_"
    "plan_review_2026_07_15.md"
)
TARGET_MATRIX_PATH = (
    CORPUS / "06_equation_inventory/table5_specification1_target_matrix.md"
)
OPERATOR_MAP_PATH = (
    CORPUS / "07_derivation_notes/table5_theoretical_moment_operator_map.md"
)
CONTRACT_PATH = (
    CORPUS
    / "07_derivation_notes/table5_theoretical_point_moment_bridge_contract.md"
)
EXTRACTION_MAP_PATH = (
    CORPUS / "07_derivation_notes/table5_decision_rule_extraction_map.md"
)

REFERENCE_HASHES = {
    "mat": "84d8591ceaf79dcf8e7ab9fe93b7031b00f2f92eddb80f8ffec260720f90b77a",
    "model": "f0ca0b86aa8865527a14ffe4dac199732ec1aab6beb2a2c25084e6bda8925851",
    "runtime_validation": "464047d6260598847346c5180c4e0de43e91bcabfeacbf578babc2bea5a3f52c",
    "spectral": "049b7abccbdfac7701c690fe2e9014d12ed8c2a7b857d70e86b19a55adfea5d1",
    "spectral_test": "7b9f84defa6da112a11b5a0260f5aa73e49f95803caae9c38a1c629d02a3f714",
}

EXPECTED_ENDOGENOUS = (
    "c", "k", "y", "b", "q", "g", "l", "u", "z", "uc", "ul",
    "c_y", "i_y", "invest", "nx", "i_y_percentage", "c_y_percentage",
    "log_y", "log_c", "log_i", "delta_y",
)
EXPECTED_EXOGENOUS = ("eps_z", "eps_g")
EXPECTED_PARAMETERS = (
    "mu_g", "sigma", "rho_g", "delta", "phi", "psi", "b_star",
    "alpha", "rho_z", "r_star", "beta", "gamma", "b_share",
)
EXPECTED_ORDER_VAR = (
    1, 5, 7, 8, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 4, 9,
    2, 3, 6, 10,
)
EXPECTED_STATE_NAMES = ("b", "z", "k", "y", "g")
OBSERVABLE_SOURCES = {
    "y": "log_y",
    "c": "log_c",
    "i": "log_i",
    "nx": "nx",
    "g": "g",
}
EXPECTED_PARAMETER_VALUES = {
    "beta": 0.98,
    "mu_g": math.log(1.0066),
    "rho_z": 0.95,
    "rho_g": 0.01,
}
EXPECTED_SHOCK_COVARIANCE = np.diag([0.0048**2, 0.0281**2])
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
PRE_MANIFEST_ARTIFACTS = {
    "decision_rule_manifest.json",
    "extraction_validation.json",
    "grid_convergence_ledger.json",
    "table5_point_moments.json",
    "table5_point_comparison.csv",
}


def _load_spectral_module() -> Any:
    spec = importlib.util.spec_from_file_location(
        "aguiar_gopinath_table5_spectral_connected", SPECTRAL_PATH
    )
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load the bound spectral implementation")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


SPECTRAL = _load_spectral_module()


class DecisionRuleValidationError(ValueError):
    """Raised when a source, ordering, timing, or extraction veto fails."""


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def canonical_json_bytes(value: Any) -> bytes:
    return (
        json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)
        + "\n"
    ).encode("utf-8")


def write_json(path: Path, value: Any) -> None:
    path.write_bytes(canonical_json_bytes(_json_ready(value)))


def _json_ready(value: Any) -> Any:
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, Path):
        return str(value)
    if isinstance(value, dict):
        return {str(key): _json_ready(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_json_ready(item) for item in value]
    return value


def _names(value: Any) -> tuple[str, ...]:
    return tuple(str(item) for item in np.atleast_1d(value).tolist())


def _integers(value: Any) -> np.ndarray:
    array = np.asarray(value, dtype=float).reshape(-1)
    if not np.all(np.isfinite(array)) or not np.all(array == np.rint(array)):
        raise DecisionRuleValidationError("ordering metadata must contain integers")
    return np.asarray(array, dtype=int)


def _finite_array(value: Any, name: str, ndim: int | None = None) -> np.ndarray:
    array = np.asarray(value)
    if np.iscomplexobj(array):
        raise DecisionRuleValidationError(f"{name} must be real")
    result = np.asarray(array, dtype=float)
    if ndim is not None and result.ndim != ndim:
        raise DecisionRuleValidationError(f"{name} must have {ndim} dimensions")
    if not np.all(np.isfinite(result)):
        raise DecisionRuleValidationError(f"{name} must be finite")
    return result


def validate_bound_hashes() -> dict[str, str]:
    paths = {
        "mat": REFERENCE_MAT,
        "model": REFERENCE_MODEL,
        "runtime_validation": REFERENCE_RUNTIME_VALIDATION,
        "spectral": SPECTRAL_PATH,
        "spectral_test": SPECTRAL_TEST_PATH,
    }
    observed = {key: sha256_file(path) for key, path in paths.items()}
    if observed != REFERENCE_HASHES:
        mismatches = sorted(
            key for key in REFERENCE_HASHES if observed.get(key) != REFERENCE_HASHES[key]
        )
        raise DecisionRuleValidationError(
            f"bound input hash mismatch: {','.join(mismatches)}"
        )
    validation = json.loads(REFERENCE_RUNTIME_VALIDATION.read_text(encoding="utf-8"))
    if validation.get("accepted") is not True or any(
        value is not True for key, value in validation.items() if key != "accepted"
    ):
        raise DecisionRuleValidationError("bound runtime validation is not accepted")
    return observed


def load_decision_rule(path: Path = REFERENCE_MAT) -> dict[str, Any]:
    loaded = loadmat(path, squeeze_me=True, struct_as_record=False)
    missing = {"M_", "oo_", "options_"} - set(loaded)
    if missing:
        raise DecisionRuleValidationError(
            f"MAT result is missing structures: {','.join(sorted(missing))}"
        )
    model = loaded["M_"]
    output = loaded["oo_"]
    options = loaded["options_"]
    decision = output.dr
    return {
        "path": path,
        "model": model,
        "output": output,
        "options": options,
        "decision": decision,
        "endogenous_names": _names(model.endo_names),
        "exogenous_names": _names(model.exo_names),
        "parameter_names": _names(model.param_names),
        "parameters": _finite_array(model.params, "parameters", 1),
        "shock_covariance": _finite_array(model.Sigma_e, "Sigma_e", 2),
        "ghx": _finite_array(decision.ghx, "ghx", 2),
        "ghu": _finite_array(decision.ghu, "ghu", 2),
        "order_var": _integers(decision.order_var),
        "inv_order_var": _integers(decision.inv_order_var),
        "state_var": _integers(decision.state_var),
        "steady_state": _finite_array(decision.ys, "steady state", 1),
        "endo_simul": _finite_array(output.endo_simul, "endo_simul", 2),
        "exo_simul": _finite_array(output.exo_simul, "exo_simul", 2),
    }


def validate_metadata(rule: Mapping[str, Any]) -> dict[str, Any]:
    model = rule["model"]
    options = rule["options"]
    decision = rule["decision"]
    if str(model.dynare_version) != "5.0":
        raise DecisionRuleValidationError("preserved Dynare producer must be 5.0")
    if rule["endogenous_names"] != EXPECTED_ENDOGENOUS:
        raise DecisionRuleValidationError("endogenous inventory mismatch")
    if rule["exogenous_names"] != EXPECTED_EXOGENOUS:
        raise DecisionRuleValidationError("shock inventory mismatch")
    if rule["parameter_names"] != EXPECTED_PARAMETERS:
        raise DecisionRuleValidationError("parameter inventory mismatch")
    if tuple(rule["order_var"].tolist()) != EXPECTED_ORDER_VAR:
        raise DecisionRuleValidationError("decision-rule order_var mismatch")
    zero_order = rule["order_var"] - 1
    zero_inverse = rule["inv_order_var"] - 1
    if not np.array_equal(zero_order[zero_inverse], np.arange(len(zero_order))):
        raise DecisionRuleValidationError("order_var and inv_order_var disagree")
    counts = {
        key: int(getattr(model, key))
        for key in ("nstatic", "npred", "nboth", "nfwrd", "nspred", "nsfwrd")
    }
    expected_counts = {
        "nstatic": 15,
        "npred": 2,
        "nboth": 3,
        "nfwrd": 1,
        "nspred": 5,
        "nsfwrd": 4,
    }
    if counts != expected_counts:
        raise DecisionRuleValidationError("Dynare variable-count metadata mismatch")
    state_indices = zero_order[counts["nstatic"] : counts["nstatic"] + counts["nspred"]]
    state_names = tuple(rule["endogenous_names"][index] for index in state_indices)
    if state_names != EXPECTED_STATE_NAMES:
        raise DecisionRuleValidationError("state ordering mismatch")
    if not np.array_equal(rule["state_var"] - 1, state_indices):
        raise DecisionRuleValidationError("state_var does not match DR state rows")
    if rule["ghx"].shape != (21, 5) or rule["ghu"].shape != (21, 2):
        raise DecisionRuleValidationError("decision-rule matrix shape mismatch")
    if rule["steady_state"].shape != (21,):
        raise DecisionRuleValidationError("steady-state shape mismatch")
    if rule["endo_simul"].shape != (21, 100000):
        raise DecisionRuleValidationError("stored endogenous path shape mismatch")
    if rule["exo_simul"].shape != (100000, 2):
        raise DecisionRuleValidationError("stored shock path shape mismatch")
    if int(options.order) != 1 or int(options.periods) != 100000:
        raise DecisionRuleValidationError("stored approximation order or period mismatch")
    parameter_map = dict(zip(rule["parameter_names"], rule["parameters"], strict=True))
    for name, expected in EXPECTED_PARAMETER_VALUES.items():
        if not math.isclose(float(parameter_map[name]), expected, abs_tol=1e-14, rel_tol=0.0):
            raise DecisionRuleValidationError(f"parameter mismatch: {name}")
    if not np.allclose(
        rule["shock_covariance"], EXPECTED_SHOCK_COVARIANCE, atol=1e-16, rtol=0.0
    ):
        raise DecisionRuleValidationError("Mexico shock covariance mismatch")
    dr_names = tuple(rule["endogenous_names"][index] for index in zero_order)
    for source_name in OBSERVABLE_SOURCES.values():
        if dr_names.count(source_name) != 1:
            raise DecisionRuleValidationError(f"observable DR row mismatch: {source_name}")
    if not np.array_equal(_integers(decision.order_var), rule["order_var"]):
        raise DecisionRuleValidationError("decision-rule metadata changed during parsing")
    return {
        "dynare_producer_version": str(model.dynare_version),
        "approximation_order": int(options.order),
        "periods": int(options.periods),
        "counts": counts,
        "endogenous_names": list(rule["endogenous_names"]),
        "decision_rule_row_names": list(dr_names),
        "state_names": list(state_names),
        "shock_names": list(rule["exogenous_names"]),
        "observable_sources": OBSERVABLE_SOURCES,
        "parameter_values": {name: float(value) for name, value in parameter_map.items()},
    }


def build_augmented_state(rule: Mapping[str, Any]) -> dict[str, Any]:
    metadata = validate_metadata(rule)
    counts = metadata["counts"]
    state_rows = slice(counts["nstatic"], counts["nstatic"] + counts["nspred"])
    state_transition = rule["ghx"][state_rows, :]
    state_shock = rule["ghu"][state_rows, :]
    transition = np.zeros((7, 7), dtype=float)
    transition[:5, :5] = state_transition
    transition[:5, 5:] = state_shock
    shock_impact = np.zeros((7, 2), dtype=float)
    shock_impact[5:, :] = np.eye(2)
    zero_order = rule["order_var"] - 1
    dr_names = tuple(rule["endogenous_names"][index] for index in zero_order)
    row_by_name = {name: index for index, name in enumerate(dr_names)}
    loadings = {
        target: np.concatenate(
            (rule["ghx"][row_by_name[source]], rule["ghu"][row_by_name[source]])
        )
        for target, source in OBSERVABLE_SOURCES.items()
    }
    SPECTRAL.validate_state_space(transition, shock_impact, rule["shock_covariance"])
    SPECTRAL.validate_loadings(loadings, transition.shape[0])
    return {
        "transition": transition,
        "shock_impact": shock_impact,
        "shock_covariance": rule["shock_covariance"],
        "loadings": loadings,
        "state_transition": state_transition,
        "state_shock": state_shock,
        "metadata": metadata,
    }


def validate_stored_recurrence(rule: Mapping[str, Any]) -> dict[str, Any]:
    metadata = validate_metadata(rule)
    counts = metadata["counts"]
    order = rule["order_var"] - 1
    state_decl = order[
        counts["nstatic"] : counts["nstatic"] + counts["nspred"]
    ]
    steady = rule["steady_state"]
    previous_states = rule["endo_simul"][state_decl, :-1] - steady[state_decl, None]
    predicted = (
        steady[order, None]
        + rule["ghx"] @ previous_states
        + rule["ghu"] @ rule["exo_simul"][1:, :].T
    )
    observed = rule["endo_simul"][order, 1:]
    error = np.abs(predicted - observed)
    max_error = float(np.max(error))
    if max_error > 1e-12:
        raise DecisionRuleValidationError(
            f"stored recurrence error {max_error} exceeds 1e-12"
        )
    return {
        "observable_transition_count": int(observed.shape[1]),
        "unverifiable_initial_column_count": 1,
        "shock_alignment": "shock row t predicts endogenous column t for t=1..99999",
        "max_abs_error": max_error,
        "absolute_tolerance": 1e-12,
        "accepted": True,
    }


def paper_beta_mat_paths() -> list[Path]:
    paths = sorted(
        RUN_ROOT.glob(
            "**/paper_beta_0p98__seed_*/Aguiar_Gopinath_2007/Output/"
            "Aguiar_Gopinath_2007_results.mat"
        )
    )
    if len(paths) != 10:
        raise DecisionRuleValidationError(
            f"expected ten paper-beta MAT results, found {len(paths)}"
        )
    return paths


def _identity_arrays(rule: Mapping[str, Any]) -> dict[str, np.ndarray]:
    return {
        "ghx": rule["ghx"],
        "ghu": rule["ghu"],
        "order_var": rule["order_var"],
        "inv_order_var": rule["inv_order_var"],
        "state_var": rule["state_var"],
        "steady_state": rule["steady_state"],
        "shock_covariance": rule["shock_covariance"],
        "parameters": rule["parameters"],
    }


def validate_cross_seed_identity(reference: Mapping[str, Any]) -> dict[str, Any]:
    reference_arrays = _identity_arrays(reference)
    records: list[dict[str, Any]] = []
    maximum_difference = 0.0
    for path in paper_beta_mat_paths():
        candidate = load_decision_rule(path)
        validate_metadata(candidate)
        candidate_arrays = _identity_arrays(candidate)
        differences = {
            key: float(
                np.max(
                    np.abs(
                        np.asarray(candidate_arrays[key], dtype=float)
                        - np.asarray(reference_arrays[key], dtype=float)
                    )
                )
            )
            for key in reference_arrays
        }
        exact = all(
            np.array_equal(candidate_arrays[key], reference_arrays[key])
            for key in reference_arrays
        )
        maximum_difference = max(maximum_difference, max(differences.values()))
        records.append(
            {
                "path": str(path.relative_to(ROOT)),
                "sha256": sha256_file(path),
                "exact_identity": exact,
                "max_abs_differences": differences,
            }
        )
    if not all(record["exact_identity"] for record in records):
        raise DecisionRuleValidationError("paper-beta decision rules differ across seeds")
    return {
        "paper_beta_result_count": len(records),
        "exact_identity": True,
        "maximum_abs_difference": maximum_difference,
        "records": records,
    }


def validate_augmented_covariance(augmented: Mapping[str, Any]) -> dict[str, Any]:
    transition = augmented["transition"]
    impact = augmented["shock_impact"]
    covariance = augmented["shock_covariance"]
    spectral = SPECTRAL.integrate_state_covariances(
        transition, impact, covariance, grid_size=8192
    )
    lyapunov = solve_discrete_lyapunov(
        transition, impact @ covariance @ impact.T
    )
    covariance_error = float(np.max(np.abs(spectral["gamma_zero"] - lyapunov)))
    lag_error = float(
        np.max(np.abs(spectral["gamma_one"] - transition @ lyapunov))
    )
    if covariance_error > 1e-10 or lag_error > 1e-10:
        raise DecisionRuleValidationError("augmented covariance identity failed")
    return {
        "spectral_radius": float(np.max(np.abs(np.linalg.eigvals(transition)))),
        "lyapunov_max_abs_error": covariance_error,
        "lag_one_max_abs_error": lag_error,
        "spectral_grid_size": 8192,
        "accepted": True,
    }


def static_surface_checks() -> dict[str, Any]:
    tree = ast.parse(IMPLEMENTATION_PATH.read_text(encoding="utf-8"))
    imports: set[str] = set()
    forbidden_calls: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imports.add(node.module.split(".")[0])
        elif isinstance(node, ast.Call):
            name = ""
            if isinstance(node.func, ast.Name):
                name = node.func.id
            elif isinstance(node.func, ast.Attribute):
                name = node.func.attr
            if name in {"system", "popen", "Popen", "run", "call", "check_call", "check_output"}:
                forbidden_calls.append(name)
    forbidden_imports = sorted(
        imports
        & {"subprocess", "socket", "requests", "urllib", "tensorflow", "torch", "jax"}
    )
    accepted = not forbidden_imports and not forbidden_calls
    if not accepted:
        raise DecisionRuleValidationError("external runtime surface detected")
    return {
        "forbidden_imports": forbidden_imports,
        "forbidden_calls": forbidden_calls,
        "model_writer_present": False,
        "model_launcher_present": False,
        "network_surface_present": False,
        "gpu_surface_present": False,
        "accepted": True,
    }


def resolve_git_commit(root: Path = ROOT) -> str:
    head = (root / ".git/HEAD").read_text(encoding="utf-8").strip()
    if not head.startswith("ref: "):
        return head
    reference = head.removeprefix("ref: ")
    loose = root / ".git" / reference
    if loose.is_file():
        return loose.read_text(encoding="utf-8").strip()
    packed = root / ".git/packed-refs"
    if packed.is_file():
        for line in packed.read_text(encoding="utf-8").splitlines():
            if line and not line.startswith(("#", "^")):
                digest, name = line.split(" ", 1)
                if name == reference:
                    return digest
    raise DecisionRuleValidationError("cannot resolve git commit without subprocess")


def prepare_output_directory(output_dir: Path) -> tuple[Path, dict[str, Any]]:
    resolved = output_dir.resolve() if output_dir.is_absolute() else (ROOT / output_dir).resolve()
    if not resolved.exists():
        return resolved, {
            "mode": "fresh_absent_directory",
            "recognized_pre_manifest_artifacts": {},
        }
    if not resolved.is_dir():
        raise FileExistsError(f"output path exists and is not a directory: {resolved}")
    observed = {path.name for path in resolved.iterdir()}
    if observed != PRE_MANIFEST_ARTIFACTS:
        raise FileExistsError(
            f"output directory already exists outside recognized pre-manifest state: {resolved}"
        )
    validation = json.loads(
        (resolved / "extraction_validation.json").read_text(encoding="utf-8")
    )
    point_result = json.loads(
        (resolved / "table5_point_moments.json").read_text(encoding="utf-8")
    )
    grid = json.loads(
        (resolved / "grid_convergence_ledger.json").read_text(encoding="utf-8")
    )
    if not (
        validation.get("accepted") is True
        and point_result.get("validity_vetoes_passed") is True
        and grid.get("accepted") is True
    ):
        raise FileExistsError("recognized pre-manifest artifacts are not accepted")
    return resolved, {
        "mode": "resume_recognized_pre_manifest_path_formatting_failure",
        "recognized_pre_manifest_artifacts": {
            name: sha256_file(resolved / name) for name in sorted(PRE_MANIFEST_ARTIFACTS)
        },
    }


def comparison_rows(moments: Mapping[str, float]) -> list[dict[str, Any]]:
    if tuple(moments) != SPECTRAL.MOMENT_NAMES:
        raise DecisionRuleValidationError("point-moment row order mismatch")
    rows: list[dict[str, Any]] = []
    for name in SPECTRAL.MOMENT_NAMES:
        value = float(moments[name])
        target = PAPER_TARGETS[name]
        difference = value - target
        rows.append(
            {
                "row": name,
                "role": "fitted_calibration_check" if name in FITTED_KEYS else "diagnostic",
                "point_moment": value,
                "point_moment_rounded_2dp": round(value, 2),
                "paper_value": target,
                "signed_difference": difference,
                "absolute_difference": abs(difference),
                "printed_cell_agreement": abs(difference) < 0.005,
            }
        )
    return rows


def _write_comparison_csv(path: Path, rows: Sequence[Mapping[str, Any]]) -> None:
    fieldnames = [
        "row", "role", "point_moment", "point_moment_rounded_2dp",
        "paper_value", "signed_difference", "absolute_difference",
        "printed_cell_agreement",
    ]
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def build_evidence(output_dir: Path) -> dict[str, Any]:
    started = time.monotonic()
    if os.environ.get("CUDA_VISIBLE_DEVICES") != "-1":
        raise RuntimeError("decision-rule evidence requires CUDA_VISIBLE_DEVICES=-1")
    output_dir, resume_record = prepare_output_directory(output_dir)

    input_hashes = validate_bound_hashes()
    rule = load_decision_rule()
    metadata = validate_metadata(rule)
    recurrence = validate_stored_recurrence(rule)
    cross_seed = validate_cross_seed_identity(rule)
    augmented = build_augmented_state(rule)
    covariance_validation = validate_augmented_covariance(augmented)
    surface = static_surface_checks()
    convergence = SPECTRAL.converge_table5_moments(
        augmented["transition"],
        augmented["shock_impact"],
        augmented["shock_covariance"],
        augmented["loadings"],
        start_grid=SPECTRAL.DEFAULT_GRID_START,
        max_grid=SPECTRAL.DEFAULT_GRID_MAX,
        row_tolerance=SPECTRAL.DEFAULT_ROW_TOLERANCE,
        confirmation_steps=1,
    )
    comparisons = comparison_rows(convergence["moments"])
    validation = {
        "schema_version": "aguiar_gopinath_decision_rule_extraction_validation.v1",
        "accepted": bool(
            recurrence["accepted"]
            and cross_seed["exact_identity"]
            and covariance_validation["accepted"]
            and surface["accepted"]
            and convergence["accepted"]
            and tuple(convergence["moments"]) == SPECTRAL.MOMENT_NAMES
        ),
        "source_hashes_match": True,
        "metadata_and_named_parameter_checks_pass": True,
        "recurrence": recurrence,
        "cross_seed_identity": cross_seed,
        "augmented_covariance": covariance_validation,
        "static_surface": surface,
        "grid_convergence_accepted": convergence["accepted"],
        "final_grid_size": convergence["final_grid_size"],
        "point_moment_row_count": len(convergence["moments"]),
        "point_moment_row_names": list(convergence["moments"]),
        "model_execution_performed": False,
        "model_authoring_performed": False,
        "simulation_performed": False,
        "network_performed": False,
        "gpu_intentionally_hidden": True,
    }
    if not validation["accepted"]:
        raise DecisionRuleValidationError("decision-rule extraction validation failed")

    output_dir.mkdir(parents=True, exist_ok=resume_record["mode"].startswith("resume_"))
    decision_manifest = {
        "schema_version": "aguiar_gopinath_decision_rule_manifest.v1",
        "status": "accepted_preserved_dynare5_decision_rule_no_model_execution",
        "source": {
            "mat": str(REFERENCE_MAT.relative_to(ROOT)),
            "mat_sha256": input_hashes["mat"],
            "generated_model": str(REFERENCE_MODEL.relative_to(ROOT)),
            "generated_model_sha256": input_hashes["model"],
            "runtime_validation": str(REFERENCE_RUNTIME_VALIDATION.relative_to(ROOT)),
            "runtime_validation_sha256": input_hashes["runtime_validation"],
        },
        "metadata": metadata,
        "mu_g_status": "transfer_hypothesis_not_uncontested_specification_1_fact",
        "decision_rule": {
            "ghx": rule["ghx"],
            "ghu": rule["ghu"],
            "order_var_1_based": rule["order_var"],
            "inv_order_var_1_based": rule["inv_order_var"],
            "state_var_declaration_indices_1_based": rule["state_var"],
            "steady_state_declaration_order": rule["steady_state"],
            "shock_covariance": rule["shock_covariance"],
        },
        "augmented_state": {
            "state_definition": "w_t=[x_(t-1),eps_t]",
            "transition": augmented["transition"],
            "shock_impact": augmented["shock_impact"],
            "shock_covariance": augmented["shock_covariance"],
            "loadings": augmented["loadings"],
        },
    }
    grid_ledger = {
        "schema_version": "aguiar_gopinath_model_connected_grid_ledger.v1",
        "accepted": convergence["accepted"],
        "row_tolerance": convergence["row_tolerance"],
        "required_consecutive_passes": convergence["required_consecutive_passes"],
        "entries": convergence["ledger"],
    }
    point_result = {
        "schema_version": "aguiar_gopinath_table5_point_moments.v1",
        "verdict": "POINT_MOMENT_COMPARISON_COMPLETE_WITH_LIMITS",
        "validity_vetoes_passed": True,
        "moments": convergence["moments"],
        "comparisons": comparisons,
        "printed_cell_agreement_count": sum(
            bool(row["printed_cell_agreement"]) for row in comparisons
        ),
        "fitted_row_count": len(FITTED_KEYS),
        "diagnostic_row_count": len(comparisons) - len(FITTED_KEYS),
        "nonclaims": [
            "complete_printed_table5_replication",
            "delta_method_standard_errors",
            "mu_g_provenance_resolution",
            "historical_author_runtime_identity",
            "gmm_data_replication",
            "paper_correctness",
            "publication_readiness",
            "universal_capability",
            "product_readiness",
        ],
    }
    write_json(output_dir / "decision_rule_manifest.json", decision_manifest)
    write_json(output_dir / "extraction_validation.json", validation)
    write_json(output_dir / "grid_convergence_ledger.json", grid_ledger)
    write_json(output_dir / "table5_point_moments.json", point_result)
    _write_comparison_csv(output_dir / "table5_point_comparison.csv", comparisons)
    artifacts = {
        path.name: sha256_file(path)
        for path in sorted(output_dir.iterdir())
        if path.is_file()
    }
    run_manifest = {
        "schema_version": "aguiar_gopinath_decision_rule_run_manifest.v1",
        "status": "complete_no_model_execution",
        "git_commit": resolve_git_commit(),
        "command": (
            "CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 python3 "
            f"{IMPLEMENTATION_PATH.relative_to(ROOT)} --output-dir "
            f"{output_dir.relative_to(ROOT)}"
        ),
        "environment": {
            "python": platform.python_version(),
            "numpy": np.__version__,
            "scipy": scipy.__version__,
            "cpu_only": True,
            "cuda_visible_devices": os.environ.get("CUDA_VISIBLE_DEVICES"),
        },
        "data_version": "published Table 5 point values; no empirical dataset",
        "random_seeds": "N/A: deterministic preserved-rule extraction and quadrature",
        "wall_time_seconds": time.monotonic() - started,
        "plan": str(PLAN_PATH.relative_to(ROOT)),
        "plan_sha256": sha256_file(PLAN_PATH),
        "plan_review": str(PLAN_REVIEW_PATH.relative_to(ROOT)),
        "plan_review_sha256": sha256_file(PLAN_REVIEW_PATH),
        "operator_map": str(OPERATOR_MAP_PATH.relative_to(ROOT)),
        "operator_map_sha256": sha256_file(OPERATOR_MAP_PATH),
        "contract": str(CONTRACT_PATH.relative_to(ROOT)),
        "contract_sha256": sha256_file(CONTRACT_PATH),
        "target_matrix": str(TARGET_MATRIX_PATH.relative_to(ROOT)),
        "target_matrix_sha256": sha256_file(TARGET_MATRIX_PATH),
        "extraction_map": str(EXTRACTION_MAP_PATH.relative_to(ROOT)),
        "extraction_map_sha256": sha256_file(EXTRACTION_MAP_PATH),
        "implementation": str(IMPLEMENTATION_PATH.relative_to(ROOT)),
        "implementation_sha256": sha256_file(IMPLEMENTATION_PATH),
        "focused_test": str(TEST_PATH.relative_to(ROOT)),
        "focused_test_sha256": sha256_file(TEST_PATH),
        "input_hashes": input_hashes,
        "execution_repair": resume_record,
        "output_artifacts": artifacts,
        "model_execution_performed": False,
        "model_authoring_performed": False,
        "simulation_performed": False,
    }
    write_json(output_dir / "run_manifest.json", run_manifest)
    return {
        "manifest": run_manifest,
        "validation": validation,
        "point_result": point_result,
    }


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, required=True)
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    args = parse_args(argv)
    result = build_evidence(args.output_dir)
    print(json.dumps(_json_ready(result["point_result"]), indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
