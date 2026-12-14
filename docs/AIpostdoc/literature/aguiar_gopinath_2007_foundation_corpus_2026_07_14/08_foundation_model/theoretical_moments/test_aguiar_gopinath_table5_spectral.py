#!/usr/bin/env python3
"""Focused synthetic tests for the Table 5 spectral operator."""

from __future__ import annotations

import ast
import importlib.util
import math
from pathlib import Path
import sys

import numpy as np
import pytest
from scipy.linalg import solve_discrete_lyapunov


MODULE_PATH = Path(__file__).with_name("aguiar_gopinath_table5_spectral.py")
SPEC = importlib.util.spec_from_file_location("aguiar_gopinath_table5_spectral", MODULE_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("cannot load spectral implementation")
AG = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = AG
SPEC.loader.exec_module(AG)


def test_scalar_ar1_matches_analytical_variance_and_lag() -> None:
    rho = 0.63
    innovation_variance = 0.7
    result = AG.integrate_state_covariances(
        np.array([[rho]]),
        np.array([[1.0]]),
        np.array([[innovation_variance]]),
        grid_size=4096,
    )
    expected_variance = innovation_variance / (1.0 - rho**2)
    assert result["gamma_zero"][0, 0] == pytest.approx(expected_variance, abs=1e-12)
    assert result["gamma_one"][0, 0] == pytest.approx(
        rho * expected_variance, abs=1e-12
    )


def test_multivariate_spectrum_matches_independent_lyapunov_solution() -> None:
    transition = np.array([[0.6, 0.1], [-0.05, 0.35]])
    impact = np.array([[1.0, 0.2], [0.1, 0.8]])
    shock_covariance = np.array([[0.8, 0.15], [0.15, 0.5]])
    result = AG.integrate_state_covariances(
        transition, impact, shock_covariance, grid_size=4096
    )
    expected = solve_discrete_lyapunov(
        transition, impact @ shock_covariance @ impact.T
    )
    assert result["gamma_zero"] == pytest.approx(expected, abs=1e-12)
    assert result["gamma_one"] == pytest.approx(transition @ expected, abs=1e-12)


def test_hp_gain_closed_form_limits_range_and_finiteness() -> None:
    frequencies = np.linspace(-math.pi, math.pi, 1001)
    gains = AG.hp_cycle_gain(frequencies)
    assert AG.hp_cycle_gain(0.0) == 0.0
    expected_nyquist = AG.HP_LAMBDA * 16.0 / (1.0 + AG.HP_LAMBDA * 16.0)
    assert AG.hp_cycle_gain(math.pi) == pytest.approx(expected_nyquist)
    assert np.all(np.isfinite(gains))
    assert np.all((gains >= 0.0) & (gains < 1.0))


def test_filtered_cross_spectrum_applies_one_hp_gain_per_leg() -> None:
    _, _, _, loadings = AG.synthetic_system()
    omega = 0.71
    mapping = AG.filtered_level_transfer(loadings, omega)
    raw_y = loadings["y"] + AG.lagged_integrated_trend_transfer(omega) * loadings["g"]
    raw_nx = loadings["nx"].astype(complex)
    gain = complex(AG.hp_cycle_gain(omega))
    assert mapping[0] == pytest.approx(gain * raw_y)
    assert mapping[3] == pytest.approx(gain * raw_nx)
    state_covariance = np.eye(raw_y.size)
    observed_cross = mapping[0] @ state_covariance @ mapping[3].conj().T
    expected_cross = gain**2 * (raw_y @ state_covariance @ raw_nx.conj().T)
    assert observed_cross == pytest.approx(expected_cross)


def test_lagged_trend_phase_changes_phase_sensitive_cross_moment() -> None:
    transition = np.array([[0.45, 0.12], [0.0, 0.55]])
    impact = np.eye(2)
    covariance = np.array([[0.8, 0.3], [0.3, 0.6]])
    loadings = {
        "y": np.array([1.0, 0.0]),
        "c": np.array([0.5, 0.2]),
        "i": np.array([1.2, -0.1]),
        "nx": np.array([1.0, 0.0]),
        "g": np.array([0.0, 1.0]),
    }
    lagged = AG.integrate_spectral_covariances(
        transition,
        impact,
        covariance,
        lambda omega: AG.filtered_level_transfer(loadings, omega),
        grid_size=8192,
    )

    def current_trend(omega: float) -> np.ndarray:
        if omega == 0.0:
            return np.zeros((4, 2), dtype=complex)
        gain = complex(AG.hp_cycle_gain(omega))
        current = gain / (1.0 - np.exp(-1j * omega)) * loadings["g"]
        rows = [gain * loadings[name] + current for name in ("y", "c", "i")]
        rows.append(gain * loadings["nx"])
        return np.asarray(rows)

    current = AG.integrate_spectral_covariances(
        transition,
        impact,
        covariance,
        current_trend,
        grid_size=8192,
    )
    assert AG.hp_lagged_trend_transfer(0.0) == 0.0j
    assert abs(lagged["gamma_zero"][0, 3] - current["gamma_zero"][0, 3]) > 1e-3


def test_output_growth_matches_direct_time_domain_covariance_algebra() -> None:
    transition = np.array([[0.55, 0.08], [0.0, 0.4]])
    impact = np.eye(2)
    covariance = np.array([[0.7, 0.2], [0.2, 0.5]])
    loadings = {
        "y": np.array([1.0, 0.1]),
        "c": np.array([0.5, 0.3]),
        "i": np.array([1.2, -0.2]),
        "nx": np.array([-0.3, 0.5]),
        "g": np.array([0.0, 1.0]),
    }
    spectral = AG.integrate_spectral_covariances(
        transition,
        impact,
        covariance,
        lambda omega: AG.output_growth_transfer(loadings, omega),
        grid_size=8192,
    )
    state_covariance = solve_discrete_lyapunov(transition, covariance)
    gamma_one = transition @ state_covariance
    gamma_two = transition @ gamma_one
    c_zero = loadings["y"]
    c_one = loadings["g"] - loadings["y"]
    direct_zero = (
        c_zero @ state_covariance @ c_zero
        + c_one @ state_covariance @ c_one
        + c_zero @ gamma_one @ c_one
        + c_one @ gamma_one.T @ c_zero
    )
    direct_one = (
        c_zero @ gamma_one @ c_zero
        + c_zero @ gamma_two @ c_one
        + c_one @ state_covariance @ c_zero
        + c_one @ gamma_one @ c_one
    )
    assert spectral["gamma_zero"][0, 0] == pytest.approx(direct_zero, abs=1e-12)
    assert spectral["gamma_one"][0, 0] == pytest.approx(direct_one, abs=1e-12)


def test_grid_convergence_requires_pass_plus_confirmation() -> None:
    system = AG.synthetic_system()
    result = AG.converge_table5_moments(
        *system,
        start_grid=256,
        max_grid=8192,
        row_tolerance=1e-6,
        confirmation_steps=1,
    )
    assert result["accepted"]
    assert result["required_consecutive_passes"] == 2
    assert result["ledger"][-1]["consecutive_pass_count"] >= 2
    assert result["ledger"][-2]["passes_tolerance"] is True
    assert result["ledger"][-1]["passes_tolerance"] is True


def test_grid_convergence_fails_closed_before_confirmation() -> None:
    system = AG.synthetic_system()
    with pytest.raises(AG.GridConvergenceError) as raised:
        AG.converge_table5_moments(
            *system,
            start_grid=512,
            max_grid=1024,
            row_tolerance=1.0,
            confirmation_steps=1,
        )
    assert len(raised.value.ledger) == 2
    assert raised.value.ledger[-1]["consecutive_pass_count"] == 1


@pytest.mark.parametrize(
    ("transition", "impact", "covariance", "message"),
    [
        (np.array([[1.0]]), np.array([[1.0]]), np.array([[1.0]]), "stable"),
        (np.array([[np.nan]]), np.array([[1.0]]), np.array([[1.0]]), "finite"),
        (np.eye(2), np.ones((1, 1)), np.ones((1, 1)), "shock_impact"),
        (np.array([[0.5]]), np.array([[1.0]]), np.array([[-1.0]]), "positive"),
        (np.array([[0.5]]), np.array([[1.0]]), np.array([[0.0]]), "mass"),
    ],
)
def test_state_space_vetoes_invalid_inputs(
    transition: np.ndarray,
    impact: np.ndarray,
    covariance: np.ndarray,
    message: str,
) -> None:
    with pytest.raises(AG.SpectralValidationError, match=message):
        AG.validate_state_space(transition, impact, covariance)


def test_nonsymmetric_covariance_and_malformed_loadings_fail_closed() -> None:
    with pytest.raises(AG.SpectralValidationError, match="symmetric"):
        AG.validate_state_space(
            np.eye(2) * 0.5,
            np.eye(2),
            np.array([[1.0, 0.2], [0.0, 1.0]]),
        )
    transition, _, _, loadings = AG.synthetic_system()
    missing = dict(loadings)
    missing.pop("nx")
    with pytest.raises(AG.SpectralValidationError, match="exactly"):
        AG.validate_loadings(missing, transition.shape[0])


def test_material_imaginary_residual_fails_closed() -> None:
    with pytest.raises(AG.SpectralValidationError, match="imaginary"):
        AG.real_covariance(np.array([[1.0 + 1e-4j]]), imaginary_tolerance=1e-8)


def test_nonpositive_denominator_fails_closed() -> None:
    level_zero = np.eye(4)
    level_zero[0, 0] = 0.0
    with pytest.raises(AG.SpectralValidationError, match="positive"):
        AG.table5_rows(level_zero, np.zeros((4, 4)), np.ones((1, 1)), np.zeros((1, 1)))


def test_exact_ten_row_order_and_scaling() -> None:
    level_zero = np.array(
        [
            [0.04, 0.03, 0.04, -0.01],
            [0.03, 0.09, 0.06, -0.015],
            [0.04, 0.06, 0.16, -0.02],
            [-0.01, -0.015, -0.02, 0.01],
        ]
    )
    level_one = np.zeros((4, 4))
    level_one[0, 0] = 0.02
    growth_zero = np.array([[0.01]])
    growth_one = np.array([[0.0025]])
    rows = AG.table5_rows(level_zero, level_one, growth_zero, growth_one)
    assert tuple(rows) == AG.MOMENT_NAMES
    assert rows["sigma_y"] == pytest.approx(20.0)
    assert rows["sigma_delta_y"] == pytest.approx(10.0)
    assert rows["sigma_c_over_sigma_y"] == pytest.approx(1.5)
    assert rows["sigma_i_over_sigma_y"] == pytest.approx(2.0)
    assert rows["sigma_nx_over_sigma_y"] == pytest.approx(0.5)
    assert rows["rho_y"] == pytest.approx(0.5)
    assert rows["rho_delta_y"] == pytest.approx(0.25)


def test_implementation_has_no_external_runtime_or_paper_target_surface() -> None:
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
    source = MODULE_PATH.read_text(encoding="utf-8")
    assert "PAPER_TARGET" not in source
    assert ".mod" not in source
    assert "octave" not in source.lower()
    assert "dynare" not in source.lower()


def test_repository_root_and_empty_output_resume_contract(tmp_path: Path) -> None:
    assert (AG.ROOT / AG.PLAN_PATH).is_file()
    output = tmp_path / "static"
    output.mkdir()
    assert list(output.iterdir()) == []
    # The failed pre-write case may resume only while the directory is empty.
    output.joinpath("unexpected.json").write_text("{}\n", encoding="utf-8")
    with pytest.raises(FileExistsError, match="nonempty"):
        AG.build_static_evidence(output)
