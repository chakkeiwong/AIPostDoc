# D62 Merged Evidence Table

Date: 2026-06-22

## Verdict

```text
D62_SOURCE_CALIBRATED_PHI_Y_LEV_PARTIAL_CANDIDATE_PASS
D62_ACTIVE_LAMB_CBL_AND_ACTIVE_PAC_REMAIN_LOWER_BOUND_BLOCKED
NOT_FINAL_BGS_CODE_OR_DOC
```

## Runtime Evidence

| node | variant | active row(s) | source support | finite/PD | leading blocker |
| --- | --- | --- | --- | --- | --- |
| D62-W | `d62w_lev_zwsrc` | `LEV` | source `zeta_w`, source persistence, source PAC/theta, inherited low `lamb_cbl` | PASS | none |
| D62-W | `d62w_lev_lcblsrc_zwsrc` | `LEV` | source `zeta_w=0.7`, `lamb_cbl=2`, `pac=1`, `theta=0.95`, `rho_w=0.7`, `rho_z=0.7`, `phi_y=0.125` | PASS | none |
| D62-W | `d62w_lcbl_zwsrc` | `lamb_cbl` | source wage/persistence/LEV/PAC/theta | FAIL | full `lamb_cbl` row at lower bound |
| D62-W | `d62w_joint_lev_lcbl_zwsrc` | `LEV`, `lamb_cbl` | source wage/persistence/PAC/theta | FAIL | full `lamb_cbl` row at lower bound |
| D62-P | `d62p_pac_active_source_stress` | `pac` | source wage/persistence/LEV/lamb_cbl/theta | FAIL | full `pac` row at lower bound |
| D62-I | `d62i_phiy_lcblsrc_zwsrc` | `phi_y` | source wage/persistence/LEV/lamb_cbl/PAC/theta | PASS | none |
| D62-I | `d62i_phiy_lev_lcblsrc_zwsrc` | `phi_y`, `LEV` | source wage/persistence/lamb_cbl/PAC/theta | PASS | none |

## Key Mode Values

| variant | finite/PD | `phi_y` | `LEV` | `lamb_cbl` | `pac` | row blocker |
| --- | --- | --- | --- | --- | --- | --- |
| `d62w_lev_lcblsrc_zwsrc` | PASS | fixed source | `1.3085319757891125` | fixed source `2` | fixed source `1` | none |
| `d62i_phiy_lcblsrc_zwsrc` | PASS | `0.027377572391259927` | fixed source `2` | fixed source `2` | fixed source `1` | none |
| `d62i_phiy_lev_lcblsrc_zwsrc` | PASS | `0.017880989391151434` | `1.2985157165401524` | fixed source `2` | fixed source `1` | none |
| `d62w_lcbl_zwsrc` | FAIL | fixed source | fixed source `2` | `0.1000000583893681` | fixed source `1` | `lamb_cbl` |
| `d62w_joint_lev_lcbl_zwsrc` | FAIL | fixed source | `1.3167733291551744` | `0.1000014280260934` | fixed source `1` | `lamb_cbl` |
| `d62p_pac_active_source_stress` | FAIL | fixed source | fixed source `2` | fixed source `2` | `0.10000002524906011` | `pac` |

## Interpretation

1. Source-calibrated wage-stickiness support repairs the D61 active-`LEV`
   failure. This remains true after replacing the inherited low-CBL ablation
   with source `lamb_cbl=2`.
2. D61's active-`phi_y` repair also survives source `zeta_w=0.7` and source
   `lamb_cbl=2`.
3. Active `phi_y` and active `LEV` coexist on one source-calibrated surface in
   `d62i_phiy_lev_lcblsrc_zwsrc`.
4. Active `lamb_cbl` remains blocked: it collapses to the lower bound and gives
   a full `lamb_cbl` Hessian row.
5. Active `pac` remains blocked: it collapses to the lower bound and gives a
   full `pac` Hessian row even after source wage/persistence support.

## Current Best D62 Artifact

```text
local_inputs/d62i_phiy_lev_lcblsrc_zwsrc.mod
local_inputs/d62i_phiy_lev_lcblsrc_zwsrc/Output/d62i_phiy_lev_lcblsrc_zwsrc_mode.mat
```

This is a source-calibrated partial candidate surface with active `phi_y` and
active `LEV`. It is not final BGS code because active `lamb_cbl`, active `pac`,
active `theta`, posterior validity, pydsge-Dynare equivalence, shock extraction,
counterfactual readiness, and a final report remain unfinished.

