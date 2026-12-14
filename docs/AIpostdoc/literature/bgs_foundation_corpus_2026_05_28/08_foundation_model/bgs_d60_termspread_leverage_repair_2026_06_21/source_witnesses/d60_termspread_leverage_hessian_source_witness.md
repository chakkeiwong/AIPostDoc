# D60 Term-Spread / Leverage / Hessian Source Witness

Date: 2026-06-21

## Source Files

| source_id | path | role |
| --- | --- | --- |
| `SRC-YAML-BGS-RNK-EXO` | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/bgs_rnk_exo.yaml` | official BGS pydsge-style model witness |
| `D59F-MOD` | `../bgs_d59_source_code_alignment_repair_2026_06_21/local_inputs/d59f_spreadgz_termsrc46_m4cov.mod` | best D59 source-aligned finite/PD Dynare base |
| `D59G-LEV-MODE` | `../bgs_d59_source_code_alignment_repair_2026_06_21/local_inputs/d59g_lev_from_f46_m4cov/Output/d59g_lev_from_f46_m4cov_mode.mat` | D59 active-LEV failure artifact |
| `D59G-RHOG-MODE` | `../bgs_d59_source_code_alignment_repair_2026_06_21/local_inputs/d59g_rhog_from_f46_m4cov/Output/d59g_rhog_from_f46_m4cov_mode.mat` | D59 active-`rho_g` one-at-a-time pass |

The YAML is a source/code target witness, not an oracle. D60 uses it to define
small source-backed deltas, not to claim final BGS truth.

## Term-Spread And Leverage Chain

The source steady-state chain is:

| role | YAML/source anchor |
| --- | --- |
| long-bond real return | line 170: `RB : R + mean_term_spread/100` |
| capital return | line 171: `RK : RB + mean_spread/100` |
| consol price | line 186: `QB : r_c/(RB-mat)` |
| bank net worth | line 191: `N_Y : (KB_Y + QB*BB_Y)/LEV` |
| deposits | line 192: `D_Y : (KB_Y+QB*BB_Y)*(1-1/LEV)` |
| old banker net worth | line 193: `N_O : theta/gamma*(RK*KB_Y+RB*QB*BB_Y-R*D_Y)` |
| banker asset growth | line 196: `asset_growth : ((RK-R)*KB_Y+(RB-R)*QB*BB_Y+R*N_Y)/N_Y*gamma` |
| banker SDF | line 197: `OM : (1-theta)/(1-betabar*theta*asset_growth)` |
| dynamic leverage identity | line 114: `LEV*N_Y*(lev+n) = KB_Y*(q+kb) + QB*BB_Y*(qb+bb)` |

D59F implements this chain dynamically through `DYN_RB`, `DYN_QB`,
`DYN_N_Y`, `DYN_D_Y`, and the leverage identity.

## Relevant Calibration/Prior Rows

| parameter | source calibration | source prior | D59F/D59G fact |
| --- | --- | --- | --- |
| `mean_term_spread` | line 237: `0.1975` | line 372: `[gamma,0.5,0.1]` | D59F active mode `0.9503638092399921`; source-fixed variants fail finite/PD |
| `mean_spread` | line 236: `0.5739` | line 373: `[normal,0.5,0.1]` | D59F source-fixed pass |
| `LEV` | line 235: `2.00` | line 368: `[normal,3.0,1.]` | D59F fixed `3.603385469077697`; D59G active mode `1.9526280528055904`, finite mode but nonfinite Hessian |
| `rho_z` | line 266: `0.7` | line 338: `[beta,0.5,0.20]` | D59G active-LEV mode `0.9979720838680012`; Hessian full-row/column failure |
| `rho_i` | line 269: `0.5` | line 337: `[beta,0.5,0.20]` | D59G active-`phi_y` and active-`pac` failures have `rho_i` full-row/column failure |
| `theta` | line 227: `0.95` | line 369: `[beta,0.95,0.05]` | D59G active-`theta` mode pushes `mean_term_spread` to `1.4184380389999354`; Hessian row failure dominated by `mean_term_spread` |
| `lamb_cbl` | line 230: `2` | line 370: `[gamma,3.0,3.0]` | D59G active-`lamb_cbl` collapses to lower bound `0.10000006883168003`; Hessian row failure dominated by `lamb_cbl` |
| `pac` | line 244: `1` | line 367: `[gamma,2.0,4.0]` | D59G active-`pac` collapses near lower region `0.1588501711669361`; Hessian row failure dominated by `rho_i` |

## D60 Runtime Implications

1. Source `mean_term_spread=0.1975` cannot simply be forced and declared
   correct: D59 found finite modes but nonfinite Hessians under multiple
   companion starts.
2. Active `LEV` does not currently fail by making `LEV` itself nonfinite in the
   Hessian. The D59G artifact has a full `rho_z` row/column failure. D60 must
   therefore test whether a source/D59F-mode `rho_z` freeze repairs the active
   `LEV` surface before changing economic equations.
3. The `RB -> QB -> N_Y/D_Y -> leverage` chain remains economically central:
   active `LEV` pushes `mean_term_spread` from the D59F mode `0.9504` to
   `1.0597`, and source `mean_term_spread` remains blocked.
4. `phi_y` and `pac` have analogous full-row `rho_i` covariance failures.
   These are later D60-N02 variants after the LEV frontier.

## Nonclaims

No final BGS truth, posterior validity, convergence, pydsge-Dynare equivalence,
shock extraction readiness, counterfactual readiness, or QE/CBL headline claim
follows from this witness.

