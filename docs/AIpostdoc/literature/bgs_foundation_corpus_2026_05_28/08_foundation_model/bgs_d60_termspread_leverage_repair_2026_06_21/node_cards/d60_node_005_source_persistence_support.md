# D60 Node 005: Source-Persistence Support After Banker-SDF Diagnostics

Date: 2026-06-22

## Question

After source banker support is imposed, do the active `LEV` and `lamb_cbl`
surfaces fail only because the optimizer drives `rho_z` to the upper boundary,
or do they migrate to another blocker once `rho_z` is held at source?

## Evidence Trigger

D60-D found:

| variant | active row | result |
| --- | --- | --- |
| `d60d_lev_sb` | `LEV` | finite mode, nonfinite Hessian; full bad row `rho_z`; `rho_z ~= 0.999` |
| `d60d_lcbl_sb` | `lamb_cbl` | finite mode, nonfinite Hessian; full bad row `rho_z`; `rho_z ~= 0.999`, `lamb_cbl ~= 1.914` |

This justifies one narrow source-persistence support probe. It does not justify
an unbounded row-freeze cascade.

## Allowed Variants

| variant | change | purpose |
| --- | --- | --- |
| `d60e_lev_sbrz` | active `LEV`; fix source `mean_term_spread`, source `theta`, source `rho_z` | distinguish active-LEV repair from `rho_z` boundary covariance |
| `d60e_lcbl_sbrz` | active `lamb_cbl`; fix source `mean_term_spread`, source `LEV`, source `theta`, source `rho_z` | distinguish active-CBL repair from `rho_z` boundary covariance |

## Forbidden

```text
source YAML/data/model edits
unbounded row-freeze cascades
posterior/MCMC
shock extraction/counterfactuals
final BGS truth claims
claiming a row-supported finite/PD pass is the final model without final gates
```

## Stop Rule

If both D60-E variants fail or migrate to unrelated rows, close D60 with a
source-backed blocker classification. If a D60-E variant passes finite/PD, it
may become a diagnostic candidate only; final code/doc gates still remain open.
