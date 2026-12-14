# D384 Ridge-Aware Bounded Posterior Protocol

Date: 2026-07-03 HKT

Verdict:

```text
D384_RIDGE_AWARE_BOUNDED_POSTERIOR_PROTOCOL_READY_WITH_NONCLAIMS
```

This protocol is not posterior runtime and not posterior convergence evidence.
It is the contract a future bounded posterior diagnostic must satisfy before
the report may strengthen posterior claims for the restricted active-lambda
surface.

## Ridge Coordinate

The ridge coordinate is estimated from D299 two-dimensional synthetic winners:

```text
theta_frac_mean = 0.135714
sig_i_frac_mean = -0.178571
sig_r_frac_mean = -0.25
unit_vector = (0.404072, -0.531674, -0.744344)
```

Interpretation: the monitored direction is theta up, investment-shock scale
down, and monetary-policy-shock scale down. This direction is source-coherent:
theta governs banker continuation/amplification, while sig_i and sig_r scale
primitive shocks.

## Required Future Runtime Diagnostics

Any future bounded posterior run must report:

1. chain movement along the ridge coordinate and orthogonal directions;
2. profile-conditional log likelihood and log posterior along the ridge;
3. whether high posterior draws sit on grid/support boundaries;
4. R-hat/ESS or equivalent diagnostics for the ridge coordinate itself;
5. posterior summaries both unconditional and conditional on ridge position;
6. a veto if chains collapse to different ridge locations with similar
   likelihood.

## Pass/Fail Boundary

A future bounded posterior diagnostic can support only a restricted posterior
claim if:

1. implementation parity remains satisfied;
2. ridge-coordinate diagnostics mix across the monitored direction;
3. orthogonal directions are stable under profile-conditional checks;
4. boundary mass is low or explicitly explained;
5. no OBC/effect-size or final full-BGS claims are inferred.

If any of these fail, the D383 nonidentification certificate remains the live
posterior boundary.
