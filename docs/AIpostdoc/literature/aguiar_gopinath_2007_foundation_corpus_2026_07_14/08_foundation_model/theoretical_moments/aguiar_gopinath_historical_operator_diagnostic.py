#!/usr/bin/env python3
"""Compare the archived author HP operator with the accepted point witness.

This is a read-only diagnostic. It consumes the compact accepted state-space
witness and does not launch Matlab, Octave, Dynare, or any retrieved program.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
from typing import Any, Mapping

import numpy as np
from scipy.linalg import solve_discrete_lyapunov


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
CORPUS = HERE.parents[1]
WITNESS_PATH = ROOT / "src/dynaremcp/audit/cases/data/aguiar_gopinath_table5_witness.json"
AUTHOR_DIR = CORPUS / "03_code_and_replication_sources/aguiar_gopinath_author_package_2006"
TARGET_PATH = CORPUS / "06_equation_inventory/table5_complete_printed_target.json"

AUTHOR_N = 500
AUTHOR_M_N = 100
DIAGNOSTIC_GRID = 4096
EXPECTED_AUTHOR_HASHES = {
    "calculate_moments.m": "eae98766d9ff575d520aeb4786d9e930a542f04ac503457b5ec3e83490350e7f",
    "environment.m": "92638c91253d7bca06528707c57814572edb268dcaeb08881ad5b13c3edcdd78",
    "key_moments.m": "4c2c71d0ed19e65c188211431166827983f99d66d01b86d4ccacc85992295094",
    "solve_uhlig.m": "9765937d174581c2aa6eb10f442048674def2542395966678c75d8acd1e2e166",
    "program_notes.pdf": "46993521c618ed328916f3c7ac476fe2164a4b7e22f4310d89141e29dc2c3410",
}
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


class HistoricalOperatorError(ValueError):
    """Raised when a source binding or numerical validity check fails."""


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _finite_matrix(value: Any, name: str) -> np.ndarray:
    array = np.asarray(value, dtype=float)
    if array.ndim != 2 or not np.all(np.isfinite(array)):
        raise HistoricalOperatorError(f"{name} must be a finite matrix")
    return array


def load_bound_inputs() -> tuple[dict[str, Any], dict[str, float]]:
    observed = {name: sha256_file(AUTHOR_DIR / name) for name in EXPECTED_AUTHOR_HASHES}
    if observed != EXPECTED_AUTHOR_HASHES:
        raise HistoricalOperatorError("archived author source hash mismatch")
    witness = json.loads(WITNESS_PATH.read_text(encoding="utf-8"))
    target = json.loads(TARGET_PATH.read_text(encoding="utf-8"))
    if witness.get("schema_version") != "audit_aguiar_gopinath_witness.v1":
        raise HistoricalOperatorError("unexpected compact witness schema")
    if target.get("printed_cell_count") != 160:
        raise HistoricalOperatorError("complete printed target is not validated")
    mexico = next(panel for panel in target["panels"] if panel["panel_id"] == "A")
    paper = {row["row_id"]: float(row["points"][1]) for row in mexico["rows"]}
    if tuple(paper) != MOMENT_NAMES:
        raise HistoricalOperatorError("published target row order mismatch")
    return witness, paper


def author_cumulative_filter(n: int = AUTHOR_N) -> tuple[np.ndarray, np.ndarray]:
    """Reproduce calculate_moments.m lines 107-116 byte-for-byte in meaning."""

    if n != AUTHOR_N:
        raise HistoricalOperatorError("the archived source contract fixes N=500")
    nn_n = 2 * n
    jp = np.arange(1, nn_n + 1, dtype=float)
    jm = np.arange(nn_n, 0, -1, dtype=float)
    hpap = -(0.894**jp) * (0.0561 * np.cos(jp * 0.112) + 0.0558 * np.sin(jp * 0.112))
    hpam = -(0.894**jm) * (0.0561 * np.cos(jm * 0.112) + 0.0558 * np.sin(jm * 0.112))
    cycle = np.concatenate((hpam, np.asarray([1.0 - 0.0561]), hpap))
    cumulative = np.cumsum(cycle)[n : 3 * n + 1]
    lags = np.arange(-n, n + 1, dtype=int)
    if cumulative.shape != (2 * n + 1,) or not np.all(np.isfinite(cumulative)):
        raise HistoricalOperatorError("author cumulative filter construction failed")
    return lags, cumulative


def augmented_growth_system(
    witness: Mapping[str, Any],
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    state = witness["augmented_state"]
    transition = _finite_matrix(state["transition"], "transition")
    impact = _finite_matrix(state["shock_impact"], "shock_impact")
    shock_covariance = _finite_matrix(state["shock_covariance"], "shock_covariance")
    if transition.shape[0] != transition.shape[1] or impact.shape[0] != transition.shape[0]:
        raise HistoricalOperatorError("compact witness dimensions disagree")
    radius = float(np.max(np.abs(np.linalg.eigvals(transition))))
    if radius >= 1.0:
        raise HistoricalOperatorError("compact witness is not stable")
    n = transition.shape[0]
    augmented = np.block(
        [[transition, np.zeros((n, n))], [np.eye(n), np.zeros((n, n))]]
    )
    augmented_impact = np.vstack((impact, np.zeros_like(impact)))
    loadings = {name: np.asarray(value, dtype=float) for name, value in state["loadings"].items()}
    rows = []
    for name in ("y", "c", "i", "nx"):
        loading = loadings[name]
        lagged = -loading.copy()
        if name != "nx":
            lagged += loadings["g"]
        rows.append(np.concatenate((loading, lagged)))
    return augmented, augmented_impact, shock_covariance, np.asarray(rows)


def growth_covariances(
    transition: np.ndarray,
    impact: np.ndarray,
    shock_covariance: np.ndarray,
    loading: np.ndarray,
    *,
    maximum_lag: int,
) -> list[np.ndarray]:
    state_covariance = solve_discrete_lyapunov(
        transition, impact @ shock_covariance @ impact.T
    )
    residual = transition @ state_covariance @ transition.T + impact @ shock_covariance @ impact.T - state_covariance
    if float(np.max(np.abs(residual))) > 1e-11:
        raise HistoricalOperatorError("augmented Lyapunov residual exceeds tolerance")
    covariances = []
    power = np.eye(transition.shape[0])
    for _lag in range(maximum_lag + 1):
        covariances.append(loading @ power @ state_covariance @ loading.T)
        power = transition @ power
    return covariances


def truncated_spectrum(
    covariances: list[np.ndarray], frequencies: np.ndarray
) -> np.ndarray:
    spectrum = np.repeat(covariances[0][None, :, :], len(frequencies), axis=0).astype(complex)
    for lag, covariance in enumerate(covariances[1:], start=1):
        phase = np.exp(-1j * frequencies * lag)
        spectrum += phase[:, None, None] * covariance[None, :, :]
        spectrum += phase.conj()[:, None, None] * covariance.T[None, :, :]
    return spectrum


def filtered_covariances(
    covariances: list[np.ndarray],
    *,
    grid_size: int = DIAGNOSTIC_GRID,
) -> tuple[np.ndarray, np.ndarray, dict[str, float]]:
    if grid_size < 2 * (2 * AUTHOR_N + AUTHOR_M_N) + 1:
        raise HistoricalOperatorError("grid aliases the archived finite-lag operator")
    frequencies = 2.0 * math.pi * np.arange(grid_size) / grid_size - math.pi
    lags, weights = author_cumulative_filter()
    transfer = np.exp(-1j * np.outer(frequencies, lags)) @ weights
    spectrum = truncated_spectrum(covariances, frequencies)
    filtered = np.abs(transfer)[:, None, None] ** 2 * spectrum
    gamma_zero = np.mean(filtered, axis=0)
    gamma_one = np.mean(np.exp(1j * frequencies)[:, None, None] * filtered, axis=0)
    imaginary = max(
        float(np.max(np.abs(np.imag(gamma_zero)))),
        float(np.max(np.abs(np.imag(gamma_one)))),
    )
    if imaginary > 1e-10:
        raise HistoricalOperatorError("historical operator has a material imaginary residual")
    zero = np.real(gamma_zero)
    one = np.real(gamma_one)
    symmetry = float(np.max(np.abs(zero - zero.T)))
    if symmetry > 1e-10:
        raise HistoricalOperatorError("historical lag-zero covariance is not symmetric")
    return (zero + zero.T) / 2.0, one, {
        "grid_size": float(grid_size),
        "max_imaginary_residual": imaginary,
        "lag_zero_symmetry_error": symmetry,
    }


def table5_rows(level_zero: np.ndarray, level_one: np.ndarray, growth_zero: np.ndarray, growth_one: np.ndarray) -> dict[str, float]:
    variances = np.diag(level_zero)
    if np.any(variances <= 0.0) or growth_zero[0, 0] <= 0.0:
        raise HistoricalOperatorError("historical operator produced nonpositive variance")
    scale = np.sqrt(variances)
    rows = {
        "sigma_y": 100.0 * scale[0],
        "sigma_delta_y": 100.0 * math.sqrt(float(growth_zero[0, 0])),
        "sigma_c_over_sigma_y": scale[1] / scale[0],
        "sigma_i_over_sigma_y": scale[2] / scale[0],
        "sigma_nx_over_sigma_y": scale[3] / scale[0],
        "rho_y": level_one[0, 0] / variances[0],
        "rho_delta_y": growth_one[0, 0] / growth_zero[0, 0],
        "rho_y_nx": level_zero[0, 3] / (scale[0] * scale[3]),
        "rho_y_c": level_zero[0, 1] / (scale[0] * scale[1]),
        "rho_y_i": level_zero[0, 2] / (scale[0] * scale[2]),
    }
    if tuple(rows) != MOMENT_NAMES or not all(math.isfinite(value) for value in rows.values()):
        raise HistoricalOperatorError("historical moment inventory failed")
    return {name: float(value) for name, value in rows.items()}


def build_diagnostic() -> dict[str, Any]:
    witness, paper = load_bound_inputs()
    transition, impact, shock_covariance, loading = augmented_growth_system(witness)
    author_covariances = growth_covariances(
        transition,
        impact,
        shock_covariance,
        loading,
        maximum_lag=AUTHOR_M_N,
    )
    level_zero, level_one, diagnostics = filtered_covariances(author_covariances)
    growth_zero = author_covariances[0][0:1, 0:1]
    growth_one = author_covariances[1][0:1, 0:1]
    historical = table5_rows(level_zero, level_one, growth_zero, growth_one)
    spectral = {name: float(witness["moments"][name]) for name in MOMENT_NAMES}

    comparisons = []
    for name in MOMENT_NAMES:
        comparisons.append(
            {
                "row": name,
                "paper": paper[name],
                "accepted_spectral": spectral[name],
                "archived_author_operator": historical[name],
                "accepted_spectral_rounded_2dp": round(spectral[name], 2),
                "archived_author_operator_rounded_2dp": round(historical[name], 2),
                "spectral_printed_agreement": round(spectral[name], 2) == paper[name],
                "archived_operator_printed_agreement": round(historical[name], 2) == paper[name],
                "operator_shift": historical[name] - spectral[name],
            }
        )
    spectral_matches = sum(row["spectral_printed_agreement"] for row in comparisons)
    historical_matches = sum(row["archived_operator_printed_agreement"] for row in comparisons)
    resolved_rows = [
        row["row"]
        for row in comparisons
        if not row["spectral_printed_agreement"] and row["archived_operator_printed_agreement"]
    ]
    return {
        "schema_version": "aguiar_gopinath_historical_operator_diagnostic.v1",
        "status": "explanatory_read_only_no_model_execution",
        "source_contract": {
            "N": AUTHOR_N,
            "M_n": AUTHOR_M_N,
            "coefficients": [0.894, 0.0561, 0.0558, 0.112],
            "source": "archived author calculate_moments.m lines 107-155",
        },
        "input_witness_sha256": sha256_file(WITNESS_PATH),
        "accepted_spectral_printed_matches": spectral_matches,
        "archived_operator_printed_matches": historical_matches,
        "newly_matching_rows": resolved_rows,
        "comparisons": comparisons,
        "numerical_diagnostics": diagnostics,
        "interpretation": (
            "The archived operator is a source-grounded discriminating diagnostic on the accepted "
            "third-party decision rule. It identifies the filter/truncation contribution but cannot "
            "isolate historical model-solution or mu_g effects without executing the recovered runtime."
        ),
        "nonclaims": [
            "author_program_executed",
            "historical_runtime_identity",
            "causal_explanation_if_nonfilter_inputs_differ",
            "complete_table5_replication",
            "paper_correctness",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = build_diagnostic()
    payload = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output is None:
        print(payload, end="")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(payload, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
