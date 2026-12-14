# Isolated `dsge_hmc` Repair Specification

Date: 2026-07-29

The material calibration used a commit-pinned source archive under
`/tmp/dsge_hmc-maliar-baseline`, not the dirty shared `dsge_hmc` checkout. Git
could not create a branch/worktree because the shared repository metadata was
read-only. The following changes were made only in that `/tmp` snapshot.

## `NeuralNKSolver`

- Added `target` with allowed values `canonical_small_nk_target` and
  `neural_aio_target`.
- Added fixed-shape `tf.TensorSpec([batch, 2], tf.float64)` signatures for
  states and the two shock streams.
- Exposed the compiled training function for graph-count diagnostics.
- Added a canonical branch that omits the explicit
  `sigma_c*sigma_a*epsilon_a` term and preserves the existing neural-AiO branch
  under its explicit label.
- Replaced `GradientTape.jacobian` in local coefficient extraction with central
  finite differences, avoiding implicit pfor in this diagnostic path.

## Evidence

- Repaired snapshot source hash:
  `e1e4c2117c6de2c7193789c9a9e0cd2d8b2a05251b3f16e2251eff7db4447439`.
- Original shared source hash:
  `58fbf3bd768aa969f186b0d1f5093a2fef2169cf9258fb7735807b2bfb849a87`.
- Commit pin: `66a2bdfa75e4ed563817d4fc9802cd9448b8788e`.
- Matching compiled library hashes are recorded in both calibration JSON
  artifacts.

## Integration Boundary

This is not an applied patch to `dsge_hmc`. A future writable dedicated branch
must reimplement the specification, run source/tests and review the diff, and
then decide whether the canonical branch or the named neural-AiO branch is the
intended local API. The calibration artifacts are evidence for the isolated
snapshot only and do not authorize a default change.
