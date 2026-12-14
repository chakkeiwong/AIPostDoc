# D60 Node 002: Hessian Full-Row/Column Localization

Date: 2026-06-21

## Question

Do D59G failures persist after freezing the parameter whose Hessian row/column is
nonfinite, while preserving the source-backed active blocked dimension?

## D59 Cheap Localization

| failed D59G variant | full bad row/column | interpretation |
| --- | --- | --- |
| active `LEV` | `rho_z` | active leverage pushes the optimizer to a near-unit productivity persistence boundary |
| active `phi_y` | `rho_i` | policy active restoration fails through investment-shock persistence curvature |
| active `pac` | `rho_i` | portfolio adjustment restoration also fails through investment-shock persistence curvature |
| active `theta` | `mean_term_spread` | banker-survival restoration is directly coupled to term-spread curvature |
| active `lamb_cbl` | `lamb_cbl` | CBL shadow-value parameter itself collapses to lower-bound curvature |

## Allowed Variants

| variant family | change | purpose |
| --- | --- | --- |
| active-LEV plus fixed `rho_z` | restore active `LEV`, freeze `rho_z` at D59F mode or source calibration | test covariance-row artifact before changing leverage equations |
| active-`phi_y` plus fixed `rho_i` | restore active `phi_y`, freeze `rho_i` at D59F mode or source calibration | test policy failure's bad row |
| active-`pac` plus fixed `rho_i` | restore active `pac`, freeze `rho_i` at D59F mode or source calibration | test portfolio failure's bad row |
| active-`theta` plus fixed `mean_term_spread` | restore active `theta`, freeze term spread at D59F passing mode | test banker survival with term-spread curvature removed |
| active-`lamb_cbl` boundary localization | source/fixed/lower-bound variants only | classify CBL self-row blocker |

## Forbidden

```text
source YAML/data/model edits
equation edits
unbounded posterior/MCMC
claiming a row-freeze pass is final BGS evidence
```

## Promotion Boundary

This node can classify Dynare covariance geometry and nominate the next
source-backed repair. It cannot certify posterior validity or final model
truth.

