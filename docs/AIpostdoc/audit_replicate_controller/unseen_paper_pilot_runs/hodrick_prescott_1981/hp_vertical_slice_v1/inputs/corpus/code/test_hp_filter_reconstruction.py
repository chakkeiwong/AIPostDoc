from __future__ import annotations

import importlib.util
from pathlib import Path
import sys

import pytest


MODULE_PATH = Path(__file__).with_name("hp_filter_reconstruction.py")
SPEC = importlib.util.spec_from_file_location("hp_filter_reconstruction_tested", MODULE_PATH)
assert SPEC is not None and SPEC.loader is not None
HP = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = HP
SPEC.loader.exec_module(HP)


def test_source_endpoint_elimination_matches_observed_period_matrix() -> None:
    values = [2.0, 2.3, 2.1, 2.7, 3.0, 2.8]
    trend = HP.hp_trend(values, 1600.0)
    g0 = 2.0 * trend[0] - trend[1]
    gminus1 = 2.0 * g0 - trend[0]
    q1 = trend[0] - 2.0 * g0 + gminus1
    q2 = trend[1] - 2.0 * trend[0] + g0
    assert q1 == pytest.approx(0.0, abs=1e-14)
    assert q2 == pytest.approx(0.0, abs=1e-14)


def test_two_independent_solvers_and_source_invariants() -> None:
    result = HP.run_reconstruction()
    assert result["accepted"] is True
    assert all(result["vetoes"].values())
    diagnostics = result["diagnostics"]
    assert diagnostics["max_dense_cg_difference"] <= 1e-9
    assert diagnostics["max_first_order_residual"] <= 1e-9
    assert diagnostics["constant_cycle_max"] <= 1e-9
    assert diagnostics["linear_cycle_max"] <= 1e-9
    assert diagnostics["lambda_zero_identity_error"] <= 1e-12
    assert diagnostics["smoother_symmetry_error"] <= 1e-9
    assert diagnostics["source_objective"] <= diagnostics["linear_trend_objective"]


def test_statsmodels_agrees_when_available() -> None:
    statsmodels = pytest.importorskip("statsmodels.tsa.filters.hp_filter")
    values = [
        4.0 + 0.025 * index + 0.08 * HP.math.sin(2.0 * HP.math.pi * index / 8.0)
        for index in range(40)
    ]
    local = HP.hp_trend(values, 1600.0)
    _, external = statsmodels.hpfilter(values, lamb=1600.0)
    assert HP.maximum_error(local, list(external)) <= 1e-9


def test_sensitivity_ladder_matches_source_direction_on_fixture() -> None:
    result = HP.run_reconstruction()
    rows = result["diagnostics"]["sensitivity"]
    deviations = [rows[key]["cycle_standard_deviation"] for key in ("400", "1600", "6400")]
    persistence = [rows[key]["cycle_lag_one_correlation"] for key in ("400", "1600", "6400")]
    assert deviations == sorted(deviations)
    assert persistence == sorted(persistence)
