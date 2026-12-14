# D60 Node 003: Hessian Row-Migration Diagnostic

Date: 2026-06-21

## Question

When the first full nonfinite Hessian row/column is frozen, does the blocker
move to another economically interpretable row, and can a small joint-freeze
diagnostic distinguish covariance geometry from a deeper source-scale problem?

## Evidence Trigger

D60 Node 002 produced row migration instead of repair:

| variant | intended row freeze | result |
| --- | --- | --- |
| `d60b_levactive_rhozfmode_m4cov` | freeze `rho_z` at D59F mode | finite mode, nonfinite Hessian now dominated by `mean_term_spread` |
| `d60b_levactive_rhozsrc_m4cov` | freeze `rho_z` at source `0.7` | finite mode, nonfinite Hessian now dominated by `rho_w` |
| `d60b_pacactive_rhoisrc_m4cov` | freeze `rho_i` at source `0.5` | finite mode with `pac` near source `1.0`, nonfinite Hessian now dominated by `rootb2` |

This does not justify arbitrary freezing. It justifies a small second diagnostic
batch where each migrated row has source/prior grounding and the active blocked
dimension remains explicit.

## Allowed Variants

| variant family | change | purpose |
| --- | --- | --- |
| active `LEV` + fixed `rho_z` + fixed `mean_term_spread` | freeze `rho_z` at D59F mode and `mean_term_spread` at D59F mode | test whether the row-migrated D60 `LEV` failure is mainly term-spread curvature |
| active `LEV` + fixed `rho_z` + fixed `rho_w` | freeze `rho_z` at source and `rho_w` at source/prior calibration `0.7` | test whether source persistence rows remove the migrated `rho_w` blocker |
| active `pac` + fixed `rho_i` + fixed `rootb2` | freeze `rho_i` at source and `rootb2` at source calibration `0.55` | test whether active `pac` is repairable when the migrated bond-root row is held fixed |
| active `theta` + fixed term-spread with extended save route | rerun only if needed with a mode-save/covariance route | classify timeout-after-termination as artifact-save issue versus model issue |

## Forbidden

```text
source YAML/data/model edits
unbounded row-freeze cascades
posterior/MCMC
final BGS truth claims
claiming row-freeze pass as scientific correctness
```

## Stop Condition

Stop expanding this row-migration ladder if two successive joint-freeze variants
only migrate the nonfinite row to another unrelated persistence/root parameter.
That would classify the current bridge as a broad covariance-geometry blocker,
not a repaired BGS model.

