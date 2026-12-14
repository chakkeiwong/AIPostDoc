# D60 Phase Result

Date: 2026-06-22

## Verdict

```text
D60_PHASE_CLOSE_BLOCKED_WITH_USEFUL_SOURCE_BACKED_DIAGNOSIS_NOT_OVERALL_GOAL_COMPLETE
```

D60 did not produce final debugged BGS code or a final BGS report/doc. It did
produce a clearer source-backed diagnosis of why the D59 remaining dimensions
do not yet pass the Dynare mode/covariance gate.

## Main Findings

| finding | evidence | interpretation |
| --- | --- | --- |
| source calibration is not itself singular | `run/d60_termspread_chain_diagnostic.tsv`: source `OM_den ~= 0.03451`, `OM ~= 1.45`, `N_N/N_Y ~= 0.03409` | the basic source term-spread/leverage/banker chain is finite and economically interpretable |
| D59F pass was near-singular | D59F mode has `OM_den ~= 0.000109`, `OM ~= 457`, `NU_CBL ~= 1252`, `N_N/N_Y ~= 0.000567` | the earlier finite/PD bridge was sitting close to the banker SDF/new-bank-worth singularity frontier |
| row freezing is not a repair | D60-N02/N03 moved bad Hessian rows from `rho_z` to `mean_term_spread`, `rho_w`, `rootb2`, `rho_z`, and `trend` | blind row-freeze cascades are not legitimate |
| source banker support helps interpretability but not covariance | D60-D active `LEV`, `theta`, and `lamb_cbl` runs all produced finite modes but nonfinite Hessians | source support moves several modes away from the `OM_den` singularity, but the covariance gate still fails |
| active `theta` is still a survival-boundary blocker | `d60d_theta_sb`: `theta ~= 0.9853`, full bad Hessian row `theta`, `N_N/N_Y < 0`, `OM_den < 0` | active `theta` can push the banker block into negative new-bank-worth / negative SDF territory |
| active `LEV` and `lamb_cbl` under source banker support expose persistence-boundary geometry | `d60d_lev_sb` and `d60d_lcbl_sb` fail through full `rho_z` row with `rho_z ~= 0.999` | not solved by source term/leverage/banker support |
| source `rho_z` support does not repair the surface | `d60e_lev_sbrz` migrates to full `rho_i` row; `d60e_lcbl_sbrz` worsens to full `rho_i`, `rho_p`, and `rho_w` rows | D60-E hits stop rule: continuing by freezing more persistence rows would be an unbounded cascade |

## Runtime Summary

| variant | active restored row | fixed support | result |
| --- | --- | --- | --- |
| `d60d_lev_sb` | `LEV` | source `mean_term_spread`, source `theta` | finite mode; covariance fails; full row `rho_z`; `LEV ~= 1.979` |
| `d60d_theta_sb` | `theta` | source `mean_term_spread`, source `LEV` | finite mode; covariance fails; full row `theta`; `theta ~= 0.985`; `OM_den < 0` |
| `d60d_lcbl_sb` | `lamb_cbl` | source `mean_term_spread`, source `LEV`, source `theta` | finite mode; covariance fails; full row `rho_z`; `lamb_cbl ~= 1.914` |
| `d60e_lev_sbrz` | `LEV` | source banker support plus source `rho_z` | finite mode; covariance fails; row migrates to `rho_i`; `rho_i ~= 0.999` |
| `d60e_lcbl_sbrz` | `lamb_cbl` | source banker support plus source `rho_z` | finite mode; covariance fails worse; rows `rho_i`, `rho_p`, `rho_w`; all near upper boundary |

## Current Best Artifacts

| role | path |
| --- | --- |
| D60 plan | `docs/plans/bgs_d60_termspread_leverage_repair_plan_2026_06_21.md` |
| D60 package | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d60_termspread_leverage_repair_2026_06_21/` |
| chain diagnostic | `run/d60_termspread_chain_diagnostic.tsv` |
| best previous finite/PD base | `../bgs_d59_source_code_alignment_repair_2026_06_21/local_inputs/d59f_spreadgz_termsrc46_m4cov.mod` |
| D60 source-support variants | `local_inputs/d60d_*.mod`, `local_inputs/d60e_*.mod` |

## Remaining Blockers

| blocker | D60 status | next source-backed task |
| --- | --- | --- |
| `LEV` | finite modes, no finite/PD covariance; row migrated from `rho_z` to `rho_i` after source `rho_z` support | inspect policy/persistence/data-identification interaction for `rho_i`, `rho_z`, `rho_p`, `rho_w`; no more blind row freezes |
| `theta` | active survival row remains directly blocked; can create negative `N_N` and negative `OM_den` | derive and test a source-backed admissibility/reparameterization or bound discipline for banker survival / new-bank-worth positivity |
| `lamb_cbl` | near-source values possible, but covariance fails through persistence rows after source support | classify CBL as not independently solved; inspect CBL amplification with persistence-boundary geometry |
| `phi_y` | not fully repaired in D60; earlier D60/D59 clues point to `rho_i` row | include in D61 persistence/policy identification audit |
| `pac` | not fully repaired in D60; earlier D60 clues include `rho_i`, `rootb2`, and singularity-chain modes | include in D61 persistence/root/policy identification audit |

## Recommended D61

```text
BGS_D61_PERSISTENCE_POLICY_IDENTIFICATION_AND_BANKER_ADMISSIBILITY_REPAIR
```

D61 should not start with another row-freeze cascade. It should work backward
from final code/doc gates and inspect source/code/model equations for:

- persistence rows repeatedly hitting upper bounds: `rho_i`, `rho_z`,
  `rho_p`, `rho_w`;
- policy rule and observation/data mapping that may make persistence rows act
  as covariance sinks;
- banker admissibility conditions: positive `N_N`, positive `OM_den`, finite
  `OM`, finite `NU_CBL`;
- whether a source-backed transformed parameter, admissibility filter, or
  narrower candidate surface is legitimate before another Dynare runtime.

## Nonclaims

```text
No final BGS model has been produced.
No full 54-parameter surface has passed finite/PD covariance.
No posterior validity or convergence is claimed.
No pydsge-Dynare equivalence is established.
No shock extraction or counterfactual readiness is established.
No QE/CBL headline claim follows from D60.
D60 is a phase close only, not overall project completion.
```
