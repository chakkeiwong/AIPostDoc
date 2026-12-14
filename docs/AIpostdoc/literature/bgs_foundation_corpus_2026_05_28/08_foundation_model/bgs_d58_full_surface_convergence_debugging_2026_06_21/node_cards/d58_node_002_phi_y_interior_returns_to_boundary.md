# D58 Node 002: Phi-Y Interior Start Returns To Boundary

Date: 2026-06-21

## Classification

```text
EXPAND_NOW
```

## Observation

The second staged unfreeze restored `phi_y` as an active estimated parameter
but initialized it at the D56C/D56D interior witness:

```text
variant: d58_w49_unfreeze_phi_y_interior_m4cov
phi_y start: 0.1148303626
active parameters: 49
```

Dynare parsed and exited 0 after `207.098` seconds, but the covariance gate
failed:

| diagnostic | result |
| --- | --- |
| `xparam1` finite | `49/49` |
| final `phi_y` mode | `0.0010011977950567376` |
| `hh` finite | `2304/2401` |
| nonfinite Hessian entries | `97` |
| Hessian status | `fail:nonfinite` |
| Laplace density | `NaN` |
| reported `phi_y` s.d. | `NaN` |

## Interpretation

This rules out the narrow explanation that the D58 `phi_y` failure was only a
bad boundary start. With the prior restored and an interior start, Dynare moves
`phi_y` back to the lower bound and reproduces the nonfinite row/column
covariance failure.

## Expansion Decision

Do not close the D58 run. Full 54-parameter reconciliation is blocked if
`phi_y` must be active, but the D58 evidence contract also requires exact
classification of the remaining 54-vs-48 gap. The next reasonable in-contract
node is:

```text
d58_w49_unfreeze_lev_m4cov
```

This reproduces and localizes the prior D56H evidence that `LEV`, when active
with `phi_y` frozen, creates a finite but non-PD Hessian dominated by the
leverage direction.

## Non-Claims

No posterior validity, convergence, final BGS model, parameter estimate,
pydsge-Dynare equivalence, shock extraction, or counterfactual claim.
