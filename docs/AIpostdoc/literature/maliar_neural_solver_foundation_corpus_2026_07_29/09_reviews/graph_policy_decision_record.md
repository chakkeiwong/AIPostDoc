# Neural-Solver Graph-Policy Decision Record

Date: 2026-07-29

Status: `MATERIAL_TRAINING_BLOCKED_PENDING_DEDICATED_WORKTREE_REPAIR`

## Question

Can the existing fixed `NeuralNKSolver` path be used for a material research
run under the repository TensorFlow graph and derivative policy?

## Findings

1. `NeuralNKSolver.train` defines `step` with
   `@tf.function(jit_compile=True)` but no explicit `input_signature`. This
   leaves retracing/shape behavior implicit and does not satisfy the stable
   graph contract for a repeated scientific kernel.
2. `extract_coefficients` calls `GradientTape.jacobian`. That API may select
   TensorFlow pfor internally. No prior pfor approval exists for this lane.
3. The canonical model already exposes analytical TensorFlow Jacobians, so the
   pfor route is not needed for the canonical reference. For neural diagnostics,
   finite differences through `evaluate()` are the approved bounded fallback
   until a non-pfor derivative implementation is reviewed.
4. XLA is not itself the defect. It may remain enabled only after an explicit
   signature, compatibility check, host/device memory check, numerical
   equivalence check, compilation-cost record, and downstream validation.

## Skeptical Audit

The missing signature could produce a successful command whose graph behavior
is not the behavior being compared. The implicit pfor route could make a local
derivative diagnostic appear valid while violating the execution policy or
consuming uncontrolled memory. A short training loss would not detect either
problem. These are hard engineering vetoes, not proxy metrics.

## Required Dedicated-Worktree Repair

Before material training, create a clean or explicitly fingerprinted
`dsge_hmc` worktree from commit `66a2bdfa75e4ed563817d4fc9802cd9448b8788e` and:

- add an explicit fixed-shape `input_signature` to the training step;
- run a smoke test that proves no unintended retracing across the declared
  batch/epoch calls;
- replace neural coefficient Jacobian extraction with finite differences for
  diagnostics, or submit a pfor approval packet with bounded complexity and
  equivalence checks;
- keep source/provenance/artifact writing outside the compiled numerical kernel;
- record the exact target branch (`canonical_small_nk_target` or
  `neural_aio_target`) in the run manifest.

## Allowed Work Before Repair

- source and equation inspection;
- static compilation checks;
- the completed non-training AiO estimator-equivalence diagnostic;
- finite-difference diagnostics on an already instantiated network, if run
  outside material training and with explicit target labels.

## Non-Claims

This record does not establish that the solver is numerically wrong, that XLA
must be disabled, or that pfor would produce an incorrect derivative. It states
that the current path is not policy-compliant enough for a material training
comparison and identifies the smallest repair.
