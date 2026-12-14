"""Run the bounded fixed-parameter Maliar baseline smoke in a pinned snapshot.

This runner is intentionally outside the dirty dsge_hmc checkout.  It records
engineering evidence for one declared target branch; it does not promote solver
accuracy or compare improvement methods.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import sys
import time
from pathlib import Path

import numpy as np


DEFAULT_THETA = np.array(
    [0.99, 0.3, 1.0, 1.5, 0.125, 0.9, 0.5, 0.05, 0.05],
    dtype=np.float64,
)


def sha256_bytes(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def weights_digest(solver) -> str:
    digest = hashlib.sha256()
    for var in solver._nn.trainable_variables:
        digest.update(np.asarray(var.numpy(), dtype=np.float64).tobytes())
    return digest.hexdigest()


def finite_difference_jacobian(solver, points: np.ndarray, h: float = 1e-4):
    values = []
    for point in points:
        cols = []
        for axis in range(point.shape[0]):
            plus = point.copy()
            minus = point.copy()
            plus[axis] += h
            minus[axis] -= h
            cols.append(
                (
                    solver.evaluate(plus[None, :])[0]
                    - solver.evaluate(minus[None, :])[0]
                )
                / (2.0 * h)
            )
        values.append(np.stack(cols, axis=1))
    return np.stack(values)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dsge-root", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument(
        "--target",
        choices=("canonical_small_nk_target", "neural_aio_target"),
        default="canonical_small_nk_target",
    )
    parser.add_argument("--epochs", type=int, default=200)
    parser.add_argument("--batch", type=int, default=64)
    parser.add_argument("--seed", type=int, default=20260729)
    parser.add_argument("--hidden", type=int, nargs=2, default=(32, 32))
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    os.environ.setdefault("CUDA_VISIBLE_DEVICES", "-1")
    os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")
    args.out.parent.mkdir(parents=True, exist_ok=True)

    source_file = args.dsge_root / "src/dsge_hmc/solvers/neural/_nk.py"
    source_hash = hashlib.sha256(source_file.read_bytes()).hexdigest()
    sys.path.insert(0, str(args.dsge_root / "src"))

    import tensorflow as tf
    from dsge_hmc.solvers.neural import NeuralNKSolver

    theta = DEFAULT_THETA.copy()
    solver = NeuralNKSolver(
        hidden=tuple(args.hidden),
        activation="tanh",
        lr=1e-3,
        epochs=args.epochs,
        batch=args.batch,
        domain_scale=3.5,
        nonlinear_is=True,
        seed=args.seed,
        target=args.target,
    )

    t0 = time.time()
    losses = solver.train(theta, verbose=False)
    elapsed = time.time() - t0

    heldout_rng = np.random.default_rng(args.seed + 1)
    heldout = heldout_rng.normal(size=(32, 2)) * np.array([0.12, 0.08])
    policy = solver.evaluate(heldout)
    jac = finite_difference_jacobian(solver, heldout[:4])
    payload = {
        "schema_version": "maliar-fixed-baseline-smoke-v1",
        "status": "PASSED_ENGINEERING_SMOKE"
        if losses and np.all(np.isfinite(losses)) and np.all(np.isfinite(policy))
        else "FAILED_FINITE_SCREEN",
        "target": args.target,
        "target_labels_separated": True,
        "epochs": args.epochs,
        "batch": args.batch,
        "seed": args.seed,
        "theta": theta.tolist(),
        "architecture": {
            "hidden": list(args.hidden),
            "activation": "tanh",
            "optimizer": "Adam",
            "learning_rate": 1e-3,
            "nonlinear_is": True,
        },
        "loss": {
            "initial": float(losses[0]),
            "final": float(losses[-1]),
            "finite": bool(np.all(np.isfinite(losses))),
        },
        "heldout": {
            "n_states": int(heldout.shape[0]),
            "policy_finite": bool(np.all(np.isfinite(policy))),
            "policy_abs_max": float(np.max(np.abs(policy))),
            "finite_difference_jacobian_abs_max": float(np.max(np.abs(jac))),
        },
        "graph_policy": {
            "explicit_input_signature": True,
            "jit_compile": True,
            "pfor_in_coefficient_diagnostic": False,
            "concrete_function_count": len(
                solver._training_step._list_all_concrete_functions_for_serialization()
            ),
            "note": "The smoke uses the repaired fixed-shape training step and finite-difference diagnostics.",
        },
        "checkpoint": {
            "weights_sha256": weights_digest(solver),
            "reload_parity": "not_run_in_smoke",
        },
        "runtime": {
            "python": platform.python_version(),
            "tensorflow": tf.__version__,
            "cpu_only": os.environ.get("CUDA_VISIBLE_DEVICES") == "-1",
            "wall_seconds": elapsed,
        },
        "provenance": {
            "snapshot_root": str(args.dsge_root),
            "source_file": str(source_file),
            "source_sha256": source_hash,
            "runner": str(Path(__file__)),
        },
        "non_claims": [
            "No canonical-equation accuracy claim beyond the declared target label",
            "No training convergence or method-superiority claim",
            "No derivative, filtering, HMC, default-readiness, or publication claim",
        ],
    }
    args.out.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(payload, indent=2))
    return 0 if payload["status"] == "PASSED_ENGINEERING_SMOKE" else 1


if __name__ == "__main__":
    raise SystemExit(main())
