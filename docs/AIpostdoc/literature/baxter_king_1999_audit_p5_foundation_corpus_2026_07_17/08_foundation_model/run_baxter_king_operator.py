from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import scipy.signal
import statsmodels
from statsmodels.tsa.filters.bk_filter import bkfilter


EXPECTED_STATSMODELS_VERSION = "0.14.6"
EXPECTED_INSTALLED_SOURCE_SHA256 = (
    "39c9476316b43d499f4a240ab35f27b68bd1f221729ed060d9579a8f63a38c9b"
)
LOW = 6
HIGH = 32
K = 12
TOLERANCE = 1e-12


def paper_weights(low: int = LOW, high: int = HIGH, k: int = K) -> np.ndarray:
    omega_1 = 2.0 * np.pi / high
    omega_2 = 2.0 * np.pi / low
    weights = np.zeros(2 * k + 1, dtype=np.float64)
    weights[k] = (omega_2 - omega_1) / np.pi
    indices = np.arange(1, k + 1, dtype=np.float64)
    positive = (
        np.sin(omega_2 * indices) - np.sin(omega_1 * indices)
    ) / (np.pi * indices)
    weights[k + 1 :] = positive
    weights[:k] = positive[::-1]
    return weights - weights.mean()


def unconstrained_weights(
    low: int = LOW, high: int = HIGH, k: int = K
) -> np.ndarray:
    omega_1 = 2.0 * np.pi / high
    omega_2 = 2.0 * np.pi / low
    weights = np.zeros(2 * k + 1, dtype=np.float64)
    weights[k] = (omega_2 - omega_1) / np.pi
    indices = np.arange(1, k + 1, dtype=np.float64)
    positive = (
        np.sin(omega_2 * indices) - np.sin(omega_1 * indices)
    ) / (np.pi * indices)
    weights[k + 1 :] = positive
    weights[:k] = positive[::-1]
    return weights


def installed_source_hash() -> tuple[str, str]:
    source_path = Path(__import__("statsmodels.tsa.filters.bk_filter", fromlist=["x"]).__file__)
    return source_path.as_posix(), hashlib.sha256(source_path.read_bytes()).hexdigest()


def deterministic_input() -> np.ndarray:
    time = np.arange(96, dtype=np.float64)
    return (
        3.0
        + 0.02 * time
        + 0.25 * np.sin(2.0 * np.pi * time / 4.0)
        + 1.5 * np.sin(2.0 * np.pi * time / 10.0)
        + 0.75 * np.cos(2.0 * np.pi * time / 40.0)
    )


def second_deterministic_input() -> np.ndarray:
    time = np.arange(96, dtype=np.float64)
    return (
        -1.0
        + 0.001 * time**2
        + 0.4 * np.cos(2.0 * np.pi * time / 7.0)
        - 0.2 * np.sin(2.0 * np.pi * time / 18.0)
    )


def comparator_impulse_response() -> np.ndarray:
    impulse = np.zeros(4 * K + 1, dtype=np.float64)
    impulse[2 * K] = 1.0
    return np.asarray(bkfilter(impulse, LOW, HIGH, K))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    source_path, source_sha256 = installed_source_hash()
    weights = paper_weights()
    raw_weights = unconstrained_weights()
    series = deterministic_input()
    second_series = second_deterministic_input()
    paper_output = scipy.signal.fftconvolve(series, weights, mode="valid")
    comparator_output = np.asarray(bkfilter(series, LOW, HIGH, K))
    comparator_weights = comparator_impulse_response()
    constant_output = scipy.signal.fftconvolve(
        np.ones_like(series), weights, mode="valid"
    )
    scaled_output = scipy.signal.fftconvolve(2.5 * series, weights, mode="valid")
    first_plus_second = scipy.signal.fftconvolve(
        series + second_series, weights, mode="valid"
    )
    separate_sum = paper_output + scipy.signal.fftconvolve(
        second_series, weights, mode="valid"
    )

    max_formula_error = float(np.max(np.abs(paper_output - comparator_output)))
    max_operator_weight_error = float(np.max(np.abs(weights - comparator_weights)))
    unconstrained_operator_weight_error = float(
        np.max(np.abs(raw_weights - comparator_weights))
    )
    max_constant_error = float(np.max(np.abs(constant_output)))
    max_homogeneity_error = float(
        np.max(np.abs(scaled_output - 2.5 * paper_output))
    )
    max_additivity_error = float(np.max(np.abs(first_plus_second - separate_sum)))
    max_linearity_error = max(max_homogeneity_error, max_additivity_error)
    symmetry_error = float(np.max(np.abs(weights - weights[::-1])))
    weight_sum_error = float(abs(weights.sum()))
    expected_length = len(series) - 2 * K
    installed_version_match = statsmodels.__version__ == EXPECTED_STATSMODELS_VERSION
    installed_source_match = source_sha256 == EXPECTED_INSTALLED_SOURCE_SHA256

    payload = {
        "schema_version": "baxter_king_operator_result.v1",
        "parameters": {"low": LOW, "high": HIGH, "K": K},
        "tolerance": TOLERANCE,
        "statsmodels_version": statsmodels.__version__,
        "expected_statsmodels_version": EXPECTED_STATSMODELS_VERSION,
        "installed_version_match": installed_version_match,
        "installed_source_path": source_path,
        "installed_source_sha256": source_sha256,
        "expected_installed_source_sha256": EXPECTED_INSTALLED_SOURCE_SHA256,
        "installed_source_match": installed_source_match,
        "max_formula_error": max_formula_error,
        "max_operator_weight_error": max_operator_weight_error,
        "unconstrained_operator_weight_error": unconstrained_operator_weight_error,
        "weight_sum_error": weight_sum_error,
        "max_constant_error": max_constant_error,
        "max_linearity_error": max_linearity_error,
        "max_homogeneity_error": max_homogeneity_error,
        "max_additivity_error": max_additivity_error,
        "symmetry_error": symmetry_error,
        "output_length": int(len(paper_output)),
        "expected_output_length": expected_length,
        "output_length_match": len(paper_output) == expected_length,
        "candidates": {
            "source-constrained-filter": {"score": max_operator_weight_error},
            "unconstrained-truncation": {
                "score": unconstrained_operator_weight_error
            },
        },
    }
    (args.out / "result.json").write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
