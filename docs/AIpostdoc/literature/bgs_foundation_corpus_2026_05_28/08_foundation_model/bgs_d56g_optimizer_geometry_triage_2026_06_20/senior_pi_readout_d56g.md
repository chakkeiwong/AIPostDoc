# Senior PI Readout: D56G Optimizer Geometry

Date: 2026-06-20

## Bottom Line

We are not at the final working BGS model yet, but D56G made a concrete advance.

The D56F problem was partly optimizer-route-specific. `mode_compute=5` could not
finish and save a mode, even on the reduced dynamic surface. D56G switched to
`mode_compute=4` and saved a finite reduced dynamic mode in about 25 seconds.

The remaining blocker is now covariance/Hessian, not mode-save mechanics.
When covariance was requested, Dynare wrote a mode file with `hh`, but `hh` has
only `2401/2500` finite entries. This fails the finite covariance gate, so no
posterior, MH mechanics, shock extraction, or final-model claim is allowed.
The nonfinite pattern is now localized: `phi_y` is at its lower bound `0.001`,
and its Hessian row/column is nonfinite.

## What We Have

Usable with limits:

```text
local_inputs/d56g_w50_m4c0/Output/d56g_w50_m4c0_mode.mat
```

This has finite `xparam1` on the reduced 50-parameter dynamic surface. It is a
diagnostic start point only.

Not usable as covariance:

```text
local_inputs/d56g_w50_m4cov/Output/d56g_w50_m4cov_mode.mat
```

It has finite `xparam1`, but `hh_finite=2401/2500`; standard errors and
Laplace density are NaN.

## Decision

Continue debugging, but change the target from mode-save repair to
covariance/Hessian repair. The next block should be D56H:

```text
D56H_REDUCED_DYNAMIC_HESSIAN_COVARIANCE_REPAIR_OR_NO_POSTERIOR_CERTIFICATE
```

Do not run posterior/MCMC, shock extraction, or counterfactuals until a finite
positive-definite covariance exists.

The most direct next diagnostic is a package-local reduced dynamic
`phi_y`-freeze or reviewed `phi_y` lower-bound/tighter-prior experiment. That
would test whether the current covariance blocker is localized to the Taylor
rule output-gap response boundary or whether more flat directions appear after
`phi_y` is removed.
