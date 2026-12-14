# D61 Node 003: Joint Source `rho_z`/`rho_w` Persistence Support

Date: 2026-06-22

## Question

After source `rho_w` support, active `LEV`, active `lamb_cbl`, and active
`phi_y` migrate to a full `rho_z` Hessian row. Does joint source support for
`rho_w=0.7` and `rho_z=0.7` repair those fronts, or does it only move the
identification sink to another persistence row?

## Source/Code Evidence

| witness | evidence |
| --- | --- |
| BGS YAML technology process | line 123: `z = rho_z*z(-1) + e_z` |
| BGS YAML wage markup process | line 126: `eps_w = rho_w*eps_w(-1) + e_w - mu_w*e_w(-1)` |
| BGS YAML calibrations | lines 266 and 272: `rho_z=0.7`, `rho_w=0.7` |
| BGS YAML priors | lines 338 and 340: beta priors centered at `0.5` with `0.20` scale |
| D61-B runtime | `LEV`, `lamb_cbl`, and active `phi_y` all fail through full `rho_z` rows after `rho_w` is source-fixed |

## Hypothesis

The remaining LEV/CBL/policy surfaces are not blocked by their active rows
alone. They are using macro persistence rows as identification absorbers.
Joint source support for the two observed absorber rows is the last
D61-legitimate persistence test before the decision becomes a senior-PI support
choice rather than debugging.

## Allowed Runtime Nodes

| variant | active row | fixed source support |
| --- | --- | --- |
| `d61c_lev_sb_phiy_rw_rzfix` | `LEV` | `mean_term_spread`, `theta`, `phi_y`, `rho_w`, `rho_z` |
| `d61c_lcbl_sb_phiy_rw_rzfix` | `lamb_cbl` | `mean_term_spread`, `LEV`, `theta`, `phi_y`, `rho_w`, `rho_z` |
| `d61c_phiy_active_sbri_rw_rzfix` | `phi_y` | `mean_term_spread`, `LEV`, `theta`, `rho_i`, `rho_w`, `rho_z` |

## Stop Rule

If the failure migrates to another persistence row, D61 must stop further
runtime persistence fixing and classify the remaining issue as a support,
identification, or estimation-scope decision for the senior PI.

## Nonclaim

This is not a final support/default choice. It is a bounded diagnostic for
whether source persistence support repairs the current fronts.
