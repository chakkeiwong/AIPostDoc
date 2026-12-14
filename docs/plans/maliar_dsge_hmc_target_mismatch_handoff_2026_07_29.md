# `dsge_hmc` SmallNK Target-Mismatch Handoff

Date: 2026-07-29

Audience: the `dsge_hmc` implementation/review agent.

Status: `SOURCE_REVIEW_REQUESTED`

## Purpose

Please inspect whether the active neural SmallNK residual computes the intended
canonical/Dynare model or a different target. Do not assume that the observed
term is a bug merely because it differs from the canonical implementation;
derive the residual from the model primitives and timing first.

## Reported Mismatch

The canonical/Dynare SmallNK equation is represented in
`src/dsge_hmc/models/canonical.py` and the pinned Dynare reference as

```text
exp(-sigma_c*y_t)
- exp(-sigma_c*y_{t+1} - pi_{t+1} + i_t
      - sigma_c*(1-rho_a)*a_t) = 0.
```

After moving the positive current-period factor outside the conditional
expectation, the corresponding future term is

```text
exp(-sigma_c*y_{t+1} - pi_{t+1}).
```

The active neural residual in
`src/dsge_hmc/solvers/neural/_nk.py` currently uses

```text
exp(-sigma_c*y_{t+1}
    + sigma_c*sigma_a*epsilon_a
    - pi_{t+1}).
```

The same explicit innovation term appears in the fixed and conditioned neural
paths. Both paths also evaluate the future policy at the shock-updated state,

```text
a_{t+1} = rho_a*a_t + sigma_a*epsilon_a.
```

The question is whether this is intentional because of a different primitive
variable definition, or whether the innovation has been counted twice or put
in the wrong location.

## Current Evidence

MathDevMCP ran a bounded derivation audit on the scoped equality

```text
-sigma_c*y_prime + sigma_c*sigma_a*epsilon_a - pi_prime
  = -sigma_c*y_prime - pi_prime.
```

The symbolic route was diagnostic/unknown, but the finite-domain route found a
counterexample and refuted the equality. Therefore the two expressions are not
algebraically identical for nonzero `sigma_c`, `sigma_a`, and `epsilon_a`.

This establishes a target mismatch, not yet the intent of the implementation.
The local affine derivation in
`docs/plans/smallnk-aio-linear-oracle-proposition-note-2026-05-17.tex` shows
that the neural expression can define a coherent nonlinear/Jensen target with
a variance-dependent intercept. That supports preserving it as a named
alternative, but does not make it canonical.

Supporting DynareMCP artifacts:

- `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/07_derivation_notes/target_reconciliation_packet.md`
- `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/09_reviews/mathdev_target_reconciliation_derivation_audit.md`
- `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/09_reviews/graph_policy_decision_record.md`
- `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/10_orchestration/wp4_calibration_result.md`

## Required Review

1. Re-derive the nonlinear Euler equation from the stated SmallNK household
   preferences, shock process, timing, and definition of `a_t`.
2. Compare that derivation line by line with both
   `SmallNKCanonical.residuals` and `_nk.py`.
3. Decide one of:

   - `canonical_equation_bug`: the explicit innovation term is not part of the
     intended canonical target;
   - `intentional_alternative_target`: the term follows from an explicitly
     different variable/primitive convention; or
   - `target_definition_unresolved`: the source model and local notation are
     insufficient to decide.

4. If the canonical branch is intended, implement it only in a clean,
   dedicated `dsge_hmc` worktree. Preserve the current expression as an
   explicitly named `neural_aio_target` branch until the scientific decision is
   closed.
5. Keep the target selector, explicit fixed-shape TensorFlow signature, and
   finite-difference diagnostic policy from the isolated repair specification:
   `10_orchestration/isolated_repair_spec.md`.

## Minimum Tests Requested

Add or run tests that establish:

- canonical branch parity with the canonical/Dynare residual at zero and
  nonzero innovations;
- neural-AiO branch parity with its explicitly declared expression;
- zero-shock equivalence of the two branches;
- nonzero-shock target difference with a recorded finite discrepancy;
- independent two-draw AiO versus nested conditional-mean estimates;
- one concrete compiled TensorFlow graph for repeated fixed-shape calls;
- finite-difference policy derivative diagnostics without implicit pfor; and
- checkpoint/reload policy parity.

## Interpretation Boundary

The completed smoke/calibration artifacts showed finite training in both
branches, but they do not establish that either branch solves the economic
model. In particular:

- lower training loss is not evidence of canonical accuracy;
- the two branch losses cannot be ranked because they target different
  mathematical objects;
- the AiO estimator-equivalence result validates the two-draw estimator on a
  fixed residual surface, not the residual specification itself; and
- no filtering, likelihood, posterior, HMC, default, or publication claim is
  open.

## Requested Output

Please return a short source-grounded decision record containing:

- the derived equation and notation mapping;
- the classification above;
- exact files/lines changed if a repair is justified;
- tests and commands run;
- remaining uncertainty and falsifier; and
- an explicit statement of whether the result is canonical accuracy or only a
  named alternative-target characterization.
