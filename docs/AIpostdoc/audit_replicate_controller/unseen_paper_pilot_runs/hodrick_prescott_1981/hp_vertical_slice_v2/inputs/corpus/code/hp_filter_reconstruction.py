from __future__ import annotations

import argparse
import json
import math
from pathlib import Path


def hp_matrix(size: int, smoothing: float) -> list[list[float]]:
    if size < 4 or smoothing < 0:
        raise ValueError("size must be at least four and smoothing nonnegative")
    matrix = [[1.0 if row == column else 0.0 for column in range(size)] for row in range(size)]
    for row in range(size - 2):
        indices = (row, row + 1, row + 2)
        values = (1.0, -2.0, 1.0)
        for left, left_value in zip(indices, values):
            for right, right_value in zip(indices, values):
                matrix[left][right] += smoothing * left_value * right_value
    return matrix


def matvec(matrix: list[list[float]], vector: list[float]) -> list[float]:
    return [sum(value * vector[column] for column, value in enumerate(row)) for row in matrix]


def dot(left: list[float], right: list[float]) -> float:
    return sum(a * b for a, b in zip(left, right))


def solve_pivoted(matrix: list[list[float]], values: list[float]) -> list[float]:
    size = len(values)
    augmented = [row[:] + [values[index]] for index, row in enumerate(matrix)]
    for column in range(size):
        pivot = max(range(column, size), key=lambda row: abs(augmented[row][column]))
        if abs(augmented[pivot][column]) < 1e-15:
            raise ArithmeticError("singular matrix")
        augmented[column], augmented[pivot] = augmented[pivot], augmented[column]
        scale = augmented[column][column]
        for item in range(column, size + 1):
            augmented[column][item] /= scale
        for row in range(size):
            if row == column:
                continue
            scale = augmented[row][column]
            if scale == 0.0:
                continue
            for item in range(column, size + 1):
                augmented[row][item] -= scale * augmented[column][item]
    return [augmented[row][-1] for row in range(size)]


def solve_conjugate_gradient(
    matrix: list[list[float]],
    values: list[float],
    *,
    tolerance: float = 1e-13,
    maximum_iterations: int = 2000,
) -> list[float]:
    solution = [0.0] * len(values)
    residual = values[:]
    direction = residual[:]
    squared = dot(residual, residual)
    for _ in range(maximum_iterations):
        product = matvec(matrix, direction)
        denominator = dot(direction, product)
        if denominator <= 0:
            raise ArithmeticError("matrix is not positive definite")
        step = squared / denominator
        solution = [value + step * move for value, move in zip(solution, direction)]
        residual = [value - step * move for value, move in zip(residual, product)]
        updated = dot(residual, residual)
        if math.sqrt(updated) <= tolerance:
            return solution
        ratio = updated / squared
        direction = [value + ratio * move for value, move in zip(residual, direction)]
        squared = updated
    raise ArithmeticError("conjugate gradient did not converge")


def hp_trend(values: list[float], smoothing: float, *, solver: str = "pivoted") -> list[float]:
    matrix = hp_matrix(len(values), smoothing)
    if solver == "pivoted":
        return solve_pivoted(matrix, values)
    if solver == "cg":
        return solve_conjugate_gradient(matrix, values)
    raise ValueError(f"unknown solver: {solver}")


def second_differences(values: list[float]) -> list[float]:
    return [values[index + 2] - 2.0 * values[index + 1] + values[index] for index in range(len(values) - 2)]


def objective(values: list[float], trend: list[float], smoothing: float) -> float:
    cycle = [value - level for value, level in zip(values, trend)]
    curvature = second_differences(trend)
    return dot(cycle, cycle) + smoothing * dot(curvature, curvature)


def linear_trend(values: list[float]) -> list[float]:
    size = len(values)
    mean_time = (size - 1) / 2.0
    mean_value = sum(values) / size
    denominator = sum((index - mean_time) ** 2 for index in range(size))
    slope = sum((index - mean_time) * (value - mean_value) for index, value in enumerate(values)) / denominator
    intercept = mean_value - slope * mean_time
    return [intercept + slope * index for index in range(size)]


def maximum_error(left: list[float], right: list[float]) -> float:
    return max(abs(a - b) for a, b in zip(left, right))


def standard_deviation(values: list[float]) -> float:
    mean = sum(values) / len(values)
    return math.sqrt(sum((value - mean) ** 2 for value in values) / len(values))


def lag_one_correlation(values: list[float]) -> float:
    left = values[:-1]
    right = values[1:]
    left_mean = sum(left) / len(left)
    right_mean = sum(right) / len(right)
    covariance = sum((a - left_mean) * (b - right_mean) for a, b in zip(left, right))
    scale = math.sqrt(
        sum((a - left_mean) ** 2 for a in left)
        * sum((b - right_mean) ** 2 for b in right)
    )
    return covariance / scale


def run_reconstruction() -> dict:
    size = 40
    values = [
        4.0
        + 0.025 * index
        + 0.08 * math.sin(2.0 * math.pi * index / 8.0)
        + 0.03 * math.cos(2.0 * math.pi * index / 5.0)
        for index in range(size)
    ]
    # CG has the materially smaller first-order residual for this conditioned
    # system; retain pivoted elimination as the independent implementation.
    source = hp_trend(values, 1600.0, solver="cg")
    independent = hp_trend(values, 1600.0, solver="pivoted")
    matrix = hp_matrix(size, 1600.0)
    residual = [observed - target for observed, target in zip(matvec(matrix, source), values)]
    constant = [3.25] * size
    straight = [1.5 + 0.04 * index for index in range(size)]
    zero = hp_trend(values, 0.0)
    linear = linear_trend(values)
    very_smooth = hp_trend(values, 1e8)
    symmetry_error = 0.0
    columns = []
    for column in range(12):
        unit = [1.0 if row == column else 0.0 for row in range(12)]
        columns.append(hp_trend(unit, 1600.0))
    for row in range(12):
        for column in range(12):
            symmetry_error = max(symmetry_error, abs(columns[column][row] - columns[row][column]))
    sensitivity = {}
    for smoothing in (400.0, 1600.0, 6400.0):
        trend = hp_trend(values, smoothing)
        cycle = [value - level for value, level in zip(values, trend)]
        sensitivity[str(int(smoothing))] = {
            "cycle_standard_deviation": standard_deviation(cycle),
            "cycle_lag_one_correlation": lag_one_correlation(cycle),
        }
    source_objective = objective(values, source, 1600.0)
    linear_objective = objective(values, linear, 1600.0)
    diagnostics = {
        "max_dense_cg_difference": maximum_error(source, independent),
        "max_first_order_residual": max(abs(value) for value in residual),
        "constant_cycle_max": maximum_error(constant, hp_trend(constant, 1600.0)),
        "linear_cycle_max": maximum_error(straight, hp_trend(straight, 1600.0)),
        "lambda_zero_identity_error": maximum_error(values, zero),
        "large_lambda_linear_trend_error": maximum_error(linear, very_smooth),
        "smoother_symmetry_error": symmetry_error,
        "source_objective": source_objective,
        "linear_trend_objective": linear_objective,
        "source_beats_linear_trend": source_objective <= linear_objective,
        "sensitivity": sensitivity,
    }
    vetoes = {
        "dense_cg": diagnostics["max_dense_cg_difference"] <= 1e-9,
        "first_order": diagnostics["max_first_order_residual"] <= 1e-9,
        "constant": diagnostics["constant_cycle_max"] <= 1e-9,
        "linear": diagnostics["linear_cycle_max"] <= 1e-9,
        "lambda_zero": diagnostics["lambda_zero_identity_error"] <= 1e-12,
        "symmetry": diagnostics["smoother_symmetry_error"] <= 1e-9,
        "objective": diagnostics["source_beats_linear_trend"],
    }
    return {
        "schema_version": "hp_filter_reconstruction_result.v1",
        "accepted": all(vetoes.values()),
        "source_contract": {
            "paper_id": "hodrick-prescott-1981",
            "equations": ["HP-EQ-01", "HP-EQ-02", "HP-EQ-03", "HP-EQ-04", "HP-EQ-05", "HP-EQ-06"],
            "lambda": 1600.0,
            "endpoint_contract": "presample_elimination_to_T_minus_2_second_difference_matrix",
        },
        "diagnostics": diagnostics,
        "vetoes": vetoes,
        "candidates": {
            "source-hp": {"score": source_objective},
            "linear-trend": {"score": linear_objective},
        },
        "not_reconstructed": [
            "historical_us_dataset",
            "paper_table_1",
            "paper_figure_1",
            "1980_or_1997_version_identity",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    result = run_reconstruction()
    (args.out / "hp_result.json").write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return 0 if result["accepted"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
