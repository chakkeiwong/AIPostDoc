# Table 5 Decision-Rule Extraction Map

Date: 2026-07-15

Status: `NO_MODEL_EXECUTION_MAPPING_CONTRACT`

## Source Object

The extraction source is the preserved paper-beta, first-seed Dynare result
from accepted `full_v3`, SHA-256
`84d8591ceaf79dcf8e7ab9fe93b7031b00f2f92eddb80f8ffec260720f90b77a`.
It reports Dynare producer version 5.0 and contains `M_`, `oo_`, and `options_`,
including `oo_.dr.ghx`, `oo_.dr.ghu`, ordering metadata, steady state, shock
covariance, parameters, and stored simulated paths. Reading this MAT file does
not solve or execute a model.

## Ordering And Timing

Dynare decision-rule rows follow `oo_.dr.order_var`, not declaration order:

```text
c, q, l, u, ul, c_y, i_y, invest, nx, i_y_percentage,
c_y_percentage, log_y, log_c, log_i, delta_y, b, z, k, y, g, uc
```

With `M_.nstatic=15` and `M_.nspred=5`, the state rows are:

```text
b, z, k, y, g
```

Shock columns follow `M_.exo_names`:

```text
eps_z, eps_g
```

The exact first-order recurrence is:

```text
y_t - y_bar = ghx (x_(t-1) - x_bar) + ghu eps_t.
```

It reproduces all 99,999 transitions observable between adjacent stored
endogenous columns with maximum absolute error below `1e-12`. The first stored
column cannot be replayed independently because the pre-simulation initial
state was not retained.

## Augmented State

Contemporaneous shock feed-through is material. Define:

```text
w_t = [x_(t-1); eps_t],
A_aug = [[Gx, Gu], [0, 0]],
B_aug = [[0], [I]],
w_t = A_aug w_(t-1) + B_aug eps_t.
```

`Gx` and `Gu` are the five state rows of `ghx` and `ghu`. An observable's
loading on `w_t` is its complete `[ghx_row, ghu_row]`. This is algebraically
equivalent to the stored Dynare recurrence; omitting `ghu` or moving it to the
next period is a veto.

## Observable Map

| Operator loading | Dynare row | Source meaning |
| --- | --- | --- |
| `y` | `log_y` | Stationary log output before adding lagged integrated trend |
| `c` | `log_c` | Stationary log consumption before adding lagged integrated trend |
| `i` | `log_i` | Stationary log investment before adding lagged integrated trend |
| `nx` | `nx` | Net exports as a share of output, not a logged level |
| `g` | `g` | Trend growth used by the `G_(t-1)` reconstruction |

The Milestone 13 operator then applies the two-sided HP cycle at lambda 1600 to
the reconstructed level observables and leaves output growth unfiltered.

## Parameter And Shock Contract

- primary branch: `beta=0.98`;
- nominal `mu_g=log(1.0066)`, explicitly a transfer hypothesis rather than an
  uncontested specification-1 paper fact;
- `rho_z=0.95`, `rho_g=0.01`;
- shock order `[eps_z,eps_g]`;
- shock covariance `diag(0.0048^2,0.0281^2)`.

Alternative `mu_g` decision rules are not present in accepted `full_v3` and
must not be synthesized by reusing the nominal rule.

## Nonclaims

This map does not establish historical author-runtime identity, recover the
blocked delta-method standard errors, resolve specification-1 `mu_g`
provenance, reproduce GMM/data work, prove paper correctness, or certify the
complete printed Table 5 object.
