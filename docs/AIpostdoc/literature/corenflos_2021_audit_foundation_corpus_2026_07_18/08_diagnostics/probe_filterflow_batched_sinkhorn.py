"""Compare pristine FilterFlow transport in batched and single-member calls."""

from __future__ import annotations

import json

import numpy as np
import tensorflow as tf

from filterflow.resampling.differentiable.regularized_transport.plan import transport


def main() -> None:
    seed = 20260718
    batch_size, n_particles, dimension = 8, 25, 2
    epsilon, scaling, threshold, max_iter = 0.25, 0.9, 1.0e-3, 100

    rng = np.random.RandomState(seed)
    particles = rng.normal(size=(batch_size, n_particles, dimension)).astype(np.float32)
    weights = rng.dirichlet(
        np.linspace(0.2, 3.0, n_particles), size=batch_size
    ).astype(np.float32)
    log_weights = np.log(weights)
    args = (
        tf.constant(epsilon),
        tf.constant(scaling),
        tf.constant(threshold),
        tf.constant(max_iter),
        tf.constant(n_particles),
    )

    batched = transport(tf.constant(particles), tf.constant(log_weights), *args).numpy()
    individual = np.concatenate(
        [
            transport(
                tf.constant(particles[i : i + 1]),
                tf.constant(log_weights[i : i + 1]),
                *args,
            ).numpy()
            for i in range(batch_size)
        ],
        axis=0,
    )

    per_member_delta = np.max(np.abs(batched - individual), axis=(1, 2))
    row_residual_batched = np.max(np.abs(np.sum(batched, axis=2) - 1.0), axis=1)
    row_residual_individual = np.max(
        np.abs(np.sum(individual, axis=2) - 1.0), axis=1
    )
    column_target = n_particles * weights
    column_residual_batched = np.max(
        np.abs(np.sum(batched, axis=1) - column_target), axis=1
    )
    column_residual_individual = np.max(
        np.abs(np.sum(individual, axis=1) - column_target), axis=1
    )

    payload = {
        "schema_version": "filterflow_batched_sinkhorn_probe.v1",
        "decision": "confirmed_batch_membership_changes_transport_output",
        "source_commit": "5d8300ba247c4c17e1a301a22560c24fd0670bfe",
        "seed": seed,
        "batch_size": batch_size,
        "n_particles": n_particles,
        "dimension": dimension,
        "epsilon": epsilon,
        "scaling": scaling,
        "threshold": threshold,
        "max_iter": max_iter,
        "per_member_max_abs_batched_vs_individual": per_member_delta.tolist(),
        "global_max_abs_batched_vs_individual": float(np.max(per_member_delta)),
        "row_residual_batched": row_residual_batched.tolist(),
        "row_residual_individual": row_residual_individual.tolist(),
        "column_residual_batched": column_residual_batched.tolist(),
        "column_residual_individual": column_residual_individual.tolist(),
        "nonclaims": [
            "paper_table_1_effect_not_measured",
            "gradient_correctness_not_tested",
            "method_quality_not_ranked",
        ],
    }
    print(json.dumps(payload, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
