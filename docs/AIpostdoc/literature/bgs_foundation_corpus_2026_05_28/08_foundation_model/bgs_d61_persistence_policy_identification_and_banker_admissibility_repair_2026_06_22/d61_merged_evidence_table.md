# D61 Merged Evidence Table

Date: 2026-06-22

## Verdict

```text
D61_PARTIAL_RUNTIME_REPAIR_WITH_SOURCE_SUPPORTED_ACTIVE_PHI_Y_PASS
D61_REMAINING_FRONT_BLOCKERS_LEV_CBL_ZETA_W_AND_PAC_LOWER_BOUND
NOT_FINAL_BGS_CODE_OR_DOC
```

## Runtime Evidence

| node | variant | active row | source support | finite/PD | leading blocker |
| --- | --- | --- | --- | --- | --- |
| D61-A | `d61a_lev_sb_phiyfix` | `LEV` | banker, `phi_y` | FAIL | full `rho_w` row |
| D61-A | `d61a_lcbl_sb_phiyfix` | `lamb_cbl` | banker, `phi_y` | FAIL | full `rho_w` row |
| D61-A | `d61a_pac_sb_rirb2_phiyfix` | `pac` | banker, `rho_i`, `rootb2`, `phi_y` | FAIL | full `rho_w` row |
| D61-A | `d61a_phiy_active_sbri` | `phi_y` | banker, `rho_i` | FAIL | full `rho_w` row |
| D61-B | `d61b_lev_sb_phiy_rwfix` | `LEV` | D61-A plus `rho_w` | FAIL | full `rho_z` row |
| D61-B | `d61b_lcbl_sb_phiy_rwfix` | `lamb_cbl` | D61-A plus `rho_w` | FAIL | full `rho_z` row |
| D61-B | `d61b_pac_sb_rirb2_phiy_rwfix` | `pac` | D61-A plus `rho_w` | FAIL | full `pac` row at lower bound |
| D61-B | `d61b_phiy_active_sbri_rwfix` | `phi_y` | D61-A plus `rho_w` | FAIL | full `rho_z` row |
| D61-C | `d61c_lev_sb_phiy_rw_rzfix` | `LEV` | D61-B plus `rho_z` | FAIL | full `zeta_w` row |
| D61-C | `d61c_lcbl_sb_phiy_rw_rzfix` | `lamb_cbl` | D61-B plus `rho_z` | FAIL | full `zeta_w` row |
| D61-C | `d61c_phiy_active_sbri_rw_rzfix` | `phi_y` | banker, `rho_i`, `rho_w`, `rho_z` | PASS | no nonfinite Hessian rows |

## Interpretation

1. The inherited `phi_y ~= 0.001` freeze was not source-aligned and was a real
   obstacle. Under source `rho_i`, `rho_w`, `rho_z`, banker support, and source
   term-spread/leverage support, active `phi_y` passes the finite/PD
   mode/covariance gate.
2. `LEV` and `lamb_cbl` are not repaired by source `phi_y`, source `rho_w`, or
   joint source `rho_w/rho_z`. They migrate from persistence rows to a wage
   stickiness boundary (`zeta_w ~= 0.953`) under joint persistence support.
3. `pac` becomes a distinct blocker under source `rho_w`: it collapses to its
   lower bound (`pac ~= 0.1`) and produces a full `pac` Hessian row.
4. D61 therefore converted one front (`phi_y`) into a finite/PD candidate, but
   did not produce final BGS code.

## Key Artifacts

| role | path |
| --- | --- |
| D61 plan | `docs/plans/bgs_d61_persistence_policy_identification_and_banker_admissibility_repair_plan_2026_06_22.md` |
| D61 package | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d61_persistence_policy_identification_and_banker_admissibility_repair_2026_06_22/` |
| source `phi_y` node | `node_cards/d61_node_001_source_phi_y_policy_identification_repair.md` |
| source `rho_w` node | `node_cards/d61_node_002_source_rho_w_persistence_support.md` |
| joint `rho_z/rho_w` node | `node_cards/d61_node_003_source_rho_z_rho_w_joint_persistence_support.md` |
| consolidated margin table | `run/d61_front_mode_margin_diagnostic.tsv` |
| best D61 positive runtime artifact | `local_inputs/d61c_phiy_active_sbri_rw_rzfix.mod` |
| best D61 positive mode | `local_inputs/d61c_phiy_active_sbri_rw_rzfix/Output/d61c_phiy_active_sbri_rw_rzfix_mode.mat` |

## Nonclaims

```text
No final BGS model has been produced.
No full 54-parameter surface has passed.
No posterior validity or convergence is claimed.
No pydsge-Dynare equivalence is established.
No shock extraction or counterfactual readiness is established.
No QE/CBL headline claim follows from D61.
D61 is a phase close only, not overall project completion.
```
