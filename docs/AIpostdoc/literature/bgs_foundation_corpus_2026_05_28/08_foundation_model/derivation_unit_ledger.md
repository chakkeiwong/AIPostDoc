# MS00E Derivation Unit Ledger

Target class: `equation_derivation_unit_anti_padding_review`

Verdict:

```text
PASS_STEP0_BASELINE_LEDGER_NOT_FULL_FOUNDATION_READINESS
```

The serious foundation target remains normally 100-200 displayed source-grounded equation/derivation units across foundation model, derivation notes, source equation inventory, alignment appendices, and technical appendices when the source corpus supports it. This Step 0 junior-PI experiment records 68 units. Count alone is not sufficient; each unit must have derivation value.

## Unit Ledger

| unit_id | source_id | source_equation_id_or_exact_location | display_location | derivation_role | notation_ids | derivation_status | code_alignment_id_or_no_code_reason | why_this_unit_is_needed | not_padding_verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DU-001 | `BGS_PRIMARY_PAPER` | lines 208-233 | `foundation_derivation_notes.md` Block H | extension_mapping | `BGS-SW-GK` | source_mapping_recorded | `ALIGN-001` | Establishes BGS is SW+GK composite, not first foundation. | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| DU-002 | `BGS_PRIMARY_PAPER` | Appendix C lines 2235-2240 | Block H | extension_mapping | `BGS-SW-GK` | source_mapping_recorded | `ALIGN-001` | Confirms Appendix C model composition. | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| DU-003 | `GK2013_IJCB_QE123` | eq. (1) | Block A | benchmark_primitive | `C,L,beta,h,chi,varphi` | derived_from_source | no direct GK code; static BGS extension only | Household preferences define SDF and labor tradeoff. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-004 | `GK2013_IJCB_QE123` | eq. (2) | Block A | constraint_or_budget_identity | `C,W,L,Pi,X,T,R,Dh` | derived_from_source | no direct GK code | Household budget anchors deposits and transfers. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-005 | `GK2013_IJCB_QE123` | eq. (3) | Block A | first_order_condition | `uC,W,L,chi,varphi` | derived_from_source | no direct GK code | Labor FOC maps wage to marginal utility/labor. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-006 | `GK2013_IJCB_QE123` | eq. (4) | Block A | first_order_condition | `Lambda,R` | derived_from_source | `ALIGN-007` via Fisher/rate block | Household Euler prices safe deposits. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-007 | `GK2013_IJCB_QE123` | eq. (5) | Block B | equilibrium_condition | `Rk,Z,Q,xi,delta` | derived_from_source | `ALIGN-004` | Private-security return drives bank net worth and spread. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-008 | `GK2013_IJCB_QE123` | eq. (6) | Block B | equilibrium_condition | `Rb,q,P` | derived_from_source | `ALIGN-006` | Long-bond return needed for QE bond channel. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-009 | `GK2013_IJCB_QE123` | eq. (7) | Block B | constraint_or_budget_identity | `Q,s,q,b,n,d` | derived_from_source | `ALIGN-002` | Bank balance sheet is the core stock identity. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-010 | `GK2013_IJCB_QE123` | eq. (8) | Block B | equilibrium_condition | `n,Rk,Q,s,Rb,q,b,R,d` | derived_from_source | `ALIGN-010` | Net worth propagation creates financial accelerator. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-011 | `GK2013_IJCB_QE123` | eq. (9) | Block C | benchmark_primitive | `V,Lambda,n,sigma` | summarized | `ALIGN-003` indirect | Banker objective justifies incentive constraint value. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-012 | `GK2013_IJCB_QE123` | eq. (10) | Block C | constraint_or_budget_identity | `V,theta,Delta,Q,s,q,b` | derived_from_source | `ALIGN-003` | Incentive constraint is the model's friction. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-013 | `GK2013_IJCB_QE123` | eq. (11) | Block C | transformation_or_normalization | `tildeLambda,Lambda,Omega` | derived_from_source | `ALIGN-009` | Bank SDF links household SDF and shadow net worth. | `NOT_PADDING_DERIVES_TRANSFORMATION` |
| DU-014 | `GK2013_IJCB_QE123` | eq. (12) | Block C | first_order_condition | `Rk,R,lambda,theta` | derived_from_source | `ALIGN-004` | Private-security excess return FOC. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-015 | `GK2013_IJCB_QE123` | eq. (13) | Block C | first_order_condition | `Rb,R,lambda,theta,Delta` | derived_from_source | `ALIGN-005` | Government-bond excess return FOC. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-016 | `GK2013_IJCB_QE123` | eqs. (12)-(13) | Block C | transformation_or_normalization | `Delta,Rk,Rb` | derived_from_source | `ALIGN-005` | Relative excess-return equation explains weaker bond-purchase effect. | `NOT_PADDING_DERIVES_TRANSFORMATION` |
| DU-017 | `GK2013_IJCB_QE123` | eq. (14) | Block D | constraint_or_budget_identity | `Q,S,Delta,q,B,phi,N` | derived_from_source | `ALIGN-003` | Binding leverage/portfolio limit. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-018 | `GK2013_IJCB_QE123` | eq. (15) | Block D | transformation_or_normalization | `phi,theta,Rk,R,Lambda` | derived_from_source | `ALIGN-003` | Defines leverage elasticity to franchise value. | `NOT_PADDING_DERIVES_TRANSFORMATION` |
| DU-019 | `GK2013_IJCB_QE123` | eq. (16) | Block D | transformation_or_normalization | `Omega,V,n,sigma` | summarized | `ALIGN-009` | Marginal value of net worth explains bank SDF. | `NOT_PADDING_DERIVES_TRANSFORMATION` |
| DU-020 | `GK2013_IJCB_QE123` | eq. (17) | Block D | equilibrium_condition | `Sp,Bp,N,phi` | derived_from_source | `ALIGN-003` | Aggregate bank constraint links net worth to asset demand. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-021 | `GK2013_IJCB_QE123` | eq. (18) | Block D | equilibrium_condition | `N,sigma,Rk,Rb,R,X` | derived_from_source | `ALIGN-010` | Aggregate net worth motion is crisis transmission. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-022 | `GK2013_IJCB_QE123` | eq. (19) | Block E | constraint_or_budget_identity | `Sg,Bg,Dg,Q,q` | derived_from_source | `ALIGN-012` | Central bank balance sheet for LSAPs. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-023 | `GK2013_IJCB_QE123` | eq. (20) | Block E | equilibrium_condition | `S,Sp,Sg` | derived_from_source | `ALIGN-012` | Private-security market clearing with central bank purchases. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-024 | `GK2013_IJCB_QE123` | eq. (20) | Block E | equilibrium_condition | `B,Bp,Bg` | derived_from_source | `ALIGN-012` | Bond market clearing with central bank purchases. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-025 | `GK2013_IJCB_QE123` | eq. (21) | Block E | equilibrium_condition | `Q,S,phi,N,Sg,Delta,q,Bg,B` | derived_from_source | `ALIGN-012` | Key QE equation: purchase effects under binding constraints. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-026 | `GK2013_IJCB_QE123` | eq. (22) | Block C/E | transformation_or_normalization | `Delta,excess returns` | derived_from_source | `ALIGN-005` | Maps private vs government bond QE potency. | `NOT_PADDING_DERIVES_TRANSFORMATION` |
| DU-027 | `GK2013_IJCB_QE123` | lines 841-873 | Block E | equilibrium_condition | `binding/slack constraint` | source_argument_recorded | no direct code | Distinguishes neutrality when constraint slack from effects when binding. | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| DU-028 | `GK2013_IJCB_QE123` | eq. (23) | Block F | first_order_condition | `Sh,Bh,kappa,Lambda,Rk,Rb,R` | derived_from_source | `ALIGN-013` | Household direct holdings with transaction costs map to BGS household portfolios. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-029 | `GK2013_IJCB_QE123` | eq. (24) | Block F | equilibrium_condition | `S,Sp,Sh,Sg,B,Bp,Bh,Bg` | derived_from_source | `ALIGN-012` | Full market-clearing extension with household holdings. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-030 | `GK2013_IJCB_QE123` | eq. (25) | Block F | constraint_or_budget_identity | `bank constraint with Sh,Bh` | summarized | `ALIGN-012` | Shows household participation modifies purchase effect. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-031 | `GK2013_IJCB_QE123` | eq. (29) | Block G | benchmark_primitive | `Y,A,K,L,alpha` | derived_from_source | `ALIGN-014` | Minimal production function. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-032 | `GK2013_IJCB_QE123` | eq. (30) | Block G | first_order_condition | `W,Pm,Y,L` | derived_from_source | `ALIGN-014` | Labor demand/wage relation. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-033 | `GK2013_IJCB_QE123` | eq. (31) | Block G | equilibrium_condition | `Z,Pm,Y,K` | derived_from_source | `ALIGN-004` | Gross profits per unit capital feed return on securities. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-034 | `GK2013_IJCB_QE123` | eq. (32) | Block G | equilibrium_condition | `K,I,xi,delta` | derived_from_source | `ALIGN-015` | Capital quality shock / accumulation. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-035 | `GK2013_IJCB_QE123` | eq. (33) | Block G | benchmark_primitive | `capital producer objective` | summarized | `ALIGN-016` | Investment adjustment cost primitive. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-036 | `GK2013_IJCB_QE123` | eq. (34) | Block G | first_order_condition | `Q,I,Lambda` | summarized | `ALIGN-016` | Q relation for investment goods. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-037 | `GK2013_IJCB_QE123` | eqs. (35)-(37) | Block G | benchmark_primitive | `Calvo,epsilon,P,Pstar` | summarized | `ALIGN-017` | Retail/price rigidity needed for monetary transmission. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-038 | `GK2013_IJCB_QE123` | eq. (38) | Block G | constraint_or_budget_identity | `G,Rb,B,T,intermediation costs` | summarized | `ALIGN-018` | Government budget with CB intermediation. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-039 | `GK2013_IJCB_QE123` | eq. (39) | Block G | policy_rule | `i,pi,Y,Ystar` | summarized | `ALIGN-019` | Taylor rule baseline before BGS ZLB operator. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-040 | `GK2013_IJCB_QE123` | eq. (40) | Block G | equilibrium_condition | `i,R,P` | summarized | `ALIGN-007` | Fisher relation maps nominal and real rates. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-041 | `GK2013_IJCB_QE123` | eq. (41) | Block G | policy_rule | `phi_s,phi_b,Sg,Bg` | summarized | `ALIGN-012` | LSAP fraction rule for crisis intervention. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-042 | `GK2013_IJCB_QE123` | eq. (42) | Block G | constraint_or_budget_identity | `Y,C,I,G,Phi` | summarized | `ALIGN-020` | Resource constraint. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-043 | `GK2013_IJCB_QE123` | eq. (43) | Block G | equilibrium_condition | `S,I,K` | summarized | `ALIGN-012` | Supply of private securities. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-044 | `GK2013_IJCB_QE123` | eq. (44) | Block G | equilibrium_condition | `B` | summarized | `ALIGN-012` | Fixed long-term government bond supply. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-045 | `GK2013_IJCB_QE123` | eq. (45) | Block G | equilibrium_condition | `labor market` | summarized | `ALIGN-014` | Labor market clearing. | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| DU-046 | `SW2007_ECBWP722` | eq. (1) lines 344-353 | Block H | extension_mapping | `Y,C,I,G,utilization` | mapped_not_derived_step0 | `ALIGN-020` | BGS uses SW-style resource constraint. | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| DU-047 | `SW2007_ECBWP722` | eq. (2) lines 374-420 | Block H | extension_mapping | `c,h,l,r,pi,riskpremium` | mapped_not_derived_step0 | `ALIGN-008` | BGS consumption Euler maps to SW. | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| DU-048 | `SW2007_ECBWP722` | eq. (3) lines 421-450 | Block H | extension_mapping | `i,q,investment shock` | mapped_not_derived_step0 | `ALIGN-016` | BGS investment equation maps to SW. | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| DU-049 | `SW2007_ECBWP722` | eq. (4) lines 451-464 | Block H | extension_mapping | `q,Rk,R` | mapped_not_derived_step0 | `ALIGN-004` | Capital value relation links to returns. | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| DU-050 | `SW2007_ECBWP722` | eqs. (5)-(8) lines 465-517 | Block H | extension_mapping | `Y,K,L,z,utilization,capital` | mapped_not_derived_step0 | `ALIGN-014`/`ALIGN-015` | Production/utilization/capital backbone. | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| DU-051 | `SW2007_ECBWP722` | eq. (10) lines 536-588 | Block H | extension_mapping | `Pi,markup,Calvo` | mapped_not_derived_step0 | `ALIGN-017` | Price Phillips curve maps to BGS. | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| DU-052 | `SW2007_ECBWP722` | eq. (13) lines 614-653 | Block H | extension_mapping | `wage Phillips` | mapped_not_derived_step0 | `ALIGN-021` | Wage block maps to BGS. | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| DU-053 | `SW2007_ECBWP722` | eq. (14) lines 654-681 | Block H | policy_rule | `Taylor rule` | mapped_not_derived_step0 | `ALIGN-019` | BGS notional rate extends SW Taylor rule. | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| DU-054 | `SW2007_ECBWP722` | eq. (15) lines 712-747 | Block H | measurement_or_observation_equation | `observables` | mapped_not_derived_step0 | `ALIGN-022` | BGS observables extend SW measurement logic. | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| DU-055 | `GK2011_JME_UNCONVENTIONAL_POLICY` | eqs. (5)-(15) | Block C/D | extension_mapping | `bank leverage` | mapped_not_derived_step0 | `ALIGN-003` | Confirms mechanism lineage for bank constraint. | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| DU-056 | `GK2011_JME_UNCONVENTIONAL_POLICY` | eqs. (19)-(20) | Block E | extension_mapping | `credit policy` | mapped_not_derived_step0 | `ALIGN-012` | Shows central bank intermediation ancestor. | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| DU-057 | `BGS_PRIMARY_PAPER` | C.22-C.38 lines 2671-2853 | Block H | code_alignment_witness | `BGS bank block` | mapped_not_derived_step0 | `ALIGN-003`-`ALIGN-010` | BGS extends GK bank block with liquidity and SW macro. | `NOT_PADDING_ALIGNS_CODE` |
| DU-058 | `BGS_PRIMARY_PAPER` | C.39-C.43 lines 2854-2924 | Block H | policy_rule | `ZLB,QE,liquidity` | mapped_not_derived_step0 | `ALIGN-019`/`ALIGN-012`/`ALIGN-023` | BGS policy extensions. | `NOT_PADDING_ALIGNS_CODE` |
| DU-059 | `BGS_PRIMARY_PAPER` | C.52-C.68 lines 2973-3152 | Block H | extension_mapping | `SW nonfinancial linearized block` | mapped_not_derived_step0 | `ALIGN-008`/`ALIGN-016`/`ALIGN-017`/`ALIGN-021` | Confirms SW block in BGS. | `NOT_PADDING_ALIGNS_CODE` |
| DU-060 | `BGS_PRIMARY_PAPER` | C.69-C.77 lines 3153-3228 | Block H | extension_mapping | `BGS financial linearized block` | mapped_not_derived_step0 | `ALIGN-003`-`ALIGN-010` | Confirms bank linearized block. | `NOT_PADDING_ALIGNS_CODE` |
| DU-061 | `BGS_PRIMARY_PAPER` | C.80 lines 3244-3247 | Block H | policy_rule | `r=max` | mapped_not_derived_step0 | `ALIGN-024` | ZLB OBC maps to YAML constraint. | `NOT_PADDING_ALIGNS_CODE` |
| DU-062 | `BGS_PRIMARY_PAPER` | C.82-C.85 lines 3260-3279 | Block H | measurement_or_observation_equation | `QE-to-GDP scaling` | mapped_not_derived_step0 | `ALIGN-012`/`ALIGN-022` | Needed for observables and QE alignment. | `NOT_PADDING_ALIGNS_CODE` |
| DU-063 | `BGS_PRIMARY_PAPER` | C.86-C.96 lines 3282-3317 | Block H | shock_process | `BGS shocks` | mapped_not_derived_step0 | `ALIGN-025` | Identifies BGS shock expansion beyond GK/SW. | `NOT_PADDING_ALIGNS_CODE` |
| DU-064 | `GI2015_OCCBIN` | M1/M2 lines 121-160 | method note | solution_method_condition | `M1,M2,OBC` | source_mapping_recorded | `ALIGN-026` no-run | OBC method comparator for ZLB. | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| DU-065 | `BOEHL_STROBEL_2020_ZLB` | eqs. (6)-(8), lines 459-487 | method note | solution_method_condition | `l,k,ZLB spell` | source_mapping_recorded | `ALIGN-027` no-run | BGS method lineage. | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| DU-066 | `BOEHL_STROBEL_2020_ZLB` | EnKF eq. (9), lines 488-515 | method note | estimation_or_likelihood_component | `EnKF` | source_mapping_recorded | `ALIGN-028` no-run | Likelihood/filtering method, not run. | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| DU-067 | `BOEHL_2021_OBC` | eqs. (1)-(21), lines 180-537 | method note | solution_method_condition | `closed-form OBC` | source_mapping_recorded | `ALIGN-027` no-run | pydsge/OBC computation lineage. | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| DU-068 | `BGS_PROJECTLIB_ESTIMATION_SCRIPT` | lines 40-56 | no-run alignment | estimation_or_likelihood_component | `MCMC,posterior,extract` | blocked_no_run | `ALIGN-029` no-run certificate | Explicitly identifies forbidden posterior/MCMC path. | `NOT_PADDING_ALIGNS_CODE` |

## Count And Readiness

| measure | value |
| --- | ---: |
| total units | 68 |
| units reconstructing GK2013 benchmark | 45 |
| units mapping SW/GK/BGS extensions | 18 |
| units mapping method/no-run alignment | 5 |
| units marked padding | 0 |

## Anti-Padding Verdict

```text
equation_count_padding_without_derivation_value: not_observed
foundation_model_not_derived: avoided_for_step0_baseline
benchmark_model_too_thin_for_downstream_work: partially_blocked_until_full_100_200_unit_foundation
```

The ledger is sufficient for a junior-PI review/proposal memo and first benchmark choice. It is not sufficient for final foundation-chapter readiness or thesis synthesis.

## MS06D Accepted Explanatory Delta Overlay

Date: 2026-05-31

This base derivation-unit ledger contains the original 68 Step 0 units. The accepted MS06D
explanatory delta adds 38 GK2013 mechanism/closure units:

```text
08_foundation_model/ms04_ms06_explanatory_delta_derivation_notes.md
```

Accepted delta review:

```text
09_reviews/explanatory_derivation_delta_review.md
09_reviews/explanatory_derivation_delta_round_01_accept.md
```

For the MS06G substrate-gate rerun, the accepted derivation-unit substrate is:

| component | units | status |
| --- | ---: | --- |
| base derivation-unit ledger | 68 | `MS06_ACCEPTED_LOCAL_PREREQUISITE_ONLY` |
| accepted MS06D GK2013 explanatory delta | 38 | `EXPLANATORY_DERIVATION_DELTA_ACCEPTED_AS_SUBSTRATE_ONLY` |
| candidate MS06G derivation-unit substrate | 106 | `READY_FOR_FOUNDATION_SUBSTRATE_BLOCK_GATE_RERUN` |

The delta units are `DU-069` through `DU-106`. They were accepted as substrate only, not thesis
progress, not foundation prose, not executable validation, and not product-capability acceptance.
