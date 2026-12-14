# D58 Node 003: LEV Active Produces Negative Hessian Direction

Date: 2026-06-21

## Classification

```text
EXPAND_NOW
```

## Observation

The third staged unfreeze restored `LEV` as an active estimated parameter while
leaving `phi_y` frozen at the D56H diagnostic boundary value:

```text
variant: d58_w49_unfreeze_lev_m4cov
LEV start: 3.603385469077697
active parameters: 49
```

Dynare parsed and exited 0 after `141.124` seconds. It wrote a mode file with a
finite parameter vector and finite Hessian/covariance entries, but the
positive-definiteness gate failed:

| diagnostic | result |
| --- | --- |
| `xparam1` finite | `49/49` |
| `hh` finite | `2401/2401` |
| Cholesky | `fail:LinAlgError` |
| minimum Hessian eigenvalue | `-415.96455440150055` |
| negative eigenvalue count | `1` |
| top negative-direction loading | `LEV`, abs loading `0.8868220063683991` |
| second loading | `mean_term_spread`, abs loading `0.44056178202971263` |
| dropping `LEV` principal submatrix | Cholesky pass, min eigenvalue `0.6727159172280966` |
| dropping `mean_term_spread` principal submatrix | Cholesky pass, min eigenvalue `0.6765374857792527` |

## Interpretation

This reproduces the D56H `LEV` blocker in the D58 package. The issue is not
missing mode output or nonfinite Hessian arithmetic. The active `LEV` direction
creates one finite negative-curvature direction, with `LEV` dominating the weak
eigenvector and `mean_term_spread` coupled to it.

## Expansion Decision

Full 54-parameter Dynare covariance cannot pass on the current surface while
`phi_y` and `LEV` are active under these priors/starts. Continue D58 as an exact
gap-classification run, because the evidence contract asks whether the
54-vs-48 gap can be closed or precisely classified.

The next in-contract node is:

```text
d58_w49_unfreeze_rho_g_m4cov
```

This tests whether `rho_g`, previously inherited from D56 boundary repair, is a
current W48 blocker or an inherited quarantine that can be restored once
`phi_y` and `LEV` remain frozen.

## Non-Claims

No posterior validity, convergence, final BGS model, parameter estimate,
pydsge-Dynare equivalence, shock extraction, or counterfactual claim.
