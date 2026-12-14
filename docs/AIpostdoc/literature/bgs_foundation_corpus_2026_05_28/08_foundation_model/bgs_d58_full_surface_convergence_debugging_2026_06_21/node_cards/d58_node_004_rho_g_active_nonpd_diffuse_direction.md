# D58 Node 004: Rho-G Active Mode Exists But Covariance Is Non-PD

Date: 2026-06-21

## Classification

```text
EXPAND_NOW
```

## Observation

The fourth staged unfreeze restored `rho_g` as an active estimated parameter
while leaving `phi_y`, `LEV`, `lamb_cbl`, `theta`, and `pac` frozen or
quarantined:

```text
variant: d58_w49_unfreeze_rho_g_m4cov
rho_g start: 0.8
active parameters: 49
```

Dynare parsed and exited 0 after `587.523` seconds. It wrote a mode file:

| diagnostic | result |
| --- | --- |
| `xparam1` finite | `49/49` |
| final `rho_g` mode | `0.8775287996184566` |
| `hh` finite | `2401/2401` |
| Cholesky | `fail:LinAlgError` |
| minimum Hessian eigenvalue | `-8.502349953301355` |
| negative eigenvalue count | `1` |
| top negative-direction loading | `phiss`, abs loading `0.43928589080046615` |
| `rho_g` in top negative-direction loadings | no |
| dropping `mean_term_spread` principal submatrix | Cholesky pass |
| dropping `psi` principal submatrix | Cholesky pass |
| dropping `mean_spread` principal submatrix | Cholesky pass |
| dropping `e_lk` principal submatrix | Cholesky pass |

## Interpretation

`rho_g` is not like `phi_y`: the optimizer can keep it active away from a hard
boundary and produce a completed mode artifact. It is also not like `LEV`: the
weak direction is not dominated by the restored parameter. However, this node
still fails the finite/PD covariance gate, and Dynare reports a `NaN` Laplace
density.

The current evidence classifies active `rho_g` as:

```text
mode_exists_but_covariance_nonpd_on_reduced_surface
```

not as a solved/restorable dimension.

## Expansion Decision

Continue exact gap classification. The next in-contract node is:

```text
d58_w49_unfreeze_lamb_cbl_m4cov
```

The older D56D repair packet proposed but did not actually run the
`lamb_cbl`-only branch, so D58 should not carry it as classified without a
package-local run.

## Non-Claims

No posterior validity, convergence, final BGS model, parameter estimate,
pydsge-Dynare equivalence, shock extraction, or counterfactual claim.
