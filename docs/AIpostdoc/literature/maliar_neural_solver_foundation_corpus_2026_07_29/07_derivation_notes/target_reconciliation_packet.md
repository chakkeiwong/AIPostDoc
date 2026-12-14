# SmallNK Target-Reconciliation Packet

Date: 2026-07-29

Status: `CANONICAL_TARGET_RECOMMENDED_NEURAL_ALTERNATIVE_PRESERVED`

## Decision Question

Does the fixed-parameter neural training residual in `dsge_hmc` compute the
same SmallNK equilibrium target as the canonical/Dynare model, or a different
target that must be evaluated separately?

## Source-Grounded Objects

The canonical source/code residual is the first equation of
`SmallNKCanonical.residuals` and the pinned Dynare reference:

```text
exp(-sigma_c*y_t)
- exp(-sigma_c*y_{t+1} - pi_{t+1} + i_t
      - sigma_c*(1-rho_a)*a_t) = 0.
```

With the Taylor rule and the positive current-period factor divided out, its
conditional expectation is equivalent to the canonical transformed target

```text
exp(-sigma_c*y_t - i_t + sigma_c*(1-rho_a)*a_t)
- E_t[exp(-sigma_c*y_{t+1} - pi_{t+1})] = 0.
```

The active unconditional neural path in `_nk.py` instead estimates

```text
exp(-sigma_c*y_t - i_t + sigma_c*(1-rho_a)*a_t)
- E_t[exp(-sigma_c*y_{t+1}
         + sigma_c*sigma_a*epsilon_{a,t+1} - pi_{t+1})] = 0.
```

The difference is the explicit `+ sigma_c*sigma_a*epsilon_a` term inside the
future exponential. It is present in both the fixed and conditioned neural
residual paths. It is not present in the canonical/Dynare residual after the
future policy is evaluated at `a_{t+1}`.

## Verdict

`wrong relative to the canonical/Dynare target`: the active neural expression
is not proven equal to the canonical transformed residual and, as written,
contains an additional innovation term.

`coherent distinct target`: the local affine derivation in
`dsge_hmc/docs/plans/smallnk-aio-linear-oracle-proposition-note-2026-05-17.tex`
shows that the neural expression defines a mathematically coherent nonlinear
Euler/Jensen target. For fixed first-order slopes, its Gaussian moment-generating
function produces an order-variance intercept correction. The frozen affine
audit found the exact correction to be the conditional affine optimum at the
tested shock scales. This supports coherence of the alternative target; it does
not establish equivalence to the canonical model.

`unsupported as a canonical claim`: no checked source or derivation currently
justifies calling the extra term a faithful implementation of the canonical
SmallNK equation. The existing verifier records
`training_canonical_equation_match=false` and leaves equation authority
unresolved.

## Branch Contract

Until a dedicated implementation worktree resolves the authority choice, all
experiments must label the branches separately:

| Branch | Mathematical target | Allowed interpretation |
| --- | --- | --- |
| `canonical_small_nk_target` | Canonical/Dynare residual above | Local economic/reference accuracy and downstream validation target |
| `neural_aio_target` | Current residual with the explicit innovation term | Separate nonlinear/Jensen target characterization only |

Agreement with `neural_aio_target` must not be reported as canonical SmallNK
accuracy. Agreement with the canonical target must be checked by an independent
residual evaluator, not inferred from training loss.

## Recommended Repair Boundary

The safest baseline for a Maliar-method comparison is the canonical target,
because it is the repository's declared SmallNK equilibrium authority and has a
pinned Dynare reference. A dedicated `dsge_hmc` worktree should therefore either:

1. remove the extra innovation term from a new `canonical` training branch; or
2. retain the current expression under an explicit `neural_aio` target name and
   add a separate canonical residual branch.

The dirty `dsge_hmc` worktree must not be edited to make this choice. The
alternative branch remains scientifically useful, but it is not a drop-in
canonical solver.

## Evidence Used

- `MathDevMCP`/source-led audit: `09_reviews/aio_to_nk_code_audit.json` and
  `source_latex_code_alignment_matrix.md`.
- Canonical implementation: `dsge_hmc/src/dsge_hmc/models/canonical.py`.
- Neural implementation: `dsge_hmc/src/dsge_hmc/solvers/neural/_nk.py`.
- Existing target verifier metadata:
  `dsge_hmc/src/dsge_hmc/validation/candidate_problems.py`.
- Affine derivation and frozen audit:
  `dsge_hmc/docs/plans/smallnk-aio-linear-oracle-proposition-note-2026-05-17.tex`
  and `dsge_hmc/docs/plans/smallnk-frozen-aio-residual-audit-result-2026-05-17.md`.

## Non-Claims

This packet does not prove that the canonical branch trains better, that the
current neural branch is economically useless, that either branch converges, or
that either branch is valid inside filtering/HMC. Those are downstream
experiments after target identity and implementation policy are fixed.
