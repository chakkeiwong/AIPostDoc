# D61 Node 002: Source `rho_w` Persistence Support

Date: 2026-06-22

## Question

After source `phi_y` policy support, do the remaining active `LEV`,
`lamb_cbl`, `pac`, and `phi_y` blockers still fail if wage-persistence
`rho_w` is kept at the BGS source calibration?

## Trigger Evidence

| variant | source support | result |
| --- | --- | --- |
| `d61a_lev_sb_phiyfix` | source banker support plus source `phi_y` | finite mode; covariance fails through full `rho_w` Hessian row |
| `d61a_lcbl_sb_phiyfix` | source banker support plus source `phi_y` | finite mode; covariance fails through full `rho_w` Hessian row |
| `d61a_pac_sb_rirb2_phiyfix` | source banker, source `rho_i`, source `rootb2`, source `phi_y` | finite mode; covariance fails through full `rho_w` Hessian row |
| `d61a_phiy_active_sbri` | active `phi_y` under source banker plus source `rho_i` | finite mode; covariance fails through full `rho_w` Hessian row |

## Source/Code Evidence

| witness | evidence |
| --- | --- |
| BGS YAML shock equation | line 126: `eps_w = rho_w*eps_w(-1) + e_w - mu_w*e_w(-1)` |
| BGS YAML calibration | line 272: `rho_w : 0.7` |
| BGS YAML prior | line 340: `rho_w : [beta,0.5,0.20]` |
| Dynare bridge prior support | estimated row uses upper bound `0.999`, which permits a near-unit-root wage markup process |
| D61 Node 001 runtime | all four corrected policy-support variants push `rho_w` to `0.998999...` and fail covariance |

## Hypothesis

The current Dynare bridge lets wage markup persistence become a near-unit-root
absorber for residual identification. A package-local diagnostic that fixes
`rho_w=0.7` can test whether the remaining fronts are truly blocked by their
own active rows or by a shared wage-persistence boundary.

## Allowed Runtime Nodes

| variant | delta from D61-A |
| --- | --- |
| `d61b_lev_sb_phiy_rwfix` | add fixed source `rho_w=0.7` to `d61a_lev_sb_phiyfix` support |
| `d61b_lcbl_sb_phiy_rwfix` | add fixed source `rho_w=0.7` to `d61a_lcbl_sb_phiyfix` support |
| `d61b_pac_sb_rirb2_phiy_rwfix` | add fixed source `rho_w=0.7` to `d61a_pac_sb_rirb2_phiyfix` support |
| `d61b_phiy_active_sbri_rwfix` | add fixed source `rho_w=0.7` to `d61a_phiy_active_sbri` support |

## Guardrail

If failure migrates to another persistence row, D61 may inspect that row only
with explicit source/code/data rationale. This node does not authorize an
unbounded persistence-freeze cascade.

## Nonclaim

Fixing `rho_w` here is diagnostic source support. It is not a final estimation
default, posterior-validity claim, or proof of the BGS model.
