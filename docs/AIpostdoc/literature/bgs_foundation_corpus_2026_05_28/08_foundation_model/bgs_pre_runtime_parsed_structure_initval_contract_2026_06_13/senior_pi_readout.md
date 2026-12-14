# Senior PI Readout

Date: 2026-06-13

## Decision

```text
BGS_FIRST_RUNTIME_GATE_AUTHORIZATION_READY_WITH_LIMITS
```

We are now past the parser/preprocessor gate and have a no-runtime contract for the next boundary.
The draft is parseable and its 124 parameter assignments evaluate finitely, but it is still not a
validated model.

## What The Contract Says

The first runtime step, if authorized, should be residual-only:

```text
isolated copy
explicit zero initvals for all 75 endogenous variables
zero shocks for all 11 exogenous innovations
run only `resid(1);`
classify residuals by equation family and branch/guard sensitivity
```

The first runtime step should not run `steady`, `check`, simulation, estimation, likelihood,
posterior, MCMC/HMC, or empirical code.

## Why This Is The Right Next Boundary

Parser success tells us the `.mod` is syntactically acceptable to Dynare. It does not tell us
whether the model has a steady state, whether residuals are small, whether the branch choices are
right, or whether OBC/ZLB/QE/CBL details are valid. The residual-only gate is the smallest runtime
move that can expose mechanical equation-family problems without pretending to solve the paper.

## Recommended Next Decision

```text
AUTHORIZE_BGS_FIRST_RESIDUAL_ONLY_RUNTIME_ENTRY_GATE
```

If authorized, the next package should be explicitly runtime-bounded and should treat residual
output as classification evidence, not correctness evidence.
