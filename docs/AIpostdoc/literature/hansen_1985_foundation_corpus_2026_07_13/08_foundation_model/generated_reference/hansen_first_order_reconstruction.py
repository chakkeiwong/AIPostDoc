#!/usr/bin/env python3
"""Independent first-order Hansen (1985) reconstruction.

This is a source-derived modern first-order implementation. It does not import
Dynare output and does not reproduce Hansen's original approximation algorithm.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import os
import platform
import subprocess
import sys
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Iterable

import numpy as np
import scipy
from scipy import linalg, optimize, stats


BETA = 0.99
DELTA = 0.025
THETA = 0.36
GAMMA = 0.95
LEISURE_WEIGHT = 2.0
PRINTED_H0 = 0.53
SHOCK_SD = 0.00712
HP_LAMBDA = 1600.0
FULL_SEEDS = (2026071301, 2026071302, 2026071303, 2026071304, 2026071305)
BOOTSTRAP_DRAWS = 9999
TARGETS = {
    "divisible": {"mean": 0.06, "sample_sd": 0.07},
    "indivisible": {"mean": 0.05, "sample_sd": 0.07},
}
VARIABLES = ("output", "consumption", "investment", "capital", "hours", "productivity")
BRANCHES = ("divisible", "indivisible")
SOURCE_HASHES = {
    "paper": "efaa8741ea20807212bdbad14a123ea2e94b5637ed124bc078709ae3ebcf00c1",
    "pinned_model": "e2ce4e5faf0ce7392299c5636fe6222576fb8ca8c75b2799a8937011c642dcc3",
    "helper": "656f76aff86f3f3738853b589df5f17cd102d8962e86f02ca81e234d5a823280",
}
PLAN_PATH = "docs/plans/audit_replicate_fresh_paper_pilot_phase03_hansen_first_order_cpu_reconstruction_2026_07_13.md"
RESULT_PATH = "docs/AIpostdoc/results/audit_replicate_fresh_paper_pilot_phase03_hansen_first_order_cpu_reconstruction_2026_07_13.md"
ROOT = Path(__file__).resolve().parents[6]


@dataclass(frozen=True)
class SteadyState:
    branch: str
    h0: float
    q: float
    leisure_coefficient: float
    hours: float
    capital: float
    output: float
    consumption: float
    investment: float
    productivity: float
    rental: float
    wage: float


@dataclass(frozen=True)
class Policy:
    branch: str
    h0: float
    transition: np.ndarray
    controls: np.ndarray
    candidate_capital_roots: tuple[float, ...]
    stable_capital_root: float
    max_linear_residual: float
    max_nonlinear_jacobian_residual: float


def _canonical_json_bytes(value: Any) -> bytes:
    return (json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n").encode("utf-8")


def _write_json(path: Path, value: Any) -> None:
    path.write_bytes(_canonical_json_bytes(value))


def _sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def _sha256_file(path: Path) -> str:
    return _sha256_bytes(path.read_bytes())


def _git_value(*args: str) -> str | None:
    try:
        result = subprocess.run(
            ["git", *args],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return None
    return result.stdout.strip() or None


def steady_state(branch: str, h0: float = PRINTED_H0) -> SteadyState:
    if branch not in BRANCHES:
        raise ValueError(f"unknown branch: {branch}")
    q = 1.0 / BETA - (1.0 - DELTA)
    leisure_coefficient = -LEISURE_WEIGHT * math.log(1.0 - h0) / h0
    if branch == "divisible":
        hours = ((1.0 - THETA) * q) / (
            (1.0 - THETA) * q + LEISURE_WEIGHT * (q - THETA * DELTA)
        )
    else:
        hours = ((1.0 - THETA) * q) / (
            leisure_coefficient * (q - THETA * DELTA)
        )
    capital_hours = (q / THETA) ** (1.0 / (THETA - 1.0))
    capital = hours * capital_hours
    output = capital**THETA * hours ** (1.0 - THETA)
    investment = DELTA * capital
    consumption = output - investment
    productivity = output / hours
    rental = THETA * output / capital
    wage = (1.0 - THETA) * output / hours
    return SteadyState(
        branch=branch,
        h0=h0,
        q=q,
        leisure_coefficient=leisure_coefficient,
        hours=hours,
        capital=capital,
        output=output,
        consumption=consumption,
        investment=investment,
        productivity=productivity,
        rental=rental,
        wage=wage,
    )


def exact_equal_hours_h0() -> float:
    divisible_hours = steady_state("divisible").hours

    def obligation(h0: float) -> float:
        return -math.log(1.0 - h0) / h0 - 1.0 / (1.0 - divisible_hours)

    return float(optimize.brentq(obligation, 0.01, 0.99, xtol=1e-14, rtol=1e-14))


def steady_state_residuals(ss: SteadyState) -> dict[str, float]:
    if ss.branch == "divisible":
        labor_rhs = LEISURE_WEIGHT * ss.consumption / (1.0 - ss.hours)
    else:
        labor_rhs = ss.leisure_coefficient * ss.consumption
    return {
        "production": ss.output - ss.capital**THETA * ss.hours ** (1.0 - THETA),
        "resource": ss.consumption + ss.investment - ss.output,
        "capital_law": ss.investment - DELTA * ss.capital,
        "euler": 1.0 - BETA * (ss.rental + 1.0 - DELTA),
        "labor": ss.wage - labor_rhs,
        "rental": ss.rental - THETA * ss.output / ss.capital,
        "wage": ss.wage - (1.0 - THETA) * ss.output / ss.hours,
    }


def _static_control_matrix(ss: SteadyState, capital_rule: float, technology_rule: float) -> np.ndarray:
    output_capital = ss.output / ss.capital
    consumption_capital = ss.consumption / ss.capital
    labor_curvature = 1.0 / (1.0 - ss.hours) if ss.branch == "divisible" else 1.0
    lhs = np.array(
        [
            [1.0, 0.0, -(1.0 - THETA)],
            [1.0, -1.0, -labor_curvature],
            [output_capital, -consumption_capital, 0.0],
        ],
        dtype=float,
    )
    rhs = np.array(
        [
            [THETA, 1.0],
            [0.0, 0.0],
            [capital_rule - (1.0 - DELTA), technology_rule],
        ],
        dtype=float,
    )
    return np.linalg.solve(lhs, rhs)


def _linear_euler_residual(ss: SteadyState, transition: np.ndarray, controls: np.ndarray) -> np.ndarray:
    consumption = controls[1]
    rental = controls[0] - np.array([1.0, 0.0])
    return (consumption - BETA * ss.q * rental) @ transition - consumption


def _capital_euler_residual(ss: SteadyState, capital_rule: float) -> float:
    controls = _static_control_matrix(ss, capital_rule, 0.0)
    transition = np.array([[capital_rule, 0.0], [0.0, GAMMA]])
    return float(_linear_euler_residual(ss, transition, controls)[0])


def _polynomial_from_three_values(function: Any) -> np.ndarray:
    at_minus_one = float(function(-1.0))
    at_zero = float(function(0.0))
    at_one = float(function(1.0))
    quadratic = 0.5 * (at_minus_one + at_one - 2.0 * at_zero)
    linear = 0.5 * (at_one - at_minus_one)
    return np.array([quadratic, linear, at_zero], dtype=float)


def _nonlinear_equilibrium_residuals(
    ss: SteadyState,
    transition: np.ndarray,
    controls: np.ndarray,
    state: np.ndarray,
) -> np.ndarray:
    output_hat, consumption_hat, hours_hat = controls @ state
    next_state = transition @ state
    next_output_hat, next_consumption_hat, _ = controls @ next_state

    capital = ss.capital * math.exp(float(state[0]))
    technology = math.exp(float(state[1]))
    output = ss.output * math.exp(float(output_hat))
    consumption = ss.consumption * math.exp(float(consumption_hat))
    hours = ss.hours * math.exp(float(hours_hat))
    next_capital = ss.capital * math.exp(float(next_state[0]))
    next_output = ss.output * math.exp(float(next_output_hat))
    next_consumption = ss.consumption * math.exp(float(next_consumption_hat))
    next_rental = THETA * next_output / next_capital

    wage = (1.0 - THETA) * output / hours
    if ss.branch == "divisible":
        labor_rhs = LEISURE_WEIGHT * consumption / (1.0 - hours)
    else:
        labor_rhs = ss.leisure_coefficient * consumption

    return np.array(
        [
            math.log(output)
            - math.log(technology)
            - THETA * math.log(capital)
            - (1.0 - THETA) * math.log(hours),
            math.log(wage / labor_rhs),
            (consumption + next_capital - output - (1.0 - DELTA) * capital) / ss.output,
            (1.0 / consumption - BETA * (next_rental + 1.0 - DELTA) / next_consumption)
            * ss.consumption,
        ],
        dtype=float,
    )


def solve_policy(branch: str, h0: float = PRINTED_H0) -> Policy:
    ss = steady_state(branch, h0)
    coefficients = _polynomial_from_three_values(lambda root: _capital_euler_residual(ss, root))
    raw_roots = np.roots(coefficients)
    real_roots = sorted(
        float(root.real)
        for root in raw_roots
        if abs(float(root.imag)) < 1e-10
    )
    stable_roots = [root for root in real_roots if abs(root) < 1.0]
    if len(stable_roots) != 1:
        raise RuntimeError(f"{branch}: expected one stable capital root, got {real_roots}")
    capital_rule = stable_roots[0]

    def technology_euler(technology_rule: float) -> float:
        controls = _static_control_matrix(ss, capital_rule, technology_rule)
        transition = np.array([[capital_rule, technology_rule], [0.0, GAMMA]])
        return float(_linear_euler_residual(ss, transition, controls)[1])

    intercept = technology_euler(0.0)
    slope = technology_euler(1.0) - intercept
    if abs(slope) < 1e-14:
        raise RuntimeError(f"{branch}: degenerate technology policy equation")
    technology_rule = -intercept / slope
    transition = np.array([[capital_rule, technology_rule], [0.0, GAMMA]], dtype=float)
    controls = _static_control_matrix(ss, capital_rule, technology_rule)
    linear_residual = float(np.max(np.abs(_linear_euler_residual(ss, transition, controls))))

    step = 1e-5
    basis = np.eye(2)
    jacobian = np.column_stack(
        [
            (
                _nonlinear_equilibrium_residuals(ss, transition, controls, step * basis[index])
                - _nonlinear_equilibrium_residuals(ss, transition, controls, -step * basis[index])
            )
            / (2.0 * step)
            for index in range(2)
        ]
    )
    jacobian_residual = float(np.max(np.abs(jacobian)))
    return Policy(
        branch=branch,
        h0=h0,
        transition=transition,
        controls=controls,
        candidate_capital_roots=tuple(real_roots),
        stable_capital_root=capital_rule,
        max_linear_residual=linear_residual,
        max_nonlinear_jacobian_residual=jacobian_residual,
    )


def hp_cycle(series: np.ndarray, smoothing: float = HP_LAMBDA) -> tuple[np.ndarray, float]:
    values = np.asarray(series, dtype=float)
    if values.ndim != 1 or values.size < 3:
        raise ValueError("HP filter requires a one-dimensional series of length at least three")
    difference = np.zeros((values.size - 2, values.size), dtype=float)
    indices = np.arange(values.size - 2)
    difference[indices, indices] = 1.0
    difference[indices, indices + 1] = -2.0
    difference[indices, indices + 2] = 1.0
    system = np.eye(values.size) + smoothing * (difference.T @ difference)
    trend = linalg.solve(system, values, assume_a="pos", check_finite=True)
    relative_residual = float(
        np.linalg.norm(system @ trend - values, ord=np.inf)
        / max(1.0, np.linalg.norm(values, ord=np.inf))
    )
    return values - trend, relative_residual


def simulate_logs(policy: Policy, shocks: np.ndarray, initial_state: np.ndarray | None = None) -> dict[str, np.ndarray]:
    shocks = np.asarray(shocks, dtype=float)
    periods = int(shocks.size)
    pre_shock_state = np.zeros(2, dtype=float) if initial_state is None else np.asarray(initial_state, dtype=float).copy()
    if pre_shock_state.shape != (2,):
        raise ValueError("initial_state must have shape (2,)")
    states = np.zeros((periods, 2), dtype=float)
    next_capital = np.zeros(periods, dtype=float)
    output = np.zeros(periods, dtype=float)
    consumption = np.zeros(periods, dtype=float)
    hours = np.zeros(periods, dtype=float)

    for period in range(periods):
        current_state = np.array(
            [pre_shock_state[0], GAMMA * pre_shock_state[1] + shocks[period]],
            dtype=float,
        )
        states[period] = current_state
        output[period], consumption[period], hours[period] = policy.controls @ current_state
        next_capital[period] = policy.transition[0] @ current_state
        pre_shock_state = np.array([next_capital[period], current_state[1]], dtype=float)

    ss = steady_state(policy.branch, policy.h0)
    paper_capital = states[:, 0]
    code_capital = next_capital
    investment_log_deviation = (
        ss.capital / ss.investment
        * (code_capital - (1.0 - DELTA) * paper_capital)
    )
    productivity = output - hours
    return {
        "output": output,
        "consumption": consumption,
        "investment": investment_log_deviation,
        "capital_paper": paper_capital,
        "capital_code": code_capital,
        "hours": hours,
        "productivity": productivity,
        "technology": states[:, 1],
        "terminal_pre_shock_state": pre_shock_state,
    }


def replication_moments(logs: dict[str, np.ndarray]) -> tuple[dict[str, float], float]:
    filtered: dict[str, np.ndarray] = {}
    maximum_hp_residual = 0.0
    for variable in ("output", "consumption", "investment", "capital_paper", "capital_code", "hours", "productivity"):
        filtered[variable], residual = hp_cycle(logs[variable])
        maximum_hp_residual = max(maximum_hp_residual, residual)
    output_cycle = filtered["output"]
    result: dict[str, float] = {}
    measurement_map = {
        "output": "output",
        "consumption": "consumption",
        "investment": "investment",
        "capital": "capital_paper",
        "hours": "hours",
        "productivity": "productivity",
    }
    for reported_name, source_name in measurement_map.items():
        cycle = filtered[source_name]
        result[f"sd_{reported_name}"] = float(np.std(cycle, ddof=1) * 100.0)
        result[f"corr_{reported_name}"] = float(np.corrcoef(output_cycle, cycle)[0, 1])
    result["corr_capital_paper"] = result.pop("corr_capital")
    result["corr_capital_code"] = float(np.corrcoef(output_cycle, filtered["capital_code"])[0, 1])
    return result, maximum_hp_residual


def target_band(branch: str) -> tuple[float, float]:
    target = TARGETS[branch]
    half_width = stats.t.ppf(0.975, 99) * target["sample_sd"] / math.sqrt(100.0) + 0.005
    return target["mean"] - half_width, target["mean"] + half_width


def distance_to_interval(value: float, interval: tuple[float, float]) -> float:
    low, high = interval
    return max(low - value, 0.0, value - high)


def timing_loss(paper_mean: float, code_mean: float, interval: tuple[float, float]) -> float:
    return distance_to_interval(paper_mean, interval) - distance_to_interval(code_mean, interval)


def mean_summary(values: Iterable[float]) -> dict[str, float]:
    sample = np.asarray(tuple(values), dtype=float)
    if sample.size < 2:
        raise ValueError("mean summary requires at least two values")
    mean = float(np.mean(sample))
    sample_sd = float(np.std(sample, ddof=1))
    se = sample_sd / math.sqrt(sample.size)
    critical = float(stats.t.ppf(0.975, sample.size - 1))
    return {
        "n": int(sample.size),
        "mean": mean,
        "sample_sd": sample_sd,
        "mc_se": se,
        "ci_low": mean - critical * se,
        "ci_high": mean + critical * se,
    }


def _bootstrap_seed(branch: str, batch_index: int | None = None) -> int:
    if batch_index is None:
        return 2026071491 if branch == "divisible" else 2026071492
    return (2026071391 if branch == "divisible" else 2026071401) + batch_index


def bootstrap_timing(
    paper: np.ndarray,
    code: np.ndarray,
    branch: str,
    seed: int,
    strata: np.ndarray | None = None,
    draws: int = BOOTSTRAP_DRAWS,
) -> dict[str, float | int]:
    paper = np.asarray(paper, dtype=float)
    code = np.asarray(code, dtype=float)
    if paper.shape != code.shape or paper.ndim != 1:
        raise ValueError("paired timing arrays must be equal one-dimensional shapes")
    interval = target_band(branch)
    rng = np.random.default_rng(seed)
    if strata is None:
        strata = np.zeros(paper.size, dtype=int)
    else:
        strata = np.asarray(strata, dtype=int)
        if strata.shape != paper.shape:
            raise ValueError("strata shape mismatch")
    labels = np.unique(strata)
    boot_paper = np.empty(draws, dtype=float)
    boot_code = np.empty(draws, dtype=float)
    for draw in range(draws):
        paper_means = []
        code_means = []
        for label in labels:
            positions = np.flatnonzero(strata == label)
            selected = positions[rng.integers(0, positions.size, size=positions.size)]
            paper_means.append(float(np.mean(paper[selected])))
            code_means.append(float(np.mean(code[selected])))
        boot_paper[draw] = float(np.mean(paper_means))
        boot_code[draw] = float(np.mean(code_means))
    losses = np.array(
        [timing_loss(paper_mean, code_mean, interval) for paper_mean, code_mean in zip(boot_paper, boot_code)],
        dtype=float,
    )
    quantiles = lambda values: np.quantile(values, [0.025, 0.975], method="linear")
    loss_ci = quantiles(losses)
    paper_ci = quantiles(boot_paper)
    code_ci = quantiles(boot_code)
    paper_mean = float(np.mean([np.mean(paper[strata == label]) for label in labels]))
    code_mean = float(np.mean([np.mean(code[strata == label]) for label in labels]))
    return {
        "seed": seed,
        "draws": draws,
        "paper_mean": paper_mean,
        "paper_ci_low": float(paper_ci[0]),
        "paper_ci_high": float(paper_ci[1]),
        "code_mean": code_mean,
        "code_ci_low": float(code_ci[0]),
        "code_ci_high": float(code_ci[1]),
        "D": timing_loss(paper_mean, code_mean, interval),
        "D_ci_low": float(loss_ci[0]),
        "D_ci_high": float(loss_ci[1]),
        "target_band_low": interval[0],
        "target_band_high": interval[1],
    }


def classify_timing(batch_results: dict[str, list[dict[str, float]]], pooled: dict[str, dict[str, float]]) -> dict[str, Any]:
    branch_status: dict[str, dict[str, Any]] = {}
    for branch in BRANCHES:
        batch_losses = [result["D"] for result in batch_results[branch]]
        negative_batches = [index + 1 for index, value in enumerate(batch_losses) if value < 0.0]
        nonnegative_batches = [index + 1 for index, value in enumerate(batch_losses) if value >= 0.0]
        directional_support = pooled[branch]["D_ci_high"] < 0.0 and len(negative_batches) >= 4
        directional_rejection = pooled[branch]["D_ci_low"] >= 0.0 and len(nonnegative_batches) >= 4
        target_intersection = not (
            pooled[branch]["paper_ci_high"] < pooled[branch]["target_band_low"]
            or pooled[branch]["paper_ci_low"] > pooled[branch]["target_band_high"]
        )
        branch_status[branch] = {
            "negative_batch_indices": negative_batches,
            "nonnegative_batch_indices": nonnegative_batches,
            "directional_support": directional_support,
            "directional_rejection": directional_rejection,
            "paper_ci_intersects_target_band": target_intersection,
        }
    strong = all(
        branch_status[branch]["directional_support"]
        and len(branch_status[branch]["negative_batch_indices"]) == 5
        and branch_status[branch]["paper_ci_intersects_target_band"]
        for branch in BRANCHES
    )
    weak = not strong and all(branch_status[branch]["directional_support"] for branch in BRANCHES)
    rejected = all(branch_status[branch]["directional_rejection"] for branch in BRANCHES)
    mixed = (
        branch_status["divisible"]["directional_support"]
        and branch_status["indivisible"]["directional_rejection"]
    ) or (
        branch_status["indivisible"]["directional_support"]
        and branch_status["divisible"]["directional_rejection"]
    )
    if strong:
        verdict = "STRONG_SUPPORT"
    elif weak:
        verdict = "WEAK_SUPPORT"
    elif rejected:
        verdict = "REJECTED"
    elif mixed:
        verdict = "MIXED"
    else:
        verdict = "INCONCLUSIVE"
    return {"verdict": verdict, "branches": branch_status}


def _draw_primary_shocks(seed: int, replications: int, periods: int) -> np.ndarray:
    return np.random.default_rng(seed).normal(0.0, SHOCK_SD, size=(replications, periods))


def _draw_burn_prefix(seed: int, replication_index: int, burn_in: int) -> np.ndarray:
    generator = np.random.default_rng(np.random.SeedSequence([seed, replication_index, burn_in]))
    return generator.normal(0.0, SHOCK_SD, size=burn_in)


def _row_for_replication(
    branch: str,
    batch_seed: int,
    replication_index: int,
    periods: int,
    generated: int,
    discarded: int,
    sensitivity: str,
    moments: dict[str, float],
    shock_hash: str,
    maximum_hp_residual: float,
    h0: float,
    prefix_seed_components: list[int] | None = None,
    prefix_sha256: str | None = None,
) -> dict[str, Any]:
    return {
        "branch": branch,
        "batch_seed": batch_seed,
        "replication_index_zero_based": replication_index,
        "sensitivity": sensitivity,
        "h0": h0,
        "initial_pre_first_shock_state_k0_zminus1": [0.0, 0.0],
        "generated_periods": generated,
        "discarded_periods": discarded,
        "retained_periods": periods,
        "shock_sha256": shock_hash,
        "max_hp_normal_equation_relative_residual": maximum_hp_residual,
        "burn_prefix_seed_components": prefix_seed_components,
        "burn_prefix_sha256": prefix_sha256,
        **moments,
    }


def run_replications(
    policies: dict[str, Policy],
    exact_h0_policies: dict[str, Policy] | None,
    seeds: tuple[int, ...],
    replications: int,
    periods: int,
    burn_in_sensitivity: int,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    primary_rows: list[dict[str, Any]] = []
    sensitivity_rows: list[dict[str, Any]] = []
    seed_manifest: dict[str, Any] = {"batches": []}
    for seed in seeds:
        shocks = _draw_primary_shocks(seed, replications, periods)
        batch_hash = _sha256_bytes(shocks.tobytes(order="C"))
        seed_manifest["batches"].append(
            {
                "seed": seed,
                "replications": replications,
                "periods": periods,
                "shock_array_sha256": batch_hash,
                "paired_across_branches": True,
            }
        )
        for replication_index in range(replications):
            retained_shocks = shocks[replication_index]
            shock_hash = _sha256_bytes(retained_shocks.tobytes(order="C"))
            for branch in BRANCHES:
                logs = simulate_logs(policies[branch], retained_shocks)
                moments, hp_residual = replication_moments(logs)
                primary_rows.append(
                    _row_for_replication(
                        branch,
                        seed,
                        replication_index,
                        periods,
                        periods,
                        0,
                        "primary_printed_h0_no_burn_in",
                        moments,
                        shock_hash,
                        hp_residual,
                        PRINTED_H0,
                    )
                )
                if exact_h0_policies is not None:
                    exact_logs = simulate_logs(exact_h0_policies[branch], retained_shocks)
                    exact_moments, exact_hp_residual = replication_moments(exact_logs)
                    sensitivity_rows.append(
                        _row_for_replication(
                            branch,
                            seed,
                            replication_index,
                            periods,
                            periods,
                            0,
                            "exact_equal_hours_h0_no_burn_in",
                            exact_moments,
                            shock_hash,
                            exact_hp_residual,
                            exact_h0_policies[branch].h0,
                        )
                    )
            if burn_in_sensitivity > 0:
                prefix = _draw_burn_prefix(seed, replication_index, burn_in_sensitivity)
                prefix_hash = _sha256_bytes(prefix.tobytes(order="C"))
                combined_shocks = np.concatenate((prefix, retained_shocks))
                if not np.array_equal(combined_shocks[-periods:], retained_shocks):
                    raise RuntimeError("burn-in retained shock suffix mismatch")
                for branch in BRANCHES:
                    combined_logs = simulate_logs(policies[branch], combined_shocks)
                    retained_logs = {
                        key: value[-periods:] if isinstance(value, np.ndarray) and value.ndim == 1 else value
                        for key, value in combined_logs.items()
                    }
                    moments, hp_residual = replication_moments(retained_logs)
                    sensitivity_rows.append(
                        _row_for_replication(
                            branch,
                            seed,
                            replication_index,
                            periods,
                            periods + burn_in_sensitivity,
                            burn_in_sensitivity,
                            "burn_in_200_printed_h0",
                            moments,
                            shock_hash,
                            hp_residual,
                            PRINTED_H0,
                            [seed, replication_index, burn_in_sensitivity],
                            prefix_hash,
                        )
                    )
    return primary_rows, sensitivity_rows, seed_manifest


def _aggregate_table(rows: list[dict[str, Any]], sensitivity: str) -> list[dict[str, Any]]:
    selected = [row for row in rows if row["sensitivity"] == sensitivity]
    output: list[dict[str, Any]] = []
    for branch in BRANCHES:
        branch_rows = [row for row in selected if row["branch"] == branch]
        batch_seeds = sorted({int(row["batch_seed"]) for row in branch_rows})
        scopes: list[tuple[str, int | str, list[dict[str, Any]]]] = [
            (f"batch_{index + 1}", seed, [row for row in branch_rows if row["batch_seed"] == seed])
            for index, seed in enumerate(batch_seeds)
        ]
        scopes.append(("pooled_equal_batch_weight", "all", branch_rows))
        for scope, batch_seed, scoped_rows in scopes:
            for variable in VARIABLES:
                sd_summary = mean_summary(row[f"sd_{variable}"] for row in scoped_rows)
                correlation_key = "corr_capital_paper" if variable == "capital" else f"corr_{variable}"
                corr_summary = mean_summary(row[correlation_key] for row in scoped_rows)
                output.append(
                    {
                        "branch": branch,
                        "sensitivity": sensitivity,
                        "scope": scope,
                        "batch_seed": batch_seed,
                        "variable": variable,
                        **{f"sd_{key}": value for key, value in sd_summary.items()},
                        **{f"corr_{key}": value for key, value in corr_summary.items()},
                    }
                )
    return output


def timing_diagnostics(primary_rows: list[dict[str, Any]], seeds: tuple[int, ...]) -> tuple[list[dict[str, Any]], dict[str, dict[str, float]], dict[str, Any]]:
    batch_results: dict[str, list[dict[str, float]]] = {branch: [] for branch in BRANCHES}
    table_rows: list[dict[str, Any]] = []
    pooled_results: dict[str, dict[str, float]] = {}
    for branch in BRANCHES:
        for batch_index, seed in enumerate(seeds):
            rows = [
                row
                for row in primary_rows
                if row["branch"] == branch and row["batch_seed"] == seed
            ]
            paper = np.asarray([row["corr_capital_paper"] for row in rows], dtype=float)
            code = np.asarray([row["corr_capital_code"] for row in rows], dtype=float)
            result = bootstrap_timing(paper, code, branch, _bootstrap_seed(branch, batch_index))
            batch_results[branch].append(result)
            table_rows.append({"branch": branch, "scope": f"batch_{batch_index + 1}", "batch_seed": seed, **result})
        branch_rows = [row for row in primary_rows if row["branch"] == branch]
        paper = np.asarray([row["corr_capital_paper"] for row in branch_rows], dtype=float)
        code = np.asarray([row["corr_capital_code"] for row in branch_rows], dtype=float)
        strata = np.asarray([seeds.index(row["batch_seed"]) for row in branch_rows], dtype=int)
        pooled = bootstrap_timing(paper, code, branch, _bootstrap_seed(branch), strata=strata)
        pooled_results[branch] = pooled
        table_rows.append({"branch": branch, "scope": "pooled_equal_batch_weight", "batch_seed": "all", **pooled})
    classification = classify_timing(batch_results, pooled_results)
    return table_rows, pooled_results, classification


def validation_report(
    policies: dict[str, Policy],
    exact_h0_policies: dict[str, Policy] | None,
    primary_rows: list[dict[str, Any]],
    sensitivity_rows: list[dict[str, Any]],
    seeds: tuple[int, ...],
    replications: int,
    periods: int,
    burn_in: int,
) -> dict[str, Any]:
    checks: dict[str, Any] = {}
    checks["cuda_visible_devices_is_minus_one"] = os.environ.get("CUDA_VISIBLE_DEVICES") == "-1"
    policy_sets = [policies]
    if exact_h0_policies is not None:
        policy_sets.append(exact_h0_policies)
    all_policies = [policy for policy_set in policy_sets for policy in policy_set.values()]
    steady_residual = max(
        abs(value)
        for policy in all_policies
        for value in steady_state_residuals(steady_state(policy.branch, policy.h0)).values()
    )
    checks["steady_state_max_residual"] = steady_residual
    checks["steady_state_pass"] = steady_residual <= 1e-10
    checks["unique_stable_policy_root"] = all(
        sum(abs(root) < 1.0 for root in policy.candidate_capital_roots) == 1
        for policy in all_policies
    )
    max_linear = max(policy.max_linear_residual for policy in all_policies)
    max_finite_difference = max(policy.max_nonlinear_jacobian_residual for policy in all_policies)
    checks["linear_equilibrium_max_residual"] = max_linear
    checks["linear_equilibrium_pass"] = max_linear <= 1e-9
    checks["finite_difference_jacobian_max_residual"] = max_finite_difference
    checks["finite_difference_pass"] = max_finite_difference <= 1e-7
    hp_max = max(row["max_hp_normal_equation_relative_residual"] for row in primary_rows + sensitivity_rows)
    checks["hp_max_relative_residual"] = hp_max
    checks["hp_pass"] = hp_max <= 1e-10
    constant_cycle, _ = hp_cycle(np.ones(periods))
    trend_cycle, _ = hp_cycle(np.arange(periods, dtype=float))
    checks["hp_constant_max_cycle"] = float(np.max(np.abs(constant_cycle)))
    checks["hp_linear_trend_max_cycle"] = float(np.max(np.abs(trend_cycle)))
    checks["hp_nullspace_pass"] = max(checks["hp_constant_max_cycle"], checks["hp_linear_trend_max_cycle"]) <= 1e-10
    expected_primary = len(BRANCHES) * len(seeds) * replications
    expected_sensitivity = expected_primary * int(exact_h0_policies is not None)
    expected_sensitivity += expected_primary * int(burn_in > 0)
    checks["primary_row_count"] = len(primary_rows)
    checks["primary_row_count_pass"] = len(primary_rows) == expected_primary
    checks["sensitivity_row_count"] = len(sensitivity_rows)
    checks["sensitivity_row_count_pass"] = len(sensitivity_rows) == expected_sensitivity
    checks["primary_initialization_and_counts_pass"] = all(
        row["initial_pre_first_shock_state_k0_zminus1"] == [0.0, 0.0]
        and row["generated_periods"] == periods
        and row["discarded_periods"] == 0
        and row["retained_periods"] == periods
        for row in primary_rows
    )
    checks["sensitivity_initialization_and_counts_pass"] = all(
        row["initial_pre_first_shock_state_k0_zminus1"] == [0.0, 0.0]
        and (
            (
                row["sensitivity"] == "exact_equal_hours_h0_no_burn_in"
                and row["generated_periods"] == periods
                and row["discarded_periods"] == 0
            )
            or (
                row["sensitivity"] == "burn_in_200_printed_h0"
                and row["generated_periods"] == periods + burn_in
                and row["discarded_periods"] == burn_in
            )
        )
        and row["retained_periods"] == periods
        for row in sensitivity_rows
    ) if sensitivity_rows else True
    paired_hashes: dict[tuple[int, int], set[str]] = {}
    for row in primary_rows:
        paired_hashes.setdefault((row["batch_seed"], row["replication_index_zero_based"]), set()).add(row["shock_sha256"])
    checks["paired_branch_shock_hash_pass"] = all(len(hashes) == 1 for hashes in paired_hashes.values())
    primary_hash = {
        (row["branch"], row["batch_seed"], row["replication_index_zero_based"]): row["shock_sha256"]
        for row in primary_rows
    }
    checks["sensitivity_retained_shock_hash_pass"] = all(
        row["shock_sha256"]
        == primary_hash[(row["branch"], row["batch_seed"], row["replication_index_zero_based"])]
        for row in sensitivity_rows
    )
    checks["burn_prefix_provenance_pass"] = all(
        (
            row["burn_prefix_seed_components"] is None
            and row["burn_prefix_sha256"] is None
        )
        if row["sensitivity"] == "exact_equal_hours_h0_no_burn_in"
        else (
            row["burn_prefix_seed_components"]
            == [row["batch_seed"], row["replication_index_zero_based"], burn_in]
            and isinstance(row["burn_prefix_sha256"], str)
            and len(row["burn_prefix_sha256"]) == 64
        )
        for row in sensitivity_rows
    )
    checks["finite_outputs_pass"] = all(
        math.isfinite(value)
        for row in primary_rows + sensitivity_rows
        for key, value in row.items()
        if key.startswith("sd_") or key.startswith("corr_")
    )
    boolean_vetoes = [value for key, value in checks.items() if key.endswith("_pass")]
    checks["all_numerical_vetoes_pass"] = all(boolean_vetoes)
    return checks


def _write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    if not rows:
        path.write_text("", encoding="utf-8")
        return
    fieldnames: list[str] = []
    for row in rows:
        for key in row:
            if key not in fieldnames:
                fieldnames.append(key)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def _policy_payload(policy: Policy) -> dict[str, Any]:
    return {
        "branch": policy.branch,
        "h0": policy.h0,
        "transition": policy.transition.tolist(),
        "controls_rows_y_c_h_columns_k_z": policy.controls.tolist(),
        "candidate_capital_roots": list(policy.candidate_capital_roots),
        "stable_capital_root": policy.stable_capital_root,
        "max_linear_residual": policy.max_linear_residual,
        "max_nonlinear_jacobian_residual": policy.max_nonlinear_jacobian_residual,
    }


def _defaults_payload(args: argparse.Namespace) -> dict[str, Any]:
    return {
        "calibration": {
            "beta": BETA,
            "delta": DELTA,
            "theta": THETA,
            "gamma": GAMMA,
            "A": LEISURE_WEIGHT,
            "h0_primary": PRINTED_H0,
            "shock_sd": SHOCK_SD,
            "hp_lambda": HP_LAMBDA,
        },
        "protocol": {
            "mode": args.mode,
            "seeds": list(args.seeds),
            "replications": args.replications,
            "periods": args.periods,
            "burn_in_sensitivity": args.burn_in_sensitivity,
            "paired_branches": True,
            "primary_initial_pre_first_shock_state_k0_zminus1": [0.0, 0.0],
            "first_innovation_timing": "epsilon_0 updates z_0 before period_0 decisions",
            "primary_burn_in": 0,
            "sample_sd_ddof": 1,
            "ordinary_mean_ci": "student_t_n_minus_1_df",
            "timing_bootstrap_draws": BOOTSTRAP_DRAWS,
            "timing_bootstrap_quantile_method": "linear",
            "burn_prefix_seed_sequence": "[batch_seed, replication_index_zero_based, burn_in]",
        },
        "method_boundary": "modern_source_derived_first_order_reconstruction_not_hansen_1985_algorithm",
        "target_bands": {branch: list(target_band(branch)) for branch in BRANCHES},
    }


def _write_decision_table(path: Path, validation: dict[str, Any], classification: dict[str, Any]) -> None:
    implementation = "pass" if validation["all_numerical_vetoes_pass"] else "fail"
    text = f"""# Hansen Phase 03 Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| numerical implementation | {implementation} | all_numerical_vetoes_pass={str(validation['all_numerical_vetoes_pass']).lower()} | first-order solver/filter implementation | repair or interpret | scientific truth |
| timing hypothesis | {classification['verdict']} | paired bootstrap and target bands recorded | solution/protocol transfer | same-object cross-check | paper typo |
| first-order reconstruction | {'complete' if validation['all_numerical_vetoes_pass'] else 'failed'} | explicit | method and shock-law identity | same-object ladder | exact replication |
"""
    path.write_text(text, encoding="utf-8")


def _write_post_run_red_team(path: Path, classification: dict[str, Any]) -> None:
    text = f"""# Hansen Phase 03 Post-Run Red Team

Timing verdict: `{classification['verdict']}`.

- Strongest alternative explanation: a modern first-order solution, centered
  log shock, finite sample, initialization, or HP endpoints may drive the
  timing pattern even when the paper/code index transform is correct.
- Result that would overturn the timing interpretation: a same-object Dynare
  run or original-method reconstruction in which paper-timed capital does not
  improve the preregistered paired contrast.
- Weakest evidence: the published target compatibility band is reconstructed
  from a rounded Monte Carlo mean and reported across-simulation SD; it is an
  approximate compatibility device, not a confidence interval for truth.
- Nonclaims: no exact replication, original-algorithm identity, paper typo,
  paper error, final scientific truth, universal capability, or product
  readiness follows from this run.
"""
    path.write_text(text, encoding="utf-8")


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("smoke", "full"), required=True)
    parser.add_argument("--seeds", required=True, help="comma-separated integer batch seeds")
    parser.add_argument("--replications", type=int, required=True)
    parser.add_argument("--periods", type=int, required=True)
    parser.add_argument("--burn-in-sensitivity", type=int, default=0)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args(argv)
    args.seeds = tuple(int(value) for value in args.seeds.split(",") if value)
    if args.replications < 2 or args.periods < 3 or args.burn_in_sensitivity < 0:
        parser.error("replications>=2, periods>=3, and burn-in-sensitivity>=0 are required")
    if args.mode == "full" and (
        args.seeds != FULL_SEEDS
        or args.replications != 100
        or args.periods != 115
        or args.burn_in_sensitivity != 200
    ):
        parser.error("full mode is locked to the preregistered five seeds, 100 replications, 115 periods, and 200 burn-in sensitivity")
    return args


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    started = time.perf_counter()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    policies = {branch: solve_policy(branch) for branch in BRANCHES}
    exact_h0 = exact_equal_hours_h0()
    exact_h0_policies = (
        {branch: solve_policy(branch, exact_h0) for branch in BRANCHES}
        if args.mode == "full"
        else None
    )
    primary_rows, sensitivity_rows, seed_manifest = run_replications(
        policies,
        exact_h0_policies,
        args.seeds,
        args.replications,
        args.periods,
        args.burn_in_sensitivity,
    )
    validation = validation_report(
        policies,
        exact_h0_policies,
        primary_rows,
        sensitivity_rows,
        args.seeds,
        args.replications,
        args.periods,
        args.burn_in_sensitivity,
    )

    timing_rows: list[dict[str, Any]] = []
    pooled: dict[str, dict[str, float]] = {}
    classification: dict[str, Any] = {"verdict": "NOT_RUN_SMOKE", "branches": {}}
    if args.mode == "full" or len(args.seeds) == 5:
        timing_rows, pooled, classification = timing_diagnostics(primary_rows, args.seeds)
    else:
        for branch in BRANCHES:
            branch_rows = [row for row in primary_rows if row["branch"] == branch]
            paper = np.asarray([row["corr_capital_paper"] for row in branch_rows])
            code = np.asarray([row["corr_capital_code"] for row in branch_rows])
            timing_rows.append(
                {
                    "branch": branch,
                    "scope": "smoke_explanatory_no_classification",
                    "paper_mean": float(np.mean(paper)),
                    "code_mean": float(np.mean(code)),
                    "D": timing_loss(float(np.mean(paper)), float(np.mean(code)), target_band(branch)),
                }
            )

    defaults = _defaults_payload(args)
    steady_and_policy = {
        "exact_equal_hours_h0": exact_h0,
        "steady_states": {branch: asdict(steady_state(branch)) for branch in BRANCHES},
        "steady_state_residuals": {branch: steady_state_residuals(steady_state(branch)) for branch in BRANCHES},
        "primary_policies": {branch: _policy_payload(policies[branch]) for branch in BRANCHES},
        "exact_h0_policies": {
            branch: _policy_payload(exact_h0_policies[branch]) for branch in BRANCHES
        } if exact_h0_policies is not None else {},
    }
    _write_json(args.output_dir / "defaults_and_assumptions.json", defaults)
    _write_json(args.output_dir / "steady_state_and_policy.json", steady_and_policy)
    _write_json(args.output_dir / "seed_manifest.json", seed_manifest)
    with (args.output_dir / "raw_replication_moments.jsonl").open("w", encoding="utf-8") as handle:
        for row in primary_rows + sensitivity_rows:
            handle.write(_canonical_json_bytes(row).decode("utf-8"))
    table_rows = _aggregate_table(primary_rows, "primary_printed_h0_no_burn_in")
    _write_csv(args.output_dir / "table1_reconstruction.csv", table_rows)
    _write_csv(args.output_dir / "capital_timing_diagnostic.csv", timing_rows)
    sensitivity_table: list[dict[str, Any]] = []
    if exact_h0_policies is not None:
        sensitivity_table.extend(
            _aggregate_table(sensitivity_rows, "exact_equal_hours_h0_no_burn_in")
        )
    if args.burn_in_sensitivity > 0:
        sensitivity_table.extend(
            _aggregate_table(sensitivity_rows, "burn_in_200_printed_h0")
        )
    sensitivity_table.extend(
        {
            "branch": branch,
            "sensitivity": "exact_equal_hours_h0_analytic_only",
            "variable": "steady_hours",
            "value": steady_state(branch, exact_h0).hours,
            "h0": exact_h0,
        }
        for branch in BRANCHES
    )
    _write_csv(args.output_dir / "sensitivity_results.csv", sensitivity_table)
    _write_json(
        args.output_dir / "validation_report.json",
        {"checks": validation, "timing_classification": classification, "timing_pooled": pooled},
    )
    _write_decision_table(args.output_dir / "decision_table.md", validation, classification)
    _write_post_run_red_team(args.output_dir / "post_run_red_team.md", classification)

    wall_time = time.perf_counter() - started
    output_hashes = {
        path.name: _sha256_file(path)
        for path in sorted(args.output_dir.iterdir())
        if path.is_file() and path.name != "run_manifest.json"
    }
    manifest = {
        "schema_version": "hansen_first_order_run_manifest.v1",
        "git_commit": _git_value("rev-parse", "HEAD"),
        "git_branch": _git_value("branch", "--show-current"),
        "command": [sys.executable, *sys.argv],
        "python": sys.version,
        "numpy": np.__version__,
        "scipy": scipy.__version__,
        "platform": platform.platform(),
        "conda_env": os.environ.get("CONDA_DEFAULT_ENV"),
        "cpu_gpu_status": "CPU-only; CUDA_VISIBLE_DEVICES=-1",
        "cuda_visible_devices": os.environ.get("CUDA_VISIBLE_DEVICES"),
        "data_version": "N/A; synthetic simulations from pinned calibration",
        "random_seeds": list(args.seeds),
        "wall_time_seconds": wall_time,
        "output_directory": str(args.output_dir),
        "plan_file": PLAN_PATH,
        "result_file": RESULT_PATH,
        "source_hashes": SOURCE_HASHES,
        "implementation_sha256": _sha256_file(Path(__file__)),
        "output_hashes": output_hashes,
        "mode": args.mode,
        "scientific_nonclaim": "modern first-order reconstruction; not exact replication or Hansen's original algorithm",
    }
    _write_json(args.output_dir / "run_manifest.json", manifest)
    summary = {
        "output_dir": str(args.output_dir),
        "all_numerical_vetoes_pass": validation["all_numerical_vetoes_pass"],
        "timing_verdict": classification["verdict"],
        "wall_time_seconds": wall_time,
    }
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0 if validation["all_numerical_vetoes_pass"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
