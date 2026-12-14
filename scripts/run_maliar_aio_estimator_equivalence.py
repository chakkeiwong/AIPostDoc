#!/usr/bin/env python3
"""Compare the local two-draw AiO estimator with a nested reference.

This is a CPU-only, fixed-network diagnostic. It does not train or mutate the
imported dsge_hmc solver.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import platform
import shlex
from statistics import NormalDist
import subprocess
import sys
import time
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[1]
DSGE_ROOT = Path("/home/chakwong/python/dsge_hmc")
DSGE_SRC = DSGE_ROOT / "src"
if str(DSGE_SRC) not in sys.path:
    sys.path.insert(0, str(DSGE_SRC))

PLAN = ROOT / "docs/plans/maliar_aio_estimator_equivalence_diagnostic_2026_07_29.md"
CORPUS = (
    ROOT
    / "docs/AIpostdoc/literature/"
    / "maliar_neural_solver_foundation_corpus_2026_07_29"
)
ASSUMPTIONS = CORPUS / "07_derivation_notes/aio_assumption_contract.md"
EXPECTED_LAPACKE = Path(
    "/home/chakwong/miniconda3/envs/tfgpu/lib/liblapacke.so"
)


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _git_commit(root: Path) -> str:
    return subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=root,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()


def _git_dirty(root: Path) -> bool:
    return bool(
        subprocess.run(
            ["git", "status", "--porcelain"],
            cwd=root,
            check=True,
            capture_output=True,
            text=True,
        ).stdout.strip()
    )


def _jsonable(value: Any) -> Any:
    if isinstance(value, dict):
        return {str(key): _jsonable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_jsonable(item) for item in value]
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, (np.floating, np.integer)):
        return value.item()
    return value


def _write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(_jsonable(payload), indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


def _format_number(value: float) -> str:
    return f"{value:.6e}"


def _linear_gaussian_fixture(
    *, seed: int, blocks: int, draws_per_block: int
) -> dict[str, Any]:
    """Check the estimator plumbing against an analytically known target."""
    rng = np.random.default_rng(seed + 1)
    offsets = np.array([0.35, -0.20], dtype=np.float64)
    loadings = np.array([[0.40, -0.15], [0.10, 0.30]], dtype=np.float64)
    target = offsets**2
    same_draw_target = target + np.sum(loadings**2, axis=1)

    fixture_blocks = max(blocks, 64)
    fixture_draws = max(draws_per_block, 1024)
    aio = np.empty((fixture_blocks, offsets.size), dtype=np.float64)
    nested = np.empty_like(aio)
    same_draw = np.empty_like(aio)
    for block in range(fixture_blocks):
        streams = [
            rng.standard_normal((fixture_draws, loadings.shape[1]))
            for _ in range(4)
        ]
        residuals = [offsets + eps @ loadings.T for eps in streams]
        aio[block] = np.mean(residuals[0] * residuals[1], axis=0)
        nested[block] = (
            np.mean(residuals[2], axis=0) * np.mean(residuals[3], axis=0)
        )
        same_draw[block] = np.mean(residuals[0] ** 2, axis=0)

    z_critical = NormalDist().inv_cdf(1.0 - 0.01 / (2.0 * 6.0))
    checks: list[dict[str, Any]] = []
    for estimator_name, estimates, expected in (
        ("aio", aio, target),
        ("nested", nested, target),
        ("same_draw_control", same_draw, same_draw_target),
    ):
        for equation_index in range(offsets.size):
            estimate = float(np.mean(estimates[:, equation_index]))
            mcse = float(
                np.std(estimates[:, equation_index], ddof=1)
                / math.sqrt(fixture_blocks)
            )
            difference = estimate - float(expected[equation_index])
            z_abs = abs(difference) / mcse if mcse > 0.0 else (
                0.0 if difference == 0.0 else math.inf
            )
            checks.append(
                {
                    "estimator": estimator_name,
                    "equation_index": equation_index,
                    "estimate": estimate,
                    "analytic_target": float(expected[equation_index]),
                    "difference": difference,
                    "mcse": mcse,
                    "z_abs": float(z_abs),
                    "z_critical_familywise": float(z_critical),
                    "passed": bool(np.isfinite(z_abs) and z_abs <= z_critical),
                }
            )

    return {
        "model": "f(epsilon) = offset + loading @ epsilon, epsilon ~ N(0, I)",
        "offsets": offsets,
        "loadings": loadings,
        "squared_expected_residual_target": target,
        "same_draw_second_moment_target": same_draw_target,
        "blocks": fixture_blocks,
        "draws_per_block": fixture_draws,
        "checks": checks,
        "passed": all(row["passed"] for row in checks),
    }


def _write_markdown(path: Path, result: dict[str, Any]) -> None:
    decision = result["decision"]
    lines = [
        "# Maliar AiO Estimator-Equivalence Diagnostic Result",
        "",
        f"Status: `{decision['status']}`",
        "",
        "## Decision",
        "",
        "| Decision | Primary criterion | Veto status | Main uncertainty | Next action | Non-claim |",
        "| --- | --- | --- | --- | --- | --- |",
        (
            f"| {decision['decision']} | {decision['primary_criterion']} | "
            f"{decision['veto_status']} | {decision['main_uncertainty']} | "
            f"{decision['next_action']} | {decision['nonclaim']} |"
        ),
        "",
        "## Aggregate Results",
        "",
        "| Equation | AiO mean | Nested mean | Difference | MCSE | |z| | Pass | Same-draw mean |",
        "| --- | ---: | ---: | ---: | ---: | ---: | --- | ---: |",
    ]
    for row in result["aggregate_results"]:
        lines.append(
            "| {equation} | {aio} | {nested} | {difference} | {mcse} | "
            "{z_abs:.3f} | {passed} | {same_draw} |".format(
                equation=row["equation"],
                aio=_format_number(row["aio_mean"]),
                nested=_format_number(row["nested_mean"]),
                difference=_format_number(row["difference"]),
                mcse=_format_number(row["difference_mcse"]),
                z_abs=row["z_abs"],
                passed="yes" if row["passed"] else "no",
                same_draw=_format_number(row["same_draw_mean"]),
            )
        )
    objective = result["objective_result"]
    lines.extend(
        [
            "",
            "## Aggregate Objective",
            "",
            "The aggregate is the unweighted mean across tested states and residual equations.",
            "",
            "| AiO mean | Nested mean | Difference | MCSE | |z| | Pass | Same-draw mean |",
            "| ---: | ---: | ---: | ---: | ---: | --- | ---: |",
            (
                f"| {_format_number(objective['aio_mean'])} | "
                f"{_format_number(objective['nested_mean'])} | "
                f"{_format_number(objective['difference'])} | "
                f"{_format_number(objective['difference_mcse'])} | "
                f"{objective['z_abs']:.3f} | "
                f"{'yes' if objective['passed'] else 'no'} | "
                f"{_format_number(objective['same_draw_mean'])} |"
            ),
            "",
            "## Analytic Fixture",
            "",
            (
                "Linear-Gaussian estimator and same-draw-control checks: "
                f"`{'passed' if result['analytic_fixture']['passed'] else 'failed'}`."
            ),
        ]
    )
    lines.extend(
        [
            "",
            "## Inference Status",
            "",
            "| Evidence class | Status |",
            "| --- | --- |",
            f"| Hard veto screen | {decision['veto_status']} |",
            "| Statistically supported ranking | None; this is a target-equivalence diagnostic |",
            "| Descriptive-only differences | Same-draw and variance differences are descriptive |",
            "| Default readiness | Not evaluated |",
            f"| Next evidence needed | {decision['next_action']} |",
            "",
            "## Boundary",
            "",
            result["boundary"],
            "",
            "## Run Manifest",
            "",
            f"- Command: `{result['run_manifest']['command']}`",
            f"- Python: `{result['run_manifest']['python']}`",
            f"- TensorFlow: `{result['run_manifest']['tensorflow']}`",
            f"- CPU/GPU: `{result['run_manifest']['device_policy']}`",
            f"- Seed: `{result['config']['seed']}`",
            f"- States: `{result['config']['n_states']}`",
            f"- Blocks: `{result['config']['blocks']}`",
            f"- Draws per block: `{result['config']['draws_per_block']}`",
            f"- Wall time: `{result['run_manifest']['wall_time_seconds']:.3f}` seconds",
        ]
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def run(*, seed: int, n_states: int, blocks: int, draws_per_block: int) -> dict[str, Any]:
    if os.environ.get("CUDA_VISIBLE_DEVICES") != "-1":
        raise RuntimeError("Set CUDA_VISIBLE_DEVICES=-1 before importing TensorFlow")
    preload_entries = os.environ.get("LD_PRELOAD", "").split(":")
    if str(EXPECTED_LAPACKE) not in preload_entries:
        raise RuntimeError(
            f"Set LD_PRELOAD={EXPECTED_LAPACKE} so the dsge_hmc QZ operator "
            "can resolve LAPACKE symbols"
        )
    if n_states < 1:
        raise ValueError("n_states must be at least 1")
    if blocks < 2:
        raise ValueError("blocks must be at least 2 so MCSE is defined")
    if draws_per_block < 2:
        raise ValueError("draws_per_block must be at least 2")

    import tensorflow as tf

    from dsge_hmc.solvers.neural import ConditionedNeuralNKSolver
    from dsge_hmc.solvers.neural._networks import ScalablePolicyNetwork

    tf.keras.backend.set_floatx("float64")
    tf.random.set_seed(seed)
    rng = np.random.default_rng(seed)
    visible_gpus = [device.name for device in tf.config.list_physical_devices("GPU")]
    if visible_gpus:
        raise RuntimeError(
            "CPU-only contract violated; TensorFlow reports visible GPUs: "
            + ", ".join(visible_gpus)
        )

    theta = np.array(
        [0.985, 0.15, 1.5, 1.7, 0.25, 0.80, 0.55, 0.02, 0.015],
        dtype=np.float64,
    )
    solver = ConditionedNeuralNKSolver(
        hidden=(16, 16),
        epochs=1,
        batch=draws_per_block,
        theta_samples=np.stack([theta - 1.0e-4, theta + 1.0e-4]),
        seed=seed,
        reparam=False,
    )
    network = ScalablePolicyNetwork(
        d_in=solver.N_STATES + solver.N_PARAMS,
        d_out=solver.N_NN_OUTPUTS,
        hidden=[16, 16],
        activation="tanh",
        seed=seed,
    )

    # Fixed states span the local central region. The same state and structural
    # parameters are held fixed across every shock pair.
    states = rng.uniform(
        low=np.array([-0.04, -0.03]),
        high=np.array([0.04, 0.03]),
        size=(n_states, solver.N_STATES),
    ).astype(np.float64)

    shape = (draws_per_block, solver.N_STATES)
    theta_batch = np.broadcast_to(theta, (draws_per_block, solver.N_PARAMS)).copy()
    theta_norm = np.zeros_like(theta_batch)

    state_spec = tf.TensorSpec(shape, tf.float64)
    theta_spec = tf.TensorSpec(
        (draws_per_block, solver.N_PARAMS), tf.float64
    )
    shock_spec = tf.TensorSpec(
        (draws_per_block, solver.N_SHOCKS), tf.float64
    )

    @tf.function(
        input_signature=[state_spec, theta_spec, theta_spec, shock_spec, shock_spec],
        reduce_retracing=True,
    )
    def residual_kernel(state_batch, structural_theta, normalized_theta, eps_a, eps_b):
        return solver._residuals_tf(
            network,
            state_batch,
            structural_theta,
            normalized_theta,
            eps_a,
            eps_b,
        )

    equation_names = list(solver.EQ_NAMES)
    aio_blocks = np.empty((blocks, n_states, solver.N_EQUATIONS), dtype=np.float64)
    nested_blocks = np.empty_like(aio_blocks)
    same_draw_blocks = np.empty_like(aio_blocks)

    for block in range(blocks):
        for state_index, state in enumerate(states):
            state_batch = np.broadcast_to(state, shape).copy()
            eps1 = rng.standard_normal((draws_per_block, solver.N_SHOCKS))
            eps2 = rng.standard_normal((draws_per_block, solver.N_SHOCKS))
            eps3 = rng.standard_normal((draws_per_block, solver.N_SHOCKS))
            eps4 = rng.standard_normal((draws_per_block, solver.N_SHOCKS))

            r1, r2 = residual_kernel(
                state_batch, theta_batch, theta_norm, eps1, eps2
            )
            r3, _ = residual_kernel(
                state_batch, theta_batch, theta_norm, eps3, eps3
            )
            r4, _ = residual_kernel(
                state_batch, theta_batch, theta_norm, eps4, eps4
            )
            r1_np = np.asarray(r1)
            r2_np = np.asarray(r2)
            r3_np = np.asarray(r3)
            r4_np = np.asarray(r4)

            aio_blocks[block, state_index] = np.mean(r1_np * r2_np, axis=0)
            nested_blocks[block, state_index] = (
                np.mean(r3_np, axis=0) * np.mean(r4_np, axis=0)
            )
            same_draw_blocks[block, state_index] = np.mean(
                r1_np * r1_np, axis=0
            )

    finite = bool(
        np.all(np.isfinite(aio_blocks))
        and np.all(np.isfinite(nested_blocks))
        and np.all(np.isfinite(same_draw_blocks))
    )
    comparisons = n_states * solver.N_EQUATIONS + 1
    family_alpha = 0.01
    z_critical = NormalDist().inv_cdf(
        1.0 - family_alpha / (2.0 * comparisons)
    )

    state_results: list[dict[str, Any]] = []
    all_pass = finite
    for state_index in range(n_states):
        for equation_index, equation in enumerate(equation_names):
            diff_blocks = (
                aio_blocks[:, state_index, equation_index]
                - nested_blocks[:, state_index, equation_index]
            )
            difference = float(np.mean(diff_blocks))
            mcse = float(np.std(diff_blocks, ddof=1) / math.sqrt(blocks))
            z_abs = abs(difference) / mcse if mcse > 0.0 else (
                0.0 if difference == 0.0 else math.inf
            )
            passed = bool(np.isfinite(z_abs) and z_abs <= z_critical)
            all_pass = all_pass and passed
            state_results.append(
                {
                    "state_index": state_index,
                    "state": states[state_index],
                    "equation": equation,
                    "aio_mean": float(np.mean(aio_blocks[:, state_index, equation_index])),
                    "nested_mean": float(
                        np.mean(nested_blocks[:, state_index, equation_index])
                    ),
                    "same_draw_mean": float(
                        np.mean(same_draw_blocks[:, state_index, equation_index])
                    ),
                    "difference": difference,
                    "difference_mcse": mcse,
                    "z_abs": float(z_abs),
                    "z_critical_familywise": float(z_critical),
                    "passed": passed,
                }
            )

    aggregate_results: list[dict[str, Any]] = []
    for equation_index, equation in enumerate(equation_names):
        aio_by_block = np.mean(aio_blocks[:, :, equation_index], axis=1)
        nested_by_block = np.mean(nested_blocks[:, :, equation_index], axis=1)
        same_by_block = np.mean(same_draw_blocks[:, :, equation_index], axis=1)
        diff_blocks = aio_by_block - nested_by_block
        difference = float(np.mean(diff_blocks))
        mcse = float(np.std(diff_blocks, ddof=1) / math.sqrt(blocks))
        z_abs = abs(difference) / mcse if mcse > 0.0 else (
            0.0 if difference == 0.0 else math.inf
        )
        aggregate_results.append(
            {
                "equation": equation,
                "aio_mean": float(np.mean(aio_by_block)),
                "nested_mean": float(np.mean(nested_by_block)),
                "same_draw_mean": float(np.mean(same_by_block)),
                "difference": difference,
                "difference_mcse": mcse,
                "z_abs": float(z_abs),
                "z_critical_familywise": float(z_critical),
                "passed": bool(np.isfinite(z_abs) and z_abs <= z_critical),
            }
        )

    aio_objective_by_block = np.mean(aio_blocks, axis=(1, 2))
    nested_objective_by_block = np.mean(nested_blocks, axis=(1, 2))
    same_draw_objective_by_block = np.mean(same_draw_blocks, axis=(1, 2))
    objective_difference_blocks = (
        aio_objective_by_block - nested_objective_by_block
    )
    objective_difference = float(np.mean(objective_difference_blocks))
    objective_mcse = float(
        np.std(objective_difference_blocks, ddof=1) / math.sqrt(blocks)
    )
    objective_z_abs = (
        abs(objective_difference) / objective_mcse
        if objective_mcse > 0.0
        else (0.0 if objective_difference == 0.0 else math.inf)
    )
    objective_result = {
        "definition": "unweighted mean across tested states and residual equations",
        "aio_mean": float(np.mean(aio_objective_by_block)),
        "nested_mean": float(np.mean(nested_objective_by_block)),
        "same_draw_mean": float(np.mean(same_draw_objective_by_block)),
        "difference": objective_difference,
        "difference_mcse": objective_mcse,
        "z_abs": float(objective_z_abs),
        "z_critical_familywise": float(z_critical),
        "passed": bool(
            np.isfinite(objective_z_abs) and objective_z_abs <= z_critical
        ),
    }
    all_pass = all_pass and objective_result["passed"]

    analytic_fixture = _linear_gaussian_fixture(
        seed=seed,
        blocks=blocks,
        draws_per_block=draws_per_block,
    )
    all_pass = all_pass and analytic_fixture["passed"]

    network_hash = hashlib.sha256()
    for weight in network.trainable_variables:
        network_hash.update(np.asarray(weight).tobytes())

    source_paths = [
        DSGE_ROOT / "src/dsge_hmc/solvers/neural/_base_solver.py",
        DSGE_ROOT / "src/dsge_hmc/solvers/neural/_nk.py",
        DSGE_ROOT / "src/dsge_hmc/solvers/neural/_networks.py",
    ]
    status = "PASSED_TARGET_EQUIVALENCE_DIAGNOSTIC" if all_pass else (
        "FAILED_NONFINITE_VETO" if not finite else "FAILED_TARGET_EQUIVALENCE_SCREEN"
    )
    next_action = (
        "Write the WP4 fixed-parameter baseline experiment contract; keep training closed until that contract passes review."
        if all_pass
        else "Diagnose the estimator/target mismatch before any baseline training."
    )
    return {
        "schema_version": "maliar-aio-estimator-equivalence-result-v1",
        "decision": {
            "status": status,
            "decision": (
                "Accept the local two-draw product as a viable estimator of the scoped fixed-network squared expected residual."
                if all_pass
                else "Reject the local two-draw estimator for the scoped target pending diagnosis."
            ),
            "primary_criterion": (
                f"all {comparisons - 1} state-equation and aggregate-objective comparisons pass a family-wise 1% Monte Carlo screen, and the analytic fixture passes"
            ),
            "veto_status": "clear" if finite else "nonfinite_values_present",
            "main_uncertainty": (
                "This verifies one fixed random network and SmallNK residual surface, not trained-solver or cross-model equivalence."
            ),
            "next_action": next_action,
            "nonclaim": "No training quality, solver correctness, HMC validity, method ranking, or default readiness is established.",
        },
        "config": {
            "seed": seed,
            "n_states": n_states,
            "blocks": blocks,
            "draws_per_block": draws_per_block,
            "family_alpha": family_alpha,
            "comparison_count": comparisons,
            "z_critical_familywise": z_critical,
            "theta": theta,
            "network_architecture": [16, 16],
            "network_weights_sha256": network_hash.hexdigest(),
            "training_performed": False,
        },
        "assumptions": [
            "eps1 and eps2 are generated from independent standard-normal RNG calls",
            "shock draws have the same conditional distribution",
            "the current state, structural parameters, and fixed network are identical across paired evaluations",
            "residual samples are finite and integrable on the tested region",
            "the tested objective is the product of residuals before learned weighting or derivative penalties",
        ],
        "finite_veto_clear": finite,
        "state_results": state_results,
        "aggregate_results": aggregate_results,
        "objective_result": objective_result,
        "analytic_fixture": analytic_fixture,
        "boundary": (
            "The diagnostic compares two Monte Carlo estimators on one fixed, untrained SmallNK neural residual surface. "
            "It does not validate neural optimization, economic solution accuracy, parameter derivatives, filtering, HMC, "
            "other models, Fischer--Burmeister terms, learned residual weights, or Sobolev penalties."
        ),
        "run_manifest": {
            "command": "set by main from the actual invocation",
            "python": platform.python_version(),
            "tensorflow": tf.__version__,
            "device_policy": "CPU-only; CUDA_VISIBLE_DEVICES=-1 set before TensorFlow import",
            "tensorflow_visible_gpus": visible_gpus,
            "ld_preload": os.environ.get("LD_PRELOAD", ""),
            "matplotlib_config_dir": os.environ.get("MPLCONFIGDIR", ""),
            "dynaremcp_commit": _git_commit(ROOT),
            "dynaremcp_dirty": _git_dirty(ROOT),
            "dsge_hmc_commit": _git_commit(DSGE_ROOT),
            "dsge_hmc_dirty": _git_dirty(DSGE_ROOT),
            "dsge_hmc_source_hashes": {
                str(path.relative_to(DSGE_ROOT)): _sha256(path) for path in source_paths
            },
            "plan_path": str(PLAN.relative_to(ROOT)),
            "plan_sha256": _sha256(PLAN),
            "assumption_contract_path": str(ASSUMPTIONS.relative_to(ROOT)),
            "assumption_contract_sha256": _sha256(ASSUMPTIONS),
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=20260729)
    parser.add_argument("--states", type=int, default=8)
    parser.add_argument("--blocks", type=int, default=96)
    parser.add_argument("--draws-per-block", type=int, default=512)
    parser.add_argument(
        "--output-json",
        type=Path,
        default=CORPUS / "10_orchestration/aio_estimator_equivalence_result.json",
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=CORPUS / "10_orchestration/aio_estimator_equivalence_result.md",
    )
    args = parser.parse_args()
    started = time.perf_counter()
    result = run(
        seed=args.seed,
        n_states=args.states,
        blocks=args.blocks,
        draws_per_block=args.draws_per_block,
    )
    result["run_manifest"]["wall_time_seconds"] = time.perf_counter() - started
    result["run_manifest"]["command"] = (
        f"LD_PRELOAD={shlex.quote(os.environ.get('LD_PRELOAD', ''))} "
        "CUDA_VISIBLE_DEVICES=-1 "
        f"MPLCONFIGDIR={shlex.quote(os.environ.get('MPLCONFIGDIR', ''))} "
        + shlex.join([sys.executable, *sys.argv])
    )
    result["run_manifest"]["output_json"] = str(args.output_json.resolve())
    result["run_manifest"]["output_md"] = str(args.output_md.resolve())
    _write_json(args.output_json, result)
    _write_markdown(args.output_md, result)
    print(json.dumps({
        "status": result["decision"]["status"],
        "output_json": str(args.output_json),
        "output_md": str(args.output_md),
        "aggregate_results": result["aggregate_results"],
    }, indent=2))
    return 0 if result["decision"]["status"].startswith("PASSED") else 1


if __name__ == "__main__":
    raise SystemExit(main())
