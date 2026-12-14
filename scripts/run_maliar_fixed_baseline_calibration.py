"""Run the predeclared three-seed fixed-baseline calibration rung."""

from __future__ import annotations

import argparse
import json
import os
import platform
import shlex
import sys
import time
from pathlib import Path

import numpy as np


THETA = np.array([0.99, 0.3, 1.0, 1.5, 0.125, 0.9, 0.5, 0.05, 0.05], dtype=np.float64)


def fresh_residual_screen(solver, target: str, seed: int, draws: int = 1024):
    """Estimate target squared conditional means on fresh nested draws."""
    rng = np.random.default_rng(seed)
    states = rng.normal(size=(32, 2)) * np.array([0.12, 0.08])
    current = solver.evaluate(states)
    a = states[:, 0]
    v = states[:, 1]
    y = current[:, 0]
    pi = current[:, 1]
    beta, kappa, sc, pp, py, ra, rv, sa, sv = THETA
    i = pp * pi + py * y + v
    e1 = rng.standard_normal((states.shape[0], draws, 2))
    e2 = rng.standard_normal((states.shape[0], draws, 2))

    def residuals(eps):
        a_next = ra * a[:, None] + sa * eps[:, :, 0]
        v_next = rv * v[:, None] + sv * eps[:, :, 1]
        next_states = np.stack([a_next, v_next], axis=-1).reshape(-1, 2)
        next_controls = solver.evaluate(next_states).reshape(states.shape[0], draws, 2)
        y_next = next_controls[:, :, 0]
        pi_next = next_controls[:, :, 1]
        lhs = np.exp(-sc * y[:, None] - i[:, None] + sc * (1.0 - ra) * a[:, None])
        if target == "canonical_small_nk_target":
            future = np.exp(-sc * y_next - pi_next)
        else:
            future = np.exp(-sc * y_next + sc * sa * eps[:, :, 0] - pi_next)
        is_resid = lhs - future
        pc_resid = pi[:, None] - kappa * y[:, None] - beta * pi_next
        return np.stack([is_resid, pc_resid], axis=-1)

    r1 = residuals(e1)
    r2 = residuals(e2)
    aio = np.mean(r1 * r2, axis=1)
    nested = np.mean(r1, axis=1) * np.mean(r2, axis=1)
    return {
        "states": int(states.shape[0]),
        "draws_per_stream": draws,
        "aio_mean_by_equation": np.mean(aio, axis=0).tolist(),
        "nested_mean_by_equation": np.mean(nested, axis=0).tolist(),
        "aio_minus_nested_by_equation": np.mean(aio - nested, axis=0).tolist(),
        "aio_finite": bool(np.all(np.isfinite(aio))),
        "nested_finite": bool(np.all(np.isfinite(nested))),
    }


def args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument("--dsge-root", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--target", choices=("canonical_small_nk_target", "neural_aio_target"), required=True)
    p.add_argument("--epochs", type=int, default=1000)
    p.add_argument("--batch", type=int, default=64)
    p.add_argument("--seeds", type=int, nargs=3, default=(20260729, 20260730, 20260731))
    return p.parse_args()


def main() -> int:
    a = args()
    os.environ.setdefault("CUDA_VISIBLE_DEVICES", "-1")
    os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")
    a.out.parent.mkdir(parents=True, exist_ok=True)
    source = a.dsge_root / "src/dsge_hmc/solvers/neural/_nk.py"
    import hashlib
    source_hash = hashlib.sha256(source.read_bytes()).hexdigest()
    compiled_artifacts = {}
    for name in ("_mkl_qz_ops.so", "_mkl_eig_ops.so", "_mkl_sylvester_ops.so", "_mkl_eigh_ops.so"):
        path = a.dsge_root / name
        if path.exists():
            compiled_artifacts[name] = hashlib.sha256(path.read_bytes()).hexdigest()
    sys.path.insert(0, str(a.dsge_root / "src"))
    import tensorflow as tf
    from dsge_hmc.solvers.neural import NeuralNKSolver
    from dsge_hmc.solvers.neural._networks import NeuralPolicyNetwork

    rows = []
    for seed in a.seeds:
        tf.keras.utils.set_random_seed(seed)
        solver = NeuralNKSolver(
            hidden=(32, 32), activation="tanh", lr=1e-3, epochs=a.epochs,
            batch=a.batch, domain_scale=3.5, nonlinear_is=True, seed=seed,
            target=a.target,
        )
        started = time.time()
        losses = solver.train(THETA, verbose=False)
        rng = np.random.default_rng(seed + 1000)
        heldout = rng.normal(size=(128, 2)) * np.array([0.12, 0.08])
        policy = solver.evaluate(heldout)
        reloaded = NeuralPolicyNetwork((32, 32), "tanh")
        reloaded(tf.constant(heldout, dtype=tf.float64), training=False)
        for dst, src in zip(reloaded.trainable_variables, solver._nn.trainable_variables):
            dst.assign(src)
        reload_policy = reloaded(tf.constant(heldout, dtype=tf.float64), training=False).numpy()
        residual_screen = fresh_residual_screen(solver, a.target, seed + 2000)
        canonical_screen = fresh_residual_screen(solver, "canonical_small_nk_target", seed + 3000)
        rows.append({
            "seed": seed,
            "initial_loss": float(losses[0]),
            "final_loss": float(losses[-1]),
            "loss_finite": bool(np.all(np.isfinite(losses))),
            "heldout_policy_finite": bool(np.all(np.isfinite(policy))),
            "heldout_policy_abs_max": float(np.max(np.abs(policy))),
            "concrete_function_count": len(solver._training_step._list_all_concrete_functions_for_serialization()),
            "checkpoint_reload_policy_max_abs_diff": float(np.max(np.abs(policy - reload_policy))),
            "target_residual_screen": residual_screen,
            "canonical_cross_target_screen": canonical_screen,
            "wall_seconds": time.time() - started,
        })

    finals = np.array([r["final_loss"] for r in rows])
    calibration_status = (
        "PASSED_ENGINEERING_CALIBRATION"
        if all(r["loss_finite"] and r["heldout_policy_finite"]
               and r["concrete_function_count"] == 1
               and r["checkpoint_reload_policy_max_abs_diff"] < 1e-12
               and r["target_residual_screen"]["aio_finite"]
               and r["target_residual_screen"]["nested_finite"]
               and r["canonical_cross_target_screen"]["aio_finite"]
               and r["canonical_cross_target_screen"]["nested_finite"]
               for r in rows)
        else "FAILED_ENGINEERING_CALIBRATION"
    )
    result = {
        "schema_version": "maliar-fixed-baseline-calibration-v1",
        "status": calibration_status,
        "target": a.target,
        "epochs": a.epochs,
        "batch": a.batch,
        "seeds": list(a.seeds),
        "theta": THETA.tolist(),
        "architecture": {"hidden": [32, 32], "activation": "tanh", "optimizer": "Adam", "learning_rate": 1e-3},
        "runs": rows,
        "descriptive_final_loss": {"mean": float(np.mean(finals)), "sd": float(np.std(finals, ddof=1)), "min": float(np.min(finals)), "max": float(np.max(finals))},
        "runtime": {"python": platform.python_version(), "tensorflow": tf.__version__, "cpu_only": os.environ.get("CUDA_VISIBLE_DEVICES") == "-1", "command": shlex.join(sys.argv)},
        "provenance": {"snapshot_root": str(a.dsge_root), "source_commit": "66a2bdfa75e4ed563817d4fc9802cd9448b8788e", "source_file": str(source), "source_sha256": source_hash, "compiled_artifacts_sha256": compiled_artifacts},
        "inference_status": {"hard_veto_screen": "clear" if calibration_status == "PASSED_ENGINEERING_CALIBRATION" else "failed", "statistically_supported_ranking": "none", "descriptive_only": True, "default_readiness": "not_evaluated"},
        "non_claims": ["No method ranking from three descriptive seeds", "No canonical accuracy or convergence claim", "No downstream likelihood, filtering, HMC, default, or publication claim"],
    }
    a.out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    return 0 if result["status"] == "PASSED_ENGINEERING_CALIBRATION" else 1


if __name__ == "__main__":
    raise SystemExit(main())
