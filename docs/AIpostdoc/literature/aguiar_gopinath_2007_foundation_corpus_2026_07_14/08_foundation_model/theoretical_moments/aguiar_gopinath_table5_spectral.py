#!/usr/bin/env python3
"""Deterministic spectral operators for Aguiar-Gopinath Table 5 moments.

This module accepts supplied linear state-space matrices. It does not extract
or execute a model and deliberately contains no published target values.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import platform
from typing import Any, Callable, Mapping, Sequence

import numpy as np


HP_LAMBDA = 1600.0
DEFAULT_GRID_START = 512
DEFAULT_GRID_MAX = 32768
DEFAULT_ROW_TOLERANCE = 1e-6
DEFAULT_IMAGINARY_TOLERANCE = 1e-10
STABILITY_MARGIN = 1e-10

LEVEL_NAMES = ("y", "c", "i", "nx")
LOADING_NAMES = (*LEVEL_NAMES, "g")
MOMENT_NAMES = (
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

HERE = Path(__file__).resolve().parent
CORPUS_DIR = HERE.parents[1]
ROOT = HERE.parents[5]
IMPLEMENTATION_PATH = Path(__file__).resolve()
FOCUSED_TEST_PATH = IMPLEMENTATION_PATH.with_name(
    "test_aguiar_gopinath_table5_spectral.py"
)
PLAN_PATH = (
    "docs/plans/"
    "audit_replicate_aguiar_gopinath_point_moment_local_implementation_"
    "execution_2026_07_15.md"
)
OPERATOR_MAP_PATH = (
    "docs/AIpostdoc/literature/"
    "aguiar_gopinath_2007_foundation_corpus_2026_07_14/"
    "07_derivation_notes/table5_theoretical_moment_operator_map.md"
)
CONTRACT_PATH = (
    "docs/AIpostdoc/literature/"
    "aguiar_gopinath_2007_foundation_corpus_2026_07_14/"
    "07_derivation_notes/table5_theoretical_point_moment_bridge_contract.md"
)
REVIEW_PATH = (
    "docs/reviews/"
    "audit_replicate_aguiar_gopinath_point_moment_local_implementation_"
    "plan_review_2026_07_15.md"
)


class SpectralValidationError(ValueError):
    """Raised when a state-space or numerical validity veto fails."""


class GridConvergenceError(RuntimeError):
    """Raised when the authorized grid ceiling is reached without confirmation."""

    def __init__(self, message: str, ledger: Sequence[Mapping[str, Any]]) -> None:
        super().__init__(message)
        self.ledger = list(ledger)


Transfer = Callable[[float], np.ndarray]


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def canonical_json_bytes(value: Any) -> bytes:
    return (
        json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)
        + "\n"
    ).encode("utf-8")


def write_json(path: Path, value: Any) -> None:
    path.write_bytes(canonical_json_bytes(value))


def _real_finite_matrix(value: Any, name: str, ndim: int = 2) -> np.ndarray:
    array = np.asarray(value)
    if array.ndim != ndim:
        raise SpectralValidationError(f"{name} must have {ndim} dimensions")
    if np.iscomplexobj(array):
        raise SpectralValidationError(f"{name} must be real")
    result = np.asarray(array, dtype=float)
    if not np.all(np.isfinite(result)):
        raise SpectralValidationError(f"{name} must be finite")
    return result


def validate_state_space(
    transition: Any,
    shock_impact: Any,
    shock_covariance: Any,
    *,
    stability_margin: float = STABILITY_MARGIN,
    covariance_tolerance: float = 1e-12,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Validate and return a stable real state-space triple ``(A, B, Q)``."""

    a = _real_finite_matrix(transition, "transition")
    b = _real_finite_matrix(shock_impact, "shock_impact")
    q = _real_finite_matrix(shock_covariance, "shock_covariance")
    if a.shape[0] != a.shape[1] or a.shape[0] == 0:
        raise SpectralValidationError("transition must be nonempty and square")
    if b.shape[0] != a.shape[0] or b.shape[1] == 0:
        raise SpectralValidationError("shock_impact has incompatible shape")
    if q.shape != (b.shape[1], b.shape[1]):
        raise SpectralValidationError("shock_covariance has incompatible shape")
    if not np.allclose(q, q.T, atol=covariance_tolerance, rtol=0.0):
        raise SpectralValidationError("shock_covariance must be symmetric")
    q = (q + q.T) / 2.0
    q_eigenvalues = np.linalg.eigvalsh(q)
    if float(np.min(q_eigenvalues)) < -covariance_tolerance:
        raise SpectralValidationError("shock_covariance must be positive semidefinite")
    innovation_covariance = b @ q @ b.T
    if float(np.trace(innovation_covariance)) <= covariance_tolerance:
        raise SpectralValidationError("state innovation covariance must have positive mass")
    spectral_radius = float(np.max(np.abs(np.linalg.eigvals(a))))
    if spectral_radius >= 1.0 - stability_margin:
        raise SpectralValidationError("transition must be strictly stable")
    return a, b, q


def validate_loadings(
    loadings: Mapping[str, Any], state_dimension: int
) -> dict[str, np.ndarray]:
    """Validate exact named observable loadings and return row vectors."""

    if set(loadings) != set(LOADING_NAMES):
        raise SpectralValidationError(
            f"loadings must contain exactly {LOADING_NAMES}"
        )
    result: dict[str, np.ndarray] = {}
    for name in LOADING_NAMES:
        array = np.asarray(loadings[name])
        if array.ndim != 1 or array.shape[0] != state_dimension:
            raise SpectralValidationError(
                f"loading {name} must have shape ({state_dimension},)"
            )
        if np.iscomplexobj(array):
            raise SpectralValidationError(f"loading {name} must be real")
        row = np.asarray(array, dtype=float)
        if not np.all(np.isfinite(row)):
            raise SpectralValidationError(f"loading {name} must be finite")
        result[name] = row
    return result


def frequency_grid(grid_size: int) -> np.ndarray:
    """Return an even uniform grid on ``[-pi, pi)`` containing zero once."""

    if not isinstance(grid_size, int) or grid_size < 4 or grid_size % 2:
        raise SpectralValidationError("grid_size must be an even integer >= 4")
    return (2.0 * math.pi * np.arange(grid_size) / grid_size) - math.pi


def hp_cycle_gain(omega: Any, hp_lambda: float = HP_LAMBDA) -> np.ndarray:
    """Infinite-sample two-sided HP cyclical gain."""

    if not math.isfinite(hp_lambda) or hp_lambda <= 0.0:
        raise SpectralValidationError("hp_lambda must be finite and positive")
    frequencies = np.asarray(omega, dtype=float)
    if not np.all(np.isfinite(frequencies)):
        raise SpectralValidationError("frequencies must be finite")
    penalty = hp_lambda * (2.0 - 2.0 * np.cos(frequencies)) ** 2
    return penalty / (1.0 + penalty)


def lagged_integrated_trend_transfer(omega: float) -> complex:
    """Transfer from centered ``g_t`` to the cumulative trend through ``t-1``."""

    if not math.isfinite(omega):
        raise SpectralValidationError("frequency must be finite")
    if omega == 0.0:
        raise SpectralValidationError(
            "the unfiltered integrated-trend transfer is singular at zero"
        )
    lag = np.exp(-1j * omega)
    return complex(lag / (1.0 - lag))


def hp_lagged_trend_transfer(
    omega: float, hp_lambda: float = HP_LAMBDA
) -> complex:
    """Stable combined HP and lagged integrated-trend transfer."""

    if omega == 0.0:
        return 0.0j
    return complex(hp_cycle_gain(omega, hp_lambda)) * lagged_integrated_trend_transfer(
        omega
    )


def state_spectrum(
    transition: np.ndarray,
    shock_impact: np.ndarray,
    shock_covariance: np.ndarray,
    omega: float,
) -> np.ndarray:
    """Return the state spectrum for ``x_t=A x_(t-1)+B eps_t``."""

    identity = np.eye(transition.shape[0], dtype=complex)
    resolvent = np.linalg.solve(
        identity - transition * np.exp(-1j * omega), shock_impact
    )
    return resolvent @ shock_covariance @ resolvent.conj().T


def filtered_level_transfer(
    loadings: Mapping[str, np.ndarray],
    omega: float,
    hp_lambda: float = HP_LAMBDA,
) -> np.ndarray:
    """Transfer for HP-filtered nonnormalized ``[y,c,i,nx]`` observables."""

    dimension = loadings["g"].shape[0]
    if omega == 0.0:
        return np.zeros((len(LEVEL_NAMES), dimension), dtype=complex)
    gain = complex(hp_cycle_gain(omega, hp_lambda))
    trend = hp_lagged_trend_transfer(omega, hp_lambda) * loadings["g"]
    rows = [gain * loadings[name] + trend for name in LEVEL_NAMES[:3]]
    rows.append(gain * loadings["nx"])
    return np.asarray(rows, dtype=complex)


def output_growth_transfer(
    loadings: Mapping[str, np.ndarray], omega: float
) -> np.ndarray:
    """Transfer for centered unfiltered output growth."""

    lag = np.exp(-1j * omega)
    row = (1.0 - lag) * loadings["y"] + lag * loadings["g"]
    return np.asarray([row], dtype=complex)


def real_covariance(
    value: np.ndarray,
    *,
    imaginary_tolerance: float = DEFAULT_IMAGINARY_TOLERANCE,
    name: str = "covariance",
) -> tuple[np.ndarray, float]:
    """Veto material imaginary residuals and return a real covariance."""

    array = np.asarray(value)
    if not np.all(np.isfinite(array)):
        raise SpectralValidationError(f"{name} must be finite")
    max_imaginary = float(np.max(np.abs(np.imag(array))))
    if max_imaginary > imaginary_tolerance:
        raise SpectralValidationError(
            f"{name} imaginary residual {max_imaginary} exceeds tolerance"
        )
    return np.asarray(np.real(array), dtype=float), max_imaginary


def integrate_spectral_covariances(
    transition: Any,
    shock_impact: Any,
    shock_covariance: Any,
    transfer: Transfer,
    *,
    grid_size: int,
    imaginary_tolerance: float = DEFAULT_IMAGINARY_TOLERANCE,
) -> dict[str, Any]:
    """Integrate population lag-zero and lag-one observable covariances."""

    a, b, q = validate_state_space(transition, shock_impact, shock_covariance)
    frequencies = frequency_grid(grid_size)
    gamma_zero: np.ndarray | None = None
    gamma_one: np.ndarray | None = None
    output_shape: tuple[int, int] | None = None
    for omega in frequencies:
        mapping = np.asarray(transfer(float(omega)), dtype=complex)
        if mapping.ndim != 2 or mapping.shape[1] != a.shape[0]:
            raise SpectralValidationError("transfer returned an invalid shape")
        if not np.all(np.isfinite(mapping)):
            raise SpectralValidationError("transfer returned nonfinite values")
        if output_shape is None:
            output_shape = (mapping.shape[0], mapping.shape[0])
            gamma_zero = np.zeros(output_shape, dtype=complex)
            gamma_one = np.zeros(output_shape, dtype=complex)
        elif output_shape != (mapping.shape[0], mapping.shape[0]):
            raise SpectralValidationError("transfer output dimension changed by frequency")
        spectrum = mapping @ state_spectrum(a, b, q, float(omega)) @ mapping.conj().T
        gamma_zero += spectrum
        gamma_one += np.exp(1j * omega) * spectrum
    if gamma_zero is None or gamma_one is None:
        raise SpectralValidationError("frequency grid produced no observations")
    gamma_zero /= grid_size
    gamma_one /= grid_size
    real_zero, imag_zero = real_covariance(
        gamma_zero,
        imaginary_tolerance=imaginary_tolerance,
        name="lag-zero covariance",
    )
    real_one, imag_one = real_covariance(
        gamma_one,
        imaginary_tolerance=imaginary_tolerance,
        name="lag-one covariance",
    )
    symmetry_error = float(np.max(np.abs(real_zero - real_zero.T)))
    if symmetry_error > 1e-10:
        raise SpectralValidationError("lag-zero covariance is not symmetric")
    return {
        "gamma_zero": (real_zero + real_zero.T) / 2.0,
        "gamma_one": real_one,
        "diagnostics": {
            "grid_size": grid_size,
            "max_imaginary_residual": max(imag_zero, imag_one),
            "lag_zero_symmetry_error": symmetry_error,
        },
    }


def integrate_state_covariances(
    transition: Any,
    shock_impact: Any,
    shock_covariance: Any,
    *,
    grid_size: int,
) -> dict[str, Any]:
    """Integrate state covariances with the identity observable transfer."""

    a, b, q = validate_state_space(transition, shock_impact, shock_covariance)
    identity = np.eye(a.shape[0], dtype=complex)
    return integrate_spectral_covariances(
        a, b, q, lambda _omega: identity, grid_size=grid_size
    )


def _positive_variance(value: float, name: str) -> float:
    if not math.isfinite(value) or value <= 0.0:
        raise SpectralValidationError(f"{name} must be finite and positive")
    return value


def table5_rows(
    level_gamma_zero: np.ndarray,
    level_gamma_one: np.ndarray,
    growth_gamma_zero: np.ndarray,
    growth_gamma_one: np.ndarray,
) -> dict[str, float]:
    """Return the exact ordered ten-row point-moment schema."""

    level_zero = _real_finite_matrix(level_gamma_zero, "level_gamma_zero")
    level_one = _real_finite_matrix(level_gamma_one, "level_gamma_one")
    growth_zero = _real_finite_matrix(growth_gamma_zero, "growth_gamma_zero")
    growth_one = _real_finite_matrix(growth_gamma_one, "growth_gamma_one")
    if level_zero.shape != (4, 4) or level_one.shape != (4, 4):
        raise SpectralValidationError("level covariances must have shape (4,4)")
    if growth_zero.shape != (1, 1) or growth_one.shape != (1, 1):
        raise SpectralValidationError("growth covariances must have shape (1,1)")
    variances = [
        _positive_variance(float(level_zero[index, index]), LEVEL_NAMES[index])
        for index in range(4)
    ]
    growth_variance = _positive_variance(float(growth_zero[0, 0]), "delta_y")
    y_variance = variances[0]

    def correlation(left: int, right: int) -> float:
        denominator = math.sqrt(variances[left] * variances[right])
        value = float(level_zero[left, right]) / denominator
        if not math.isfinite(value) or abs(value) > 1.0 + 1e-8:
            raise SpectralValidationError("invalid contemporaneous correlation")
        return value

    rows = {
        "sigma_y": 100.0 * math.sqrt(y_variance),
        "sigma_delta_y": 100.0 * math.sqrt(growth_variance),
        "sigma_c_over_sigma_y": math.sqrt(variances[1] / y_variance),
        "sigma_i_over_sigma_y": math.sqrt(variances[2] / y_variance),
        "sigma_nx_over_sigma_y": math.sqrt(variances[3] / y_variance),
        "rho_y": float(level_one[0, 0]) / y_variance,
        "rho_delta_y": float(growth_one[0, 0]) / growth_variance,
        "rho_y_nx": correlation(0, 3),
        "rho_y_c": correlation(0, 1),
        "rho_y_i": correlation(0, 2),
    }
    if tuple(rows) != MOMENT_NAMES or not all(math.isfinite(v) for v in rows.values()):
        raise SpectralValidationError("moment row inventory or finiteness failure")
    if abs(rows["rho_y"]) > 1.0 + 1e-8 or abs(rows["rho_delta_y"]) > 1.0 + 1e-8:
        raise SpectralValidationError("invalid autocorrelation")
    return rows


def compute_table5_moments(
    transition: Any,
    shock_impact: Any,
    shock_covariance: Any,
    loadings: Mapping[str, Any],
    *,
    grid_size: int,
    hp_lambda: float = HP_LAMBDA,
) -> dict[str, Any]:
    """Compute the ten point-moment operators at one frequency-grid size."""

    a, b, q = validate_state_space(transition, shock_impact, shock_covariance)
    rows = validate_loadings(loadings, a.shape[0])
    levels = integrate_spectral_covariances(
        a,
        b,
        q,
        lambda omega: filtered_level_transfer(rows, omega, hp_lambda),
        grid_size=grid_size,
    )
    growth = integrate_spectral_covariances(
        a,
        b,
        q,
        lambda omega: output_growth_transfer(rows, omega),
        grid_size=grid_size,
    )
    moments = table5_rows(
        levels["gamma_zero"],
        levels["gamma_one"],
        growth["gamma_zero"],
        growth["gamma_one"],
    )
    return {
        "moments": moments,
        "level_gamma_zero": levels["gamma_zero"],
        "level_gamma_one": levels["gamma_one"],
        "growth_gamma_zero": growth["gamma_zero"],
        "growth_gamma_one": growth["gamma_one"],
        "diagnostics": {
            "grid_size": grid_size,
            "hp_lambda": hp_lambda,
            "level": levels["diagnostics"],
            "growth": growth["diagnostics"],
        },
    }


def converge_table5_moments(
    transition: Any,
    shock_impact: Any,
    shock_covariance: Any,
    loadings: Mapping[str, Any],
    *,
    start_grid: int = DEFAULT_GRID_START,
    max_grid: int = DEFAULT_GRID_MAX,
    row_tolerance: float = DEFAULT_ROW_TOLERANCE,
    confirmation_steps: int = 1,
    hp_lambda: float = HP_LAMBDA,
) -> dict[str, Any]:
    """Double the grid until one pass plus confirmation steps have succeeded."""

    frequency_grid(start_grid)
    frequency_grid(max_grid)
    if max_grid < start_grid or max_grid % start_grid:
        raise SpectralValidationError("max_grid must be a multiple of start_grid")
    if row_tolerance <= 0.0 or not math.isfinite(row_tolerance):
        raise SpectralValidationError("row_tolerance must be finite and positive")
    if not isinstance(confirmation_steps, int) or confirmation_steps < 1:
        raise SpectralValidationError("confirmation_steps must be an integer >= 1")
    required_consecutive_passes = 1 + confirmation_steps
    ledger: list[dict[str, Any]] = []
    previous: dict[str, float] | None = None
    consecutive_passes = 0
    grid_size = start_grid
    final_result: dict[str, Any] | None = None
    while grid_size <= max_grid:
        result = compute_table5_moments(
            transition,
            shock_impact,
            shock_covariance,
            loadings,
            grid_size=grid_size,
            hp_lambda=hp_lambda,
        )
        moments = result["moments"]
        row_deltas = (
            None
            if previous is None
            else {name: abs(moments[name] - previous[name]) for name in MOMENT_NAMES}
        )
        max_delta = None if row_deltas is None else max(row_deltas.values())
        passes = bool(max_delta is not None and max_delta < row_tolerance)
        consecutive_passes = consecutive_passes + 1 if passes else 0
        ledger.append(
            {
                "grid_size": grid_size,
                "moments": moments,
                "row_deltas": row_deltas,
                "max_abs_row_delta": max_delta,
                "passes_tolerance": passes,
                "consecutive_pass_count": consecutive_passes,
                "max_imaginary_residual": max(
                    result["diagnostics"]["level"]["max_imaginary_residual"],
                    result["diagnostics"]["growth"]["max_imaginary_residual"],
                ),
            }
        )
        final_result = result
        if consecutive_passes >= required_consecutive_passes:
            return {
                "accepted": True,
                "required_consecutive_passes": required_consecutive_passes,
                "row_tolerance": row_tolerance,
                "final_grid_size": grid_size,
                "moments": moments,
                "ledger": ledger,
                "result": final_result,
            }
        previous = moments
        grid_size *= 2
    raise GridConvergenceError(
        "grid ceiling reached without the required confirmation passes", ledger
    )


def synthetic_system() -> tuple[np.ndarray, np.ndarray, np.ndarray, dict[str, np.ndarray]]:
    """Return a deterministic stable system for static engineering evidence."""

    transition = np.array(
        [
            [0.55, 0.08, 0.00, 0.00, 0.04],
            [0.02, 0.40, 0.05, 0.00, 0.03],
            [0.00, 0.04, 0.30, 0.03, 0.02],
            [0.01, 0.00, 0.02, 0.35, -0.04],
            [0.00, 0.00, 0.00, 0.00, 0.45],
        ]
    )
    shock_impact = np.eye(5)
    shock_covariance = np.array(
        [
            [0.8, 0.10, 0.00, 0.00, 0.12],
            [0.10, 0.7, 0.08, 0.00, 0.05],
            [0.00, 0.08, 0.6, 0.04, 0.00],
            [0.00, 0.00, 0.04, 0.5, -0.06],
            [0.12, 0.05, 0.00, -0.06, 0.4],
        ]
    )
    loadings = {
        "y": np.array([1.0, 0.15, 0.0, 0.0, 0.10]),
        "c": np.array([0.55, 0.9, 0.10, 0.0, 0.08]),
        "i": np.array([1.10, -0.20, 0.85, 0.0, 0.12]),
        "nx": np.array([-0.30, 0.20, 0.0, 0.75, -0.05]),
        "g": np.array([0.0, 0.0, 0.0, 0.0, 1.0]),
    }
    return transition, shock_impact, shock_covariance, loadings


def _json_ready(value: Any) -> Any:
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, dict):
        return {key: _json_ready(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_json_ready(item) for item in value]
    return value


def build_static_evidence(output_dir: Path) -> dict[str, Any]:
    """Write deterministic synthetic-only evidence; no model process is started."""

    if output_dir.exists() and any(output_dir.iterdir()):
        raise FileExistsError(f"nonempty output directory already exists: {output_dir}")
    if os.environ.get("CUDA_VISIBLE_DEVICES") != "-1":
        raise RuntimeError("static evidence requires CUDA_VISIBLE_DEVICES=-1")
    transition, shock_impact, shock_covariance, loadings = synthetic_system()
    convergence = converge_table5_moments(
        transition,
        shock_impact,
        shock_covariance,
        loadings,
        start_grid=DEFAULT_GRID_START,
        max_grid=DEFAULT_GRID_MAX,
        row_tolerance=DEFAULT_ROW_TOLERANCE,
        confirmation_steps=1,
    )

    from scipy.linalg import solve_discrete_lyapunov

    state_spectral = integrate_state_covariances(
        transition, shock_impact, shock_covariance, grid_size=8192
    )
    state_lyapunov = solve_discrete_lyapunov(
        transition, shock_impact @ shock_covariance @ shock_impact.T
    )
    lyapunov_max_error = float(
        np.max(np.abs(state_spectral["gamma_zero"] - state_lyapunov))
    )
    lag_max_error = float(
        np.max(
            np.abs(
                state_spectral["gamma_one"] - transition @ state_lyapunov
            )
        )
    )
    hp_checks = {
        "zero": float(hp_cycle_gain(0.0)),
        "interior": float(hp_cycle_gain(math.pi / 3.0)),
        "nyquist": float(hp_cycle_gain(math.pi)),
        "combined_zero": [
            hp_lagged_trend_transfer(0.0).real,
            hp_lagged_trend_transfer(0.0).imag,
        ],
    }
    validation = {
        "schema_version": "aguiar_gopinath_point_moment_static_validation.v1",
        "accepted": bool(
            convergence["accepted"]
            and lyapunov_max_error < 1e-10
            and lag_max_error < 1e-10
            and hp_checks["zero"] == 0.0
            and hp_checks["combined_zero"] == [0.0, 0.0]
            and 0.0 < hp_checks["interior"] < 1.0
            and 0.0 < hp_checks["nyquist"] < 1.0
            and tuple(convergence["moments"]) == MOMENT_NAMES
        ),
        "operator_row_count": len(convergence["moments"]),
        "operator_row_names": list(convergence["moments"]),
        "final_grid_size": convergence["final_grid_size"],
        "required_consecutive_passes": convergence["required_consecutive_passes"],
        "lyapunov_max_abs_error": lyapunov_max_error,
        "lag_one_max_abs_error": lag_max_error,
        "hp_checks": hp_checks,
        "model_execution_performed": False,
        "model_authoring_performed": False,
        "target_comparison_performed": False,
        "network_performed": False,
        "gpu_intentionally_hidden": True,
    }
    ledger = {
        "schema_version": "aguiar_gopinath_point_moment_grid_ledger.v1",
        "row_tolerance": convergence["row_tolerance"],
        "required_consecutive_passes": convergence["required_consecutive_passes"],
        "accepted": convergence["accepted"],
        "entries": convergence["ledger"],
    }
    manifest = {
        "schema_version": "aguiar_gopinath_point_moment_static_manifest.v1",
        "status": "synthetic_operator_validation_no_model_execution",
        "environment": {
            "python": platform.python_version(),
            "numpy": np.__version__,
            "cpu_only": True,
            "cuda_visible_devices": os.environ.get("CUDA_VISIBLE_DEVICES"),
        },
        "inputs": {
            "implementation": str(IMPLEMENTATION_PATH.relative_to(ROOT)),
            "implementation_sha256": sha256_file(IMPLEMENTATION_PATH),
            "focused_test": str(FOCUSED_TEST_PATH.relative_to(ROOT)),
            "focused_test_sha256": sha256_file(FOCUSED_TEST_PATH),
            "plan": PLAN_PATH,
            "plan_sha256": sha256_file(ROOT / PLAN_PATH),
            "operator_map": OPERATOR_MAP_PATH,
            "operator_map_sha256": sha256_file(ROOT / OPERATOR_MAP_PATH),
            "contract": CONTRACT_PATH,
            "contract_sha256": sha256_file(ROOT / CONTRACT_PATH),
            "plan_review": REVIEW_PATH,
            "plan_review_sha256": sha256_file(ROOT / REVIEW_PATH),
        },
        "synthetic_system": {
            "state_dimension": transition.shape[0],
            "shock_dimension": shock_impact.shape[1],
            "spectral_radius": float(
                np.max(np.abs(np.linalg.eigvals(transition)))
            ),
            "shock_covariance_min_eigenvalue": float(
                np.min(np.linalg.eigvalsh(shock_covariance))
            ),
        },
        "artifacts": [
            "static_manifest.json",
            "static_validation.json",
            "grid_convergence_ledger.json",
        ],
        "nonclaims": [
            "model_extraction_correctness",
            "table5_numerical_agreement",
            "exact_replication",
            "author_runtime_identity",
            "delta_method_standard_errors",
            "gmm_data_replication",
            "publication_readiness",
            "product_readiness",
        ],
    }
    output_dir.mkdir(parents=True, exist_ok=True)
    write_json(output_dir / "grid_convergence_ledger.json", _json_ready(ledger))
    write_json(output_dir / "static_validation.json", _json_ready(validation))
    write_json(output_dir / "static_manifest.json", _json_ready(manifest))
    if not validation["accepted"]:
        raise RuntimeError("synthetic static validation failed")
    return {"manifest": manifest, "validation": validation, "ledger": ledger}


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write-static-evidence", action="store_true")
    parser.add_argument("--output-dir", type=Path)
    args = parser.parse_args(argv)
    if not args.write_static_evidence or args.output_dir is None:
        parser.error("--write-static-evidence and --output-dir are required")
    return args


def main(argv: Sequence[str] | None = None) -> int:
    args = parse_args(argv)
    result = build_static_evidence(args.output_dir)
    print(json.dumps(_json_ready(result["validation"]), indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
