# D58 Node 006: Theta Active Nonfinite Hessian

Date: 2026-06-21

## Classification

```text
EXPAND_NOW
```

## Observation

The sixth staged unfreeze restored `theta` as an active estimated parameter:

```text
variant: d58_w49_unfreeze_theta_m4cov
theta start: 0.95
active parameters: 49
```

Dynare parsed and exited 0 after `201.303` seconds. It wrote a mode file, but
the covariance gate failed:

| diagnostic | result |
| --- | --- |
| `xparam1` finite | `49/49` |
| final `theta` mode | `0.9457165063009714` |
| `hh` finite | `2304/2401` |
| nonfinite Hessian entries | `97` |
| Hessian status | `fail:nonfinite` |
| reported `theta` s.d. | `NaN` |
| Laplace density | `NaN` |

## Interpretation

`theta` is no longer only an inherited prior-warning quarantine. In the D58
one-parameter restoration test it completes, but the completed artifact fails
the finite/PD covariance gate with a nonfinite Hessian row/column pattern.

The generated variant kept an obsolete quarantine comment below the restored
row. The active-parameter order and mode file confirm `theta` was estimated,
so this is a cosmetic generator issue rather than an execution ambiguity.

## Expansion Decision

Continue exact gap classification to the final missing pydsge-prior quantity:

```text
d58_w49_unfreeze_pac_m4cov
```

After `pac`, D58 should refresh the gap ledger and produce a resolved-or-blocked
report unless a cumulative restorable subset remains worth testing inside the
same evidence contract.

## Non-Claims

No posterior validity, convergence, final BGS model, parameter estimate,
pydsge-Dynare equivalence, shock extraction, or counterfactual claim.
