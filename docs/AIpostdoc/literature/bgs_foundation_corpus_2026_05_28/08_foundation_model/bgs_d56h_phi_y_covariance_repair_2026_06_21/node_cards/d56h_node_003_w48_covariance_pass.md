# D56H Node 003: W48 Covariance Gate Pass With Limits

Date: 2026-06-21

## Node Classification

```text
PASS_WITH_LIMITS
EXPAND_NOW_TO_TINY_MECHANICS_AND_MATCHING_REFRESH
```

## Observation

The package-local successor
`d56h_w48_freeze_phi_y_lev_m4cov.mod` parses and runs under bounded Dynare.
Dynare exits 0 in 131.661 seconds and writes:

```text
local_inputs/d56h_w48_freeze_phi_y_lev_m4cov/Output/d56h_w48_freeze_phi_y_lev_m4cov_mode.mat
```

Mode inspection reports:

| diagnostic | result |
| --- | --- |
| active parameter count | `48` |
| `xparam1` finite | `48/48` |
| `hh` finite | `2304/2304` |
| nonfinite Hessian entries | `0` |
| Cholesky | `pass` |
| final objective | `1043.7963563999476` |
| Laplace log data density | `-1167.705422` |

## Interpretation

This repairs the immediate covariance artifact blocker exposed in D56G and the
first D56H run. The repair is diagnostic, not a production posterior decision:
`phi_y` is frozen at its D56G lower-bound mode value and `LEV` is frozen at the
previous D56H mode value.

The result changes the board from:

```text
no usable Dynare covariance on the reduced dynamic surface
```

to:

```text
usable 48-parameter diagnostic Dynare mode/covariance surface
```

## Allowed Successor

The next legitimate work remains inside the existing evidence contract:

1. Run a tiny `mh40` mechanics confirmation that consumes this finite/PD mode
   file.
2. Refresh the D57 matching/non-certificate against this 48-parameter Dynare
   surface.

## Non-Claims

This node does not establish posterior validity, convergence, parameter
estimates, pydsge-Dynare equivalence, final BGS truth, shock extraction
readiness, counterfactual readiness, or production prior policy.
