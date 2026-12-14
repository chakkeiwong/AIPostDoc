#!/usr/bin/env python3
"""Focused tests for preserved Dynare decision-rule extraction."""

from __future__ import annotations

import ast
import importlib.util
from pathlib import Path
import sys

import numpy as np
import pytest


MODULE_PATH = Path(__file__).with_name("aguiar_gopinath_table5_decision_rule.py")
SPEC = importlib.util.spec_from_file_location(
    "aguiar_gopinath_table5_decision_rule_tested", MODULE_PATH
)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("cannot load decision-rule implementation")
AG = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = AG
SPEC.loader.exec_module(AG)


@pytest.fixture(scope="module")
def rule() -> dict:
    return AG.load_decision_rule()


def test_bound_hashes_and_accepted_runtime_validation() -> None:
    assert AG.validate_bound_hashes() == AG.REFERENCE_HASHES


def test_exact_metadata_parameter_state_shock_and_observable_maps(rule: dict) -> None:
    metadata = AG.validate_metadata(rule)
    assert metadata["dynare_producer_version"] == "5.0"
    assert metadata["approximation_order"] == 1
    assert metadata["periods"] == 100000
    assert metadata["state_names"] == ["b", "z", "k", "y", "g"]
    assert metadata["shock_names"] == ["eps_z", "eps_g"]
    assert metadata["observable_sources"] == AG.OBSERVABLE_SOURCES
    assert metadata["parameter_values"]["beta"] == pytest.approx(0.98, abs=1e-14)
    assert metadata["parameter_values"]["mu_g"] == pytest.approx(
        np.log(1.0066), abs=1e-14
    )


def test_order_inverse_and_state_metadata_fail_closed(rule: dict) -> None:
    bad_order = dict(rule)
    bad_order["order_var"] = rule["order_var"].copy()
    bad_order["order_var"][[0, 1]] = bad_order["order_var"][[1, 0]]
    with pytest.raises(AG.DecisionRuleValidationError, match="order_var"):
        AG.validate_metadata(bad_order)

    bad_state = dict(rule)
    bad_state["state_var"] = rule["state_var"].copy()
    bad_state["state_var"][[0, 1]] = bad_state["state_var"][[1, 0]]
    with pytest.raises(AG.DecisionRuleValidationError, match="state_var"):
        AG.validate_metadata(bad_state)


def test_named_parameter_and_shock_covariance_fail_closed(rule: dict) -> None:
    bad_parameter = dict(rule)
    bad_parameter["parameters"] = rule["parameters"].copy()
    beta_index = rule["parameter_names"].index("beta")
    bad_parameter["parameters"][beta_index] = 1.0 / 1.02
    with pytest.raises(AG.DecisionRuleValidationError, match="beta"):
        AG.validate_metadata(bad_parameter)

    bad_covariance = dict(rule)
    bad_covariance["shock_covariance"] = rule["shock_covariance"][::-1, ::-1]
    with pytest.raises(AG.DecisionRuleValidationError, match="covariance"):
        AG.validate_metadata(bad_covariance)


def test_augmented_state_preserves_contemporaneous_shock_loading(rule: dict) -> None:
    augmented = AG.build_augmented_state(rule)
    assert augmented["transition"].shape == (7, 7)
    assert augmented["shock_impact"].shape == (7, 2)
    assert augmented["loadings"]["y"].shape == (7,)
    assert augmented["transition"][5:, :] == pytest.approx(np.zeros((2, 7)))
    assert augmented["shock_impact"] == pytest.approx(
        np.vstack((np.zeros((5, 2)), np.eye(2)))
    )

    dr_names = [
        rule["endogenous_names"][index - 1] for index in rule["order_var"]
    ]
    log_y_row = dr_names.index("log_y")
    assert augmented["loadings"]["y"][:5] == pytest.approx(rule["ghx"][log_y_row])
    assert augmented["loadings"]["y"][5:] == pytest.approx(rule["ghu"][log_y_row])
    assert np.max(np.abs(augmented["loadings"]["y"][5:])) > 0.0


def test_all_observable_stored_transitions_replay_to_machine_precision(rule: dict) -> None:
    replay = AG.validate_stored_recurrence(rule)
    assert replay["observable_transition_count"] == 99999
    assert replay["unverifiable_initial_column_count"] == 1
    assert replay["max_abs_error"] < 1e-12
    assert replay["accepted"] is True


def test_one_period_shock_shift_is_detected(rule: dict) -> None:
    metadata = AG.validate_metadata(rule)
    counts = metadata["counts"]
    order = rule["order_var"] - 1
    states = order[counts["nstatic"] : counts["nstatic"] + counts["nspred"]]
    previous = rule["endo_simul"][states, :-2] - rule["steady_state"][states, None]
    wrong = (
        rule["steady_state"][order, None]
        + rule["ghx"] @ previous
        + rule["ghu"] @ rule["exo_simul"][2:, :].T
    )
    observed = rule["endo_simul"][order, 1:-1]
    assert float(np.max(np.abs(wrong - observed))) > 1e-3


def test_ten_paper_beta_decision_rules_are_exactly_identical(rule: dict) -> None:
    identity = AG.validate_cross_seed_identity(rule)
    assert identity["paper_beta_result_count"] == 10
    assert identity["maximum_abs_difference"] == 0.0
    assert identity["exact_identity"] is True


def test_augmented_covariance_matches_independent_lyapunov(rule: dict) -> None:
    augmented = AG.build_augmented_state(rule)
    validation = AG.validate_augmented_covariance(augmented)
    assert validation["spectral_radius"] < 1.0
    assert validation["lyapunov_max_abs_error"] < 1e-10
    assert validation["lag_one_max_abs_error"] < 1e-10
    assert validation["accepted"] is True


def test_model_connected_grid_converges_under_unchanged_contract(rule: dict) -> None:
    augmented = AG.build_augmented_state(rule)
    convergence = AG.SPECTRAL.converge_table5_moments(
        augmented["transition"],
        augmented["shock_impact"],
        augmented["shock_covariance"],
        augmented["loadings"],
        start_grid=AG.SPECTRAL.DEFAULT_GRID_START,
        max_grid=AG.SPECTRAL.DEFAULT_GRID_MAX,
        row_tolerance=AG.SPECTRAL.DEFAULT_ROW_TOLERANCE,
        confirmation_steps=1,
    )
    assert convergence["accepted"] is True
    assert convergence["required_consecutive_passes"] == 2
    assert convergence["final_grid_size"] == 4096
    assert tuple(convergence["moments"]) == AG.SPECTRAL.MOMENT_NAMES


def test_comparison_is_downstream_and_preserves_row_roles() -> None:
    moments = {name: AG.PAPER_TARGETS[name] for name in AG.SPECTRAL.MOMENT_NAMES}
    rows = AG.comparison_rows(moments)
    assert [row["row"] for row in rows] == list(AG.SPECTRAL.MOMENT_NAMES)
    assert sum(row["role"] == "fitted_calibration_check" for row in rows) == 2
    assert sum(row["role"] == "diagnostic" for row in rows) == 8
    assert all(row["printed_cell_agreement"] for row in rows)


def test_static_surface_has_no_external_runtime_or_model_writer() -> None:
    checks = AG.static_surface_checks()
    assert checks["accepted"] is True
    tree = ast.parse(MODULE_PATH.read_text(encoding="utf-8"))
    imported_roots: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported_roots.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imported_roots.add(node.module.split(".")[0])
    assert imported_roots.isdisjoint(
        {"subprocess", "socket", "requests", "urllib", "tensorflow", "torch", "jax"}
    )


def test_fresh_output_contract_and_cpu_hiding(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    existing = tmp_path / "existing"
    existing.mkdir()
    monkeypatch.setenv("CUDA_VISIBLE_DEVICES", "-1")
    with pytest.raises(FileExistsError, match="already exists"):
        AG.build_evidence(existing)
    monkeypatch.delenv("CUDA_VISIBLE_DEVICES")
    with pytest.raises(RuntimeError, match="CUDA_VISIBLE_DEVICES=-1"):
        AG.build_evidence(tmp_path / "absent")


def test_only_accepted_exact_pre_manifest_state_can_resume(tmp_path: Path) -> None:
    partial = tmp_path / "partial"
    partial.mkdir()
    payloads = {
        "decision_rule_manifest.json": {},
        "extraction_validation.json": {"accepted": True},
        "grid_convergence_ledger.json": {"accepted": True},
        "table5_point_moments.json": {"validity_vetoes_passed": True},
    }
    for name, payload in payloads.items():
        AG.write_json(partial / name, payload)
    (partial / "table5_point_comparison.csv").write_text(
        "row,point_moment\n", encoding="utf-8"
    )
    resolved, record = AG.prepare_output_directory(partial)
    assert resolved == partial
    assert record["mode"] == "resume_recognized_pre_manifest_path_formatting_failure"
    assert set(record["recognized_pre_manifest_artifacts"]) == AG.PRE_MANIFEST_ARTIFACTS

    (partial / "foreign.txt").write_text("foreign\n", encoding="utf-8")
    with pytest.raises(FileExistsError, match="outside recognized"):
        AG.prepare_output_directory(partial)
