# Senior PI Readout: D62

Date: 2026-06-22

D62 made a substantial repair, but not a final model.

The current best candidate is:

```text
local_inputs/d62i_phiy_lev_lcblsrc_zwsrc.mod
local_inputs/d62i_phiy_lev_lcblsrc_zwsrc/Output/d62i_phiy_lev_lcblsrc_zwsrc_mode.mat
```

This candidate passes finite/PD covariance with active `phi_y` and active
`LEV`, while keeping source-calibrated `zeta_w=0.7`, `lamb_cbl=2`, `pac=1`,
`theta=0.95`, `rho_i=0.5`, `rho_w=0.7`, and `rho_z=0.7`.

Remaining blockers are now narrow:

| blocker | status |
| --- | --- |
| active `lamb_cbl` | still fails at lower bound with full Hessian row |
| active `pac` | still fails at lower bound with full Hessian row |
| active `theta` | not safe to run until an admissible-support transformation is derived |
| final report/code gate | still needs bounded mechanics confirmation, mapping/nonclaim report, and possibly pydsge-Dynare non-certificate refresh |

Recommended next step: D63 final-candidate mechanics and report assembly for
the source-calibrated candidate, not another blind full-surface optimizer run.

