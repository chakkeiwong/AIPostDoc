# Branch Evidence Matrix

Date: 2026-06-18

Planning weights are not truth weights. They express which branch should lead the next bounded
report/debug path after D6 failed to prune the finite family.

## Branch-Level Matrix

| family | branch | planning status after D6 | source/code evidence | economic interpretation | branch-stress/dynamic evidence | retained uncertainty |
| --- | --- | --- | --- | --- | --- | --- |
| L64 | `L64-A_CODE_EULER_NEGATIVE_RD_LAG` | leading but not source-certified | Official/public YAML line 64 and L64A dependency propagation support negative lagged `rd(-1)` as coherent with deposit timing and adjacent rows. | Deposits raised in `t-1` repay at `t`; banker SDF at `t` can naturally inherit `rd(-1)`. | Branch-stress L64 probe changes the banker/rate block with opposite sign to L64-B; D6 does not distinguish A from B. | Printed C.75 positive-sign witness and C.75 layout/source-generation uncertainty remain live. |
| L64 | `L64-B_PRINTED_C75_POSITIVE_RD_LAG` | retained source-stress branch | Rendered/printed C.75 can be read with positive lagged deposit-rate contribution. | Economically less favored by the code/Euler timing reconstruction but still a real paper witness. | Some L64-B candidates have prior infinite-root caution, but D6 verifies rank condition and gives no veto. | Cannot be killed without stronger source erratum, TeX/source, or a discriminating model/economic test. |
| L64 | `L64-C_C75_IDENTITY_TIMING_HAZARD` | non-executable boundary | C.75 source layout/timing ambiguity remains unresolved. | Represents uncertainty about the precise identity/timing transformation, not a formula. | No `.mod` candidate exists or should be faked. | Must stay in final-report uncertainty until source equation is precise. |
| L68 | `L68-A_BANK_HELD_KB_BB` | source-static favored | C.25/C.77 source-static context favors new bankers entering with bank-held `kb,bb`. | Holder-specific assets matter because households, banks, and central bank/QE hold different stocks. | D3-D4 L68 probe lights capital/market-clearing rows; D6 cannot prune A/B. | YAML line 68 total `k,b` comparator remains a real implementation witness. |
| L68 | `L68-B_YAML_TOTAL_K_B` | retained comparator | Public/local YAML uses total `k,b` tokens in the line-68 witness. | Total-asset entry would ignore holder composition in the entrant asset base unless justified by aggregation convention. | Branch-stress L68 signature is small and localized; D6 gives no veto. | Keep until source/code convention or later debug evidence adjudicates it. |
| EQ8 | `EQ8-A_BGS_SOURCE_YAML_FACTOR` | BGS target favored | BGS source/YAML capital law includes the investment-shock factor; appears in sticky and flex rows. | Best matches the BGS target model's own capital-law normalization. | D3-D4 EQ8 probe lights investment/capital-law rows; D6 cannot prune A/B. | Must not be used to claim SW/Pfeifer is wrong globally. |
| EQ8 | `EQ8-B_SW_PFEIFER_NO_FACTOR` | retained predecessor executable comparator | SW/Pfeifer executable `.mod` witness omits the factor and explicitly warns about the equation-8 coefficient difference. | Important comparator because BGS borrows the SW macro backbone; predecessor code can expose normalization differences. | EQ8-B branch-stress signature is smaller in the prior artificial probe, but that is not a promotion criterion. | Keep as comparator for normalization and macro-backbone debugging. |
| CBL/OBC/QE | guards | unresolved common obligations | Candidate-delta contract adds flex block, helper rows, OBC constraint surface, observables, parafuncs, and measurement rows as common obligations. | These determine policy/measurement/runtime interpretation and cannot be inferred from Appendix C alone. | Guard probe lights CBL/QE/market-clearing rows; no OBC/ZLB method run has occurred. | Blocks final model, simulation, OBC/ZLB, empirical, and executable-readiness claims. |

## Candidate-Level Consequence

| candidate | combined planning class | branch reason | post-D6 decision |
| --- | --- | --- | --- |
| `cand_l64a_l68a_eq8a` | planning-leading | leading branch on all three finite dimensions | debug/report lead, not truth |
| `cand_l64a_l68a_eq8b` | high-rank retained | only EQ8 differs from lead | retain as SW/Pfeifer macro-normalization comparator |
| `cand_l64a_l68b_eq8a` | high-rank retained | only L68 differs from lead | retain as YAML total-asset comparator |
| `cand_l64b_l68a_eq8a` | high-rank retained | only L64 differs from lead | retain as printed C.75 source-stress comparator |
| `cand_l64a_l68b_eq8b` | retained comparator | L68 and EQ8 differ | retain for interaction risk |
| `cand_l64b_l68a_eq8b` | retained comparator | L64 and EQ8 differ | retain for interaction risk |
| `cand_l64b_l68b_eq8a` | retained comparator | L64 and L68 differ | retain for interaction risk |
| `cand_l64b_l68b_eq8b` | retained comparator | all three differ | retain as lowest-weight complete opposite corner |

