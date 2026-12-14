# D61 Node 001: Source `phi_y` Policy-Identification Repair

Date: 2026-06-22

## Question

Does the inherited diagnostic freeze `phi_y ~= 0.001` distort policy/output-gap
identification enough that persistence rows become covariance sinks?

## Source/Code Evidence

| witness | evidence |
| --- | --- |
| BGS YAML policy rule | line 139: `rn = rho*rn(-1) + (1-rho)*(phi_pi*Pi + phi_y*y_gap + phi_dy*(y_gap-y_gap(-1)) + phi_sprd*(rd-rk(+1))) + eps_r` |
| BGS YAML calibration | line 259: `phi_y : 0.125` |
| BGS YAML prior | line 330: `phi_y : [normal,0.125,0.05]` |
| D60 base bridge | line 93: `phi_y = 0.001000000055106728`, inherited diagnostic freeze |
| D61 margin diagnostic | `d59g_phiy_fail` crosses negative `OM_den`; D60 active `LEV/lamb_cbl` failures localize to `rho_z`, then `rho_i/rho_p/rho_w` after source `rho_z` support |

## Hypothesis

The near-zero `phi_y` freeze is not source-aligned. It can weaken the policy
rule's output-gap channel and let persistent shocks absorb identification that
should be shared with the policy rule. A source-backed delta is to restore
`phi_y=0.125` as a fixed source support before retesting active `LEV`,
`lamb_cbl`, and `pac`, and then test active `phi_y` under source banker and
`rho_i` support.

## Allowed Runtime Nodes

| variant | active row | fixed source support | rationale |
| --- | --- | --- | --- |
| `d61a_lev_sb_phiyfix` | `LEV` | `mean_term_spread`, `theta`, `phi_y` | tests whether source policy support removes the D60-D `rho_z` sink for active leverage |
| `d61a_lcbl_sb_phiyfix` | `lamb_cbl` | `mean_term_spread`, `LEV`, `theta`, `phi_y` | tests whether CBL amplification is still independent after source policy support |
| `d61a_pac_sb_rirb2_phiyfix` | `pac` | `mean_term_spread`, `LEV`, `theta`, `rho_i`, `rootb2`, `phi_y` | tests the known PAC persistence/root/singularity interaction with source policy support |
| `d61a_phiy_active_sbri` | `phi_y` | `mean_term_spread`, `LEV`, `theta`, `rho_i` | tests active source policy response without the old timeout-only D60 artifact |

## Vetoes

```text
No source YAML/data/model edits.
No posterior/MCMC.
No final BGS truth claim from a finite mode.
No further persistence row fixing unless a front note names source/code/data rationale.
```

## Nonclaim

This node only tests a source-backed policy-identification delta. It cannot
certify final model correctness, posterior validity, pydsge-Dynare equivalence,
or QE/CBL scientific claims.
