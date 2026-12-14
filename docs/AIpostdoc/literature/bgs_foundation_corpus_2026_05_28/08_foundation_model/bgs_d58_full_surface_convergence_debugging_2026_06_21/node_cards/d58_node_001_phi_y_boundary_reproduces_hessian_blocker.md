# D58 Node 001: Phi-Y Boundary Unfreeze Reproduces Hessian Blocker

Date: 2026-06-21

## Classification

```text
EXPAND_NOW
```

## Observation

The first staged unfreeze restored `phi_y` as an active estimated parameter at
the D56H boundary/freeze value:

```text
variant: d58_w49_unfreeze_phi_y_boundary_m4cov
phi_y start: 0.001000000055106728
active parameters: 49
```

Dynare parsed and exited 0, but the covariance gate failed:

| diagnostic | result |
| --- | --- |
| `xparam1` finite | `49/49` |
| `phi_y` mode | approximately `0.001` |
| `hh` finite | `2304/2401` |
| nonfinite entries | `97` |
| Laplace density | `NaN` |
| reported `phi_y` s.d. | `NaN` |

This reproduces the D56G `phi_y` boundary Hessian blocker when `phi_y` is active
and initialized at the lower-bound value.

## Expansion Decision

Do not close. The next reasonable in-contract node is:

```text
d58_w49_unfreeze_phi_y_interior_m4cov
```

using the older D56C/D56D interior `phi_y` mode witness around `0.1148303626`.
This distinguishes "active `phi_y` is impossible" from "boundary start causes
the Hessian blocker."

## Non-Claims

No posterior validity, convergence, final BGS model, parameter estimate,
pydsge-Dynare equivalence, shock extraction, or counterfactual claim.
