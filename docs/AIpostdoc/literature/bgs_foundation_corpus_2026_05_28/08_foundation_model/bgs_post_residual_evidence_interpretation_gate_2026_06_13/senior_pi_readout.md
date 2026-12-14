# Senior PI Readout

Date: 2026-06-13

## Decision

```text
BGS_POST_RESIDUAL_EVIDENCE_INTERPRETED_AND_NEXT_GATE_SELECTED_WITH_LIMITS
```

The residual-only success is real but low-discrimination. The all-zero residual table mainly tells
us that the branch-preserving draft is a mechanically runnable homogeneous linearized model at the
zero deviation baseline. It does not tell us that the branch choices are right.

## What We Learned

- Dynare generated 79 equations: 75 original tagged equations plus 4 auxiliaries.
- The auxiliaries come from second-lag QE-GDP terms and lagged price/wage markup shocks.
- The generated static residual formulas are homogeneous in variables and shocks.
- With all endogenous variables and exogenous innovations set to zero, all original tagged
  residuals are mechanically zero.

## What We Should Not Do Next

We should not jump straight to "the BGS model works" or to broad simulation/estimation. We also
should not treat an immediate `check` result on only L64-A/L68-A/EQ8-A as branch truth.

## Recommended Next Big Gate

```text
AUTHORIZE_BGS_BRANCH_STRESS_RESIDUAL_SENSITIVITY_PORTFOLIO_GATE
```

That gate would build isolated comparator copies for retained L64/L68/EQ8 alternatives and run
residual-only diagnostics, including nonzero diagnostic probes, to see which rows actually
distinguish the branch portfolio before any `check` or simulation work.

## Non-Claim Boundary

No BGS correctness, branch truth, steady/check/determinacy, solver, simulation, empirical,
executable-readiness, or runtime-readiness claim follows from this package.
