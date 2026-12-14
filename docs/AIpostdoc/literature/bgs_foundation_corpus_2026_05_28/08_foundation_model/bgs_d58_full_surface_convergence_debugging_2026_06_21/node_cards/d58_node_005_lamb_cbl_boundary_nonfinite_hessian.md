# D58 Node 005: Lamb-CBL Boundary Nonfinite Hessian

Date: 2026-06-21

## Classification

```text
EXPAND_NOW
```

## Observation

The fifth staged unfreeze restored `lamb_cbl` as an active estimated parameter
while leaving `phi_y`, `LEV`, `rho_g`, `theta`, and `pac` frozen or
quarantined:

```text
variant: d58_w49_unfreeze_lamb_cbl_m4cov
lamb_cbl start: 3.0
active parameters: 49
```

Dynare parsed and exited 0 after `178.981` seconds. It wrote a mode file, but
the covariance gate failed:

| diagnostic | result |
| --- | --- |
| `xparam1` finite | `49/49` |
| final `lamb_cbl` mode | `0.10000000471505609` |
| `hh` finite | `2304/2401` |
| nonfinite Hessian entries | `97` |
| Hessian status | `fail:nonfinite` |
| reported `lamb_cbl` s.d. | `NaN` |
| Laplace density | `NaN` |

## Interpretation

This repairs an evidence gap from the older D56D packet: the
`lamb_cbl`-only branch had been proposed but not run. D58 now shows that active
`lamb_cbl` is a hard boundary/nonfinite-Hessian blocker on the reduced W48
surface. Dynare moves it to its lower bound and emits the same full row/column
nonfinite pattern seen for active `phi_y`.

## Expansion Decision

Continue exact gap classification. The next in-contract nodes are the two
remaining pydsge-prior quantities absent from W48 because they were quarantined
before the D56H covariance pass:

```text
d58_w49_unfreeze_theta_m4cov
d58_w49_unfreeze_pac_m4cov
```

These are lower priority than `phi_y`, `LEV`, `rho_g`, and `lamb_cbl`, but they
must be tested or precisely deferred before D58 can claim the 54-vs-48 gap has
been classified.

## Non-Claims

No posterior validity, convergence, final BGS model, parameter estimate,
pydsge-Dynare equivalence, shock extraction, or counterfactual claim.
