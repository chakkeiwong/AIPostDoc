"""Transparent production-network baseline for industry shock simulation.

Matrix convention
-----------------
``intermediate_shares[i, j]`` is the share of supplier industry ``i`` used by
buyer industry ``j``.  This is Foerster-Sarte-Watson's Gamma convention.

The dynamic block implements only their restricted equation (9):

    impact = (I - A.T)^-1
    transition = impact @ diag(capital_shares)
    output_growth[t] = transition @ output_growth[t-1] + impact @ shock[t]

It is an illustrative structural baseline, not an estimated U.S. model.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import platform
import subprocess
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Mapping, Sequence

import numpy as np


DEFAULT_STABILITY_TOLERANCE = 1e-10


def _as_vector(values: Sequence[float] | np.ndarray, name: str) -> np.ndarray:
    vector = np.asarray(values, dtype=float)
    if vector.ndim != 1 or vector.size == 0:
        raise ValueError(f"{name} must be a non-empty one-dimensional array")
    if not np.all(np.isfinite(vector)):
        raise ValueError(f"{name} must contain only finite values")
    return vector


def _as_square_matrix(
    values: Sequence[Sequence[float]] | np.ndarray,
    name: str,
) -> np.ndarray:
    matrix = np.asarray(values, dtype=float)
    if matrix.ndim != 2 or matrix.shape[0] == 0 or matrix.shape[0] != matrix.shape[1]:
        raise ValueError(f"{name} must be a non-empty square matrix")
    if not np.all(np.isfinite(matrix)):
        raise ValueError(f"{name} must contain only finite values")
    return matrix


def spectral_radius(matrix: Sequence[Sequence[float]] | np.ndarray) -> float:
    """Return the largest absolute eigenvalue of a square matrix."""

    square = _as_square_matrix(matrix, "matrix")
    return float(np.max(np.abs(np.linalg.eigvals(square))))


def _require_stable(radius: float, system_name: str, tolerance: float) -> None:
    if radius >= 1.0 - tolerance:
        raise ValueError(
            f"{system_name} is unstable or too close to singular: "
            f"spectral radius={radius:.12g}, required < {1.0 - tolerance:.12g}"
        )


def impact_matrix(
    intermediate_shares: Sequence[Sequence[float]] | np.ndarray,
    *,
    stability_tolerance: float = DEFAULT_STABILITY_TOLERANCE,
) -> np.ndarray:
    """Return FSW's restricted impact matrix ``(I - A.T)^-1``."""

    shares = _as_square_matrix(intermediate_shares, "intermediate_shares")
    if np.any(shares < 0.0):
        raise ValueError("intermediate_shares cannot be negative")
    _require_stable(spectral_radius(shares), "static input-output system", stability_tolerance)
    identity = np.eye(shares.shape[0])
    return np.linalg.solve(identity - shares.T, identity)


def transition_matrix(
    intermediate_shares: Sequence[Sequence[float]] | np.ndarray,
    capital_shares: Sequence[float] | np.ndarray,
    *,
    stability_tolerance: float = DEFAULT_STABILITY_TOLERANCE,
) -> np.ndarray:
    """Return FSW's restricted transition matrix ``Pi @ diag(kappa)``."""

    shares = _as_square_matrix(intermediate_shares, "intermediate_shares")
    capital = _as_vector(capital_shares, "capital_shares")
    if capital.size != shares.shape[0]:
        raise ValueError("capital_shares length must match intermediate_shares")
    if np.any((capital < 0.0) | (capital >= 1.0)):
        raise ValueError("capital_shares must lie in [0, 1)")
    transition = impact_matrix(
        shares,
        stability_tolerance=stability_tolerance,
    ) @ np.diag(capital)
    _require_stable(
        spectral_radius(transition),
        "restricted FSW dynamic system",
        stability_tolerance,
    )
    return transition


def compose_productivity_shock(
    common_loadings: Sequence[float] | Sequence[Sequence[float]] | np.ndarray,
    common_innovation: float | Sequence[float] | np.ndarray,
    sectoral_innovation: Sequence[float] | np.ndarray,
) -> np.ndarray:
    """Compose ``epsilon = Lambda_s S + v`` from common and sector shocks."""

    loadings = np.asarray(common_loadings, dtype=float)
    sectoral = _as_vector(sectoral_innovation, "sectoral_innovation")
    if loadings.ndim == 1:
        loadings = loadings[:, None]
    if loadings.ndim != 2 or loadings.shape[0] != sectoral.size:
        raise ValueError("common_loadings must have one row per industry")
    if not np.all(np.isfinite(loadings)):
        raise ValueError("common_loadings must contain only finite values")
    common = np.asarray(common_innovation, dtype=float)
    if common.ndim == 0:
        common = common.reshape(1)
    if common.ndim != 1 or common.size != loadings.shape[1]:
        raise ValueError("common_innovation length must match the number of common factors")
    if not np.all(np.isfinite(common)):
        raise ValueError("common_innovation must contain only finite values")
    return loadings @ common + sectoral


def productivity_irf(
    intermediate_shares: Sequence[Sequence[float]] | np.ndarray,
    capital_shares: Sequence[float] | np.ndarray,
    productivity_innovation: Sequence[float] | np.ndarray,
    periods: int,
    *,
    stability_tolerance: float = DEFAULT_STABILITY_TOLERANCE,
) -> np.ndarray:
    """Simulate a one-time productivity innovation for periods 0 through T-1."""

    if not isinstance(periods, (int, np.integer)) or periods < 1:
        raise ValueError("periods must be a positive integer")
    shares = _as_square_matrix(intermediate_shares, "intermediate_shares")
    innovation = _as_vector(productivity_innovation, "productivity_innovation")
    if innovation.size != shares.shape[0]:
        raise ValueError("productivity_innovation length must match intermediate_shares")
    impact = impact_matrix(shares, stability_tolerance=stability_tolerance)
    transition = transition_matrix(
        shares,
        capital_shares,
        stability_tolerance=stability_tolerance,
    )
    paths = np.empty((periods, shares.shape[0]), dtype=float)
    paths[0] = impact @ innovation
    for period in range(1, periods):
        paths[period] = transition @ paths[period - 1]
    return paths


def direct_network_decomposition(
    intermediate_shares: Sequence[Sequence[float]] | np.ndarray,
    capital_shares: Sequence[float] | np.ndarray,
    productivity_innovation: Sequence[float] | np.ndarray,
    periods: int,
    *,
    stability_tolerance: float = DEFAULT_STABILITY_TOLERANCE,
) -> dict[str, np.ndarray]:
    """Decompose the total IRF into a zero-network path and network spillover."""

    shares = _as_square_matrix(intermediate_shares, "intermediate_shares")
    total = productivity_irf(
        shares,
        capital_shares,
        productivity_innovation,
        periods,
        stability_tolerance=stability_tolerance,
    )
    direct = productivity_irf(
        np.zeros_like(shares),
        capital_shares,
        productivity_innovation,
        periods,
        stability_tolerance=stability_tolerance,
    )
    return {"total": total, "direct": direct, "spillover": total - direct}


def aggregate_exposure(
    intermediate_shares: Sequence[Sequence[float]] | np.ndarray,
    aggregation_weights: Sequence[float] | np.ndarray,
    *,
    stability_tolerance: float = DEFAULT_STABILITY_TOLERANCE,
) -> np.ndarray:
    """Return shock weights satisfying ``w.T @ Pi @ epsilon = exposure.T @ epsilon``."""

    shares = _as_square_matrix(intermediate_shares, "intermediate_shares")
    weights = _as_vector(aggregation_weights, "aggregation_weights")
    if weights.size != shares.shape[0]:
        raise ValueError("aggregation_weights length must match intermediate_shares")
    if np.any(weights < 0.0) or not np.isclose(weights.sum(), 1.0):
        raise ValueError("aggregation_weights must be nonnegative and sum to one")
    return impact_matrix(
        shares,
        stability_tolerance=stability_tolerance,
    ).T @ weights


def final_demand_response(
    intermediate_shares: Sequence[Sequence[float]] | np.ndarray,
    final_demand_change: Sequence[float] | np.ndarray,
    *,
    stability_tolerance: float = DEFAULT_STABILITY_TOLERANCE,
) -> np.ndarray:
    """Return static gross-output requirements ``x = (I - A)^-1 f``."""

    shares = _as_square_matrix(intermediate_shares, "intermediate_shares")
    demand = _as_vector(final_demand_change, "final_demand_change")
    if demand.size != shares.shape[0]:
        raise ValueError("final_demand_change length must match intermediate_shares")
    _require_stable(spectral_radius(shares), "static input-output system", stability_tolerance)
    return np.linalg.solve(np.eye(shares.shape[0]) - shares, demand)


def unit_cost_response(
    intermediate_shares: Sequence[Sequence[float]] | np.ndarray,
    productivity_change: Sequence[float] | np.ndarray,
    *,
    stability_tolerance: float = DEFAULT_STABILITY_TOLERANCE,
) -> np.ndarray:
    """Return fixed-primary-factor log unit costs ``p = -(I - A.T)^-1 a``."""

    shares = _as_square_matrix(intermediate_shares, "intermediate_shares")
    productivity = _as_vector(productivity_change, "productivity_change")
    if productivity.size != shares.shape[0]:
        raise ValueError("productivity_change length must match intermediate_shares")
    return -impact_matrix(
        shares,
        stability_tolerance=stability_tolerance,
    ) @ productivity


@dataclass(frozen=True)
class ProductionNetworkModel:
    """Named model wrapper around the source-aligned numerical functions."""

    industry_names: tuple[str, ...]
    intermediate_shares: np.ndarray
    capital_shares: np.ndarray
    aggregation_weights: np.ndarray

    def __post_init__(self) -> None:
        names = tuple(self.industry_names)
        shares = _as_square_matrix(self.intermediate_shares, "intermediate_shares")
        capital = _as_vector(self.capital_shares, "capital_shares")
        weights = _as_vector(self.aggregation_weights, "aggregation_weights")
        if len(names) != shares.shape[0] or capital.size != len(names) or weights.size != len(names):
            raise ValueError("all model objects must have one entry per industry")
        if len(set(names)) != len(names) or any(not name for name in names):
            raise ValueError("industry_names must be unique and non-empty")
        if np.any(shares < 0.0):
            raise ValueError("intermediate_shares cannot be negative")
        if np.any(shares.sum(axis=0) >= 1.0):
            raise ValueError("each user industry's intermediate shares must sum to less than one")
        if np.any((capital < 0.0) | (capital >= 1.0)):
            raise ValueError("capital_shares must lie in [0, 1)")
        if np.any(capital + shares.sum(axis=0) >= 1.0):
            raise ValueError(
                "capital plus intermediate shares must leave a positive "
                "fixed primary-factor residual"
            )
        if np.any(weights < 0.0) or not np.isclose(weights.sum(), 1.0):
            raise ValueError("aggregation_weights must be nonnegative and sum to one")

        # Copy arrays so later mutation of constructor inputs cannot alter a run.
        object.__setattr__(self, "industry_names", names)
        stored_shares = shares.copy()
        stored_capital = capital.copy()
        stored_weights = weights.copy()
        stored_shares.flags.writeable = False
        stored_capital.flags.writeable = False
        stored_weights.flags.writeable = False
        object.__setattr__(self, "intermediate_shares", stored_shares)
        object.__setattr__(self, "capital_shares", stored_capital)
        object.__setattr__(self, "aggregation_weights", stored_weights)

    def diagnostics(self) -> dict[str, Any]:
        impact = impact_matrix(self.intermediate_shares)
        transition = transition_matrix(self.intermediate_shares, self.capital_shares)
        identity = np.eye(len(self.industry_names))
        return {
            "supplier_by_user_convention": True,
            "static_spectral_radius": spectral_radius(self.intermediate_shares),
            "dynamic_spectral_radius": spectral_radius(transition),
            "impact_inverse_max_abs_residual": float(
                np.max(np.abs((identity - self.intermediate_shares.T) @ impact - identity))
            ),
            "column_intermediate_share_sums": self.intermediate_shares.sum(axis=0).tolist(),
            "fixed_primary_factor_residual_shares": (
                1.0 - self.capital_shares - self.intermediate_shares.sum(axis=0)
            ).tolist(),
        }

    def irf(self, innovation: Sequence[float] | np.ndarray, periods: int) -> np.ndarray:
        return productivity_irf(
            self.intermediate_shares,
            self.capital_shares,
            innovation,
            periods,
        )

    def decomposition(
        self,
        innovation: Sequence[float] | np.ndarray,
        periods: int,
    ) -> dict[str, np.ndarray]:
        return direct_network_decomposition(
            self.intermediate_shares,
            self.capital_shares,
            innovation,
            periods,
        )

    def aggregate_path(self, industry_path: np.ndarray) -> np.ndarray:
        path = np.asarray(industry_path, dtype=float)
        if path.ndim != 2 or path.shape[1] != len(self.industry_names):
            raise ValueError("industry_path must have one column per industry")
        return path @ self.aggregation_weights


def illustrative_three_industry_model() -> ProductionNetworkModel:
    """Return a documented toy calibration, never an empirical U.S. calibration."""

    return ProductionNetworkModel(
        industry_names=("Energy", "Manufacturing", "Services"),
        intermediate_shares=np.array(
            [
                [0.05, 0.18, 0.06],
                [0.04, 0.12, 0.10],
                [0.08, 0.07, 0.16],
            ]
        ),
        capital_shares=np.array([0.26, 0.22, 0.18]),
        aggregation_weights=np.array([0.15, 0.35, 0.50]),
    )


def _write_csv(path: Path, fieldnames: Sequence[str], rows: Sequence[Mapping[str, Any]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def _git_value(arguments: Sequence[str]) -> str:
    try:
        root_result = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            check=True,
            capture_output=True,
            text=True,
        )
        result = subprocess.run(
            ["git", "-C", root_result.stdout.strip(), *arguments],
            check=True,
            capture_output=True,
            text=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return "unavailable"
    return result.stdout.strip()


def run_illustrative_baseline(output_dir: Path, periods: int = 12) -> dict[str, Any]:
    """Run and persist the deterministic S1 evidence package."""

    started = time.monotonic()
    output_dir.mkdir(parents=True, exist_ok=True)
    model = illustrative_three_industry_model()
    names = model.industry_names
    zeros = np.zeros(len(names))
    scenarios = {
        "common_productivity_1pct": compose_productivity_shock(
            np.ones(len(names)),
            0.01,
            zeros,
        ),
        "energy_productivity_1pct": compose_productivity_shock(
            np.ones(len(names)),
            0.0,
            np.array([0.01, 0.0, 0.0]),
        ),
    }

    irf_rows: list[dict[str, Any]] = []
    decomposition_rows: list[dict[str, Any]] = []
    scenario_summaries: dict[str, Any] = {}
    for scenario, innovation in scenarios.items():
        decomposition = model.decomposition(innovation, periods)
        aggregate_total = model.aggregate_path(decomposition["total"])
        aggregate_direct = model.aggregate_path(decomposition["direct"])
        aggregate_spillover = model.aggregate_path(decomposition["spillover"])
        for period in range(periods):
            for index, industry in enumerate(names):
                irf_rows.append(
                    {
                        "scenario": scenario,
                        "period": period,
                        "industry": industry,
                        "output_growth_response": decomposition["total"][period, index],
                    }
                )
                decomposition_rows.append(
                    {
                        "scenario": scenario,
                        "period": period,
                        "industry": industry,
                        "total": decomposition["total"][period, index],
                        "direct_zero_network": decomposition["direct"][period, index],
                        "network_spillover": decomposition["spillover"][period, index],
                    }
                )
        scenario_summaries[scenario] = {
            "innovation": innovation.tolist(),
            "aggregate_impact_total": float(aggregate_total[0]),
            "aggregate_impact_direct_zero_network": float(aggregate_direct[0]),
            "aggregate_impact_network_spillover": float(aggregate_spillover[0]),
            "aggregate_path": aggregate_total.tolist(),
        }

    demand_change = np.array([0.0, 0.01, 0.0])
    demand_response = final_demand_response(model.intermediate_shares, demand_change)
    energy_productivity_change = np.array([0.01, 0.0, 0.0])
    cost_response = unit_cost_response(model.intermediate_shares, energy_productivity_change)
    exposure = aggregate_exposure(model.intermediate_shares, model.aggregation_weights)

    config = {
        "scope": "illustrative_three_industry_not_empirically_calibrated",
        "matrix_convention": "intermediate_shares[supplier, user]",
        "industry_names": list(names),
        "intermediate_shares": model.intermediate_shares.tolist(),
        "capital_shares": model.capital_shares.tolist(),
        "aggregation_weights": model.aggregation_weights.tolist(),
        "periods": periods,
        "shock_units": "log points; 0.01 is approximately one percent",
    }
    diagnostics = model.diagnostics()
    summary = {
        "status": "S1_TOY_BASELINE_PASSED",
        "scope": config["scope"],
        "scenarios": scenario_summaries,
        "aggregate_impact_exposure_by_industry": dict(zip(names, exposure.tolist())),
        "manufacturing_final_demand_change": demand_change.tolist(),
        "gross_output_requirement_response": dict(zip(names, demand_response.tolist())),
        "energy_productivity_change": energy_productivity_change.tolist(),
        "fixed_primary_factor_unit_cost_response": dict(zip(names, cost_response.tolist())),
        "non_claims": [
            "U.S. industry calibration",
            "estimated or causally identified parameters",
            "monetary, credit, fiscal, trade, or welfare effects",
            "forecasting or policy readiness",
        ],
    }

    (output_dir / "config.json").write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
    (output_dir / "diagnostics.json").write_text(
        json.dumps(diagnostics, indent=2) + "\n",
        encoding="utf-8",
    )
    (output_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    _write_csv(
        output_dir / "productivity_irfs.csv",
        ("scenario", "period", "industry", "output_growth_response"),
        irf_rows,
    )
    _write_csv(
        output_dir / "direct_spillover_decomposition.csv",
        ("scenario", "period", "industry", "total", "direct_zero_network", "network_spillover"),
        decomposition_rows,
    )
    _write_csv(
        output_dir / "static_responses.csv",
        ("industry", "final_demand_change", "gross_output_requirement", "productivity_change", "unit_cost_response"),
        [
            {
                "industry": name,
                "final_demand_change": demand_change[index],
                "gross_output_requirement": demand_response[index],
                "productivity_change": energy_productivity_change[index],
                "unit_cost_response": cost_response[index],
            }
            for index, name in enumerate(names)
        ],
    )
    _write_csv(
        output_dir / "aggregate_exposure.csv",
        ("industry", "aggregation_weight", "network_impact_exposure"),
        [
            {
                "industry": name,
                "aggregation_weight": model.aggregation_weights[index],
                "network_impact_exposure": exposure[index],
            }
            for index, name in enumerate(names)
        ],
    )

    manifest = {
        "schema_version": "industry_macro_network_run_manifest.v1",
        "git_commit": _git_value(("rev-parse", "HEAD")),
        "git_status_short": _git_value(
            ("status", "--short", "--untracked-files=all")
        ).splitlines(),
        "command": "CUDA_VISIBLE_DEVICES=-1 python3 production_network_baseline.py --output-dir "
        + str(output_dir)
        + f" --periods {periods}",
        "working_directory": "docs/AIpostdoc/literature/industry_macro_network_foundation_corpus_2026_07_15/08_foundation_model",
        "environment": {
            "python": sys.version.split()[0],
            "numpy": np.__version__,
            "platform": platform.platform(),
            "conda_env": os.environ.get("CONDA_DEFAULT_ENV", "N/A"),
        },
        "compute": "CPU-only NumPy; CUDA_VISIBLE_DEVICES=" + os.environ.get("CUDA_VISIBLE_DEVICES", "not_set"),
        "data_version": "N/A; illustrative calibration",
        "random_seeds": "N/A; deterministic linear algebra",
        "wall_time_seconds": time.monotonic() - started,
        "output_artifact_paths": sorted(
            [path.name for path in output_dir.iterdir() if path.name != "run_manifest.json"]
            + ["run_manifest.json"]
        ),
        "plan_file": "docs/plans/industry_macro_network_scientific_utility_work_block_2026_07_15.md",
        "result_file": "docs/AIpostdoc/literature/industry_macro_network_foundation_corpus_2026_07_15/10_report_and_code_package/industry_macro_network_s1_result.md",
    }
    (output_dir / "run_manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n",
        encoding="utf-8",
    )
    return summary


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--periods", type=int, default=12)
    arguments = parser.parse_args()
    summary = run_illustrative_baseline(arguments.output_dir, arguments.periods)
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
