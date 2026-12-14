# BGS Source Equation Inventory

Date: 2026-05-30
Micro-step: `MS04 source equation inventory`
Corpus: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/`

## Authority Boundary

```text
Certification scope: MS04 local prerequisite only.
Blocked downstream targets: literature-review prose, foundation prose, model reconstruction,
thesis synthesis, Snapshot authorization, benchmark-completion claims, product-capability claims.
Required next frontier: continue within MS01-MS06 substrate block.
```

This inventory records source equations and technical claims already accepted in the Step 0
derivation-unit ledger. It is not a literature review, not foundation prose, not full foundation
readiness, and not the complete serious-DSGE 100-200 unit foundation package. It supports MS05
notation and MS06 derivation obligations.

## Metadata

| Field | Value |
| --- | --- |
| Project | AI-PostDoc BGS foundation substrate |
| Foundation package path | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/` |
| Date | 2026-05-30 |
| Primary foundation id | `PF-BGS-001` |
| Review artifact | `09_reviews/ms04_source_equation_inventory_gate.md` |
| Review target | `bgs_step0_ms04_source_equation_inventory_review` |
| Prior local prerequisites | `MS01_ACCEPTED_LOCAL_PREREQUISITE_ONLY`; `MS02_ACCEPTED_LOCAL_PREREQUISITE_ONLY`; `MS03_ACCEPTED_LOCAL_PREREQUISITE_ONLY` |
| Source basis | `08_foundation_model/derivation_unit_ledger.md` |
| Unit count inventoried here | 68 |
| Serious foundation target status | `not_full_100_200_unit_foundation_package` |

## Equation Inventory

| source_equation_id | source_id | primary_foundation_id | exact_source_location | source_expression_or_claim | project_notation_expression | required_for_foundation | notation_ids | derivation_obligation_id | code_alignment_id_or_certificate | extension_gap_id_if_any |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `SEQ-BGS-001` | `SRC-BGS-004` | `PF-BGS-001` | BGS lines 208-233 | BGS combines SW and GK. | BGS is target extension, not primary foundation. | yes | `BGS-SW-GK` | `DER-DU-001` | `ALIGN-001` | `EXT-BGS-001` |
| `SEQ-BGS-002` | `SRC-BGS-004` | `PF-BGS-001` | BGS Appendix C lines 2235-2240 | Appendix C model composition. | BGS Appendix C maps SW/GK blocks. | yes | `BGS-SW-GK` | `DER-DU-002` | `ALIGN-001` | `EXT-BGS-001` |
| `SEQ-GK2013-001` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (1) | Household utility. | `U_t` over habit consumption and labor. | yes | `C,L,beta,h,chi,varphi` | `DER-DU-003` | `NO_DIRECT_GK2013_CODE_LOCAL_BGS_STATIC_ALIGNMENT_ONLY` | none |
| `SEQ-GK2013-002` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (2) | Household budget constraint. | `C_t = W_tL_t + Pi_t - X_t + T_t + R_tD^h_{t-1}-D^h_t`. | yes | `C,W,L,Pi,X,T,R,Dh` | `DER-DU-004` | `NO_DIRECT_GK2013_CODE_LOCAL_BGS_STATIC_ALIGNMENT_ONLY` | none |
| `SEQ-GK2013-003` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (3) | Labor first-order condition. | `u_C W = chi L^varphi`. | yes | `uC,W,L,chi,varphi` | `DER-DU-005` | `NO_DIRECT_GK2013_CODE_LOCAL_BGS_STATIC_ALIGNMENT_ONLY` | none |
| `SEQ-GK2013-004` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (4) | Saving Euler / household SDF. | `E_t Lambda_{t,t+1}R_{t+1}=1`. | yes | `Lambda,R` | `DER-DU-006` | `ALIGN-007` | none |
| `SEQ-GK2013-005` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (5) | Private-security return. | `R^k_{t+1}` from payoff over `Q_t`. | yes | `Rk,Z,Q,xi,delta` | `DER-DU-007` | `ALIGN-004` | none |
| `SEQ-GK2013-006` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (6) | Long-bond return. | `R^b_{t+1}` from coupon/price relation. | yes | `Rb,q,P` | `DER-DU-008` | `ALIGN-006` | none |
| `SEQ-GK2013-007` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (7) | Bank balance sheet. | `Q_ts_t+q_tb_t=n_t+d_t`. | yes | `Q,s,q,b,n,d` | `DER-DU-009` | `ALIGN-002` | none |
| `SEQ-GK2013-008` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (8) | Bank net worth law. | Net worth from risky asset returns minus deposit repayment. | yes | `n,Rk,Q,s,Rb,q,b,R,d` | `DER-DU-010` | `ALIGN-010` | none |
| `SEQ-GK2013-009` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (9) | Banker objective. | Continuation value of banker net worth. | yes | `V,Lambda,n,sigma` | `DER-DU-011` | `ALIGN-003` | none |
| `SEQ-GK2013-010` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (10) | Incentive constraint. | `V_t >= theta Q_ts_t + Delta theta q_tb_t`. | yes | `V,theta,Delta,Q,s,q,b` | `DER-DU-012` | `ALIGN-003` | none |
| `SEQ-GK2013-011` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (11) | Augmented bank discount factor. | `tilde Lambda = Lambda Omega`. | yes | `tildeLambda,Lambda,Omega` | `DER-DU-013` | `ALIGN-009` | none |
| `SEQ-GK2013-012` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (12) | Private-security excess-return FOC. | Expected excess return tied to incentive multiplier. | yes | `Rk,R,lambda,theta` | `DER-DU-014` | `ALIGN-004` | none |
| `SEQ-GK2013-013` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (13) | Government-bond excess-return FOC. | Bond excess return scaled by `Delta`. | yes | `Rb,R,lambda,theta,Delta` | `DER-DU-015` | `ALIGN-005` | none |
| `SEQ-GK2013-014` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eqs. (12)-(13) | Relative excess-return relation. | Bond excess return equals `Delta` times private-security excess return. | yes | `Delta,Rk,Rb` | `DER-DU-016` | `ALIGN-005` | none |
| `SEQ-GK2013-015` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (14) | Binding leverage/portfolio restriction. | `Q_tS_t + Delta q_tB_t = phi_tN_t`. | yes | `Q,S,Delta,q,B,phi,N` | `DER-DU-017` | `ALIGN-003` | none |
| `SEQ-GK2013-016` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (15) | Leverage elasticity / `phi_t`. | `phi_t` as function of discount factor, return, and spread. | yes | `phi,theta,Rk,R,Lambda` | `DER-DU-018` | `ALIGN-003` | none |
| `SEQ-GK2013-017` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (16) | Marginal value of net worth. | `Omega` from banker value. | yes | `Omega,V,n,sigma` | `DER-DU-019` | `ALIGN-009` | none |
| `SEQ-GK2013-018` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (17) | Aggregate bank constraint. | `Q_tS^p_t + Delta q_tB^p_t <= phi_tN_t`. | yes | `Sp,Bp,N,phi` | `DER-DU-020` | `ALIGN-003` | none |
| `SEQ-GK2013-019` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (18) | Aggregate net worth motion. | `N_t` evolves with spreads, survival, and transfers. | yes | `N,sigma,Rk,Rb,R,X` | `DER-DU-021` | `ALIGN-010` | none |
| `SEQ-GK2013-020` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (19) | Central-bank balance sheet. | `Q_tS^g_t+q_tB^g_t=D^g_t`. | yes | `Sg,Bg,Dg,Q,q` | `DER-DU-022` | `ALIGN-012` | none |
| `SEQ-GK2013-021` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (20), securities | Private-security market clearing. | `S_t=S^p_t+S^g_t`. | yes | `S,Sp,Sg` | `DER-DU-023` | `ALIGN-012` | none |
| `SEQ-GK2013-022` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (20), bonds | Bond market clearing. | `B_t=B^p_t+B^g_t`. | yes | `B,Bp,Bg` | `DER-DU-024` | `ALIGN-012` | none |
| `SEQ-GK2013-023` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (21) | QE purchase effect under binding constraint. | `Q_tS_t <= phi_tN_t + Q_tS^g_t + Delta(q_tB^g_t-q_tB_t)`. | yes | `Q,S,phi,N,Sg,Delta,q,Bg,B` | `DER-DU-025` | `ALIGN-012` | none |
| `SEQ-GK2013-024` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (22) | Private vs government-bond QE potency. | Relative excess-return relation for LSAP asset type. | yes | `Delta,excess_returns` | `DER-DU-026` | `ALIGN-005` | none |
| `SEQ-GK2013-025` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 lines 841-873 | LSAP neutrality if bank constraint slack. | Purchases matter when constraint binds. | yes | `binding,slack,constraint` | `DER-DU-027` | `NO_DIRECT_GK2013_CODE_LOCAL_BGS_STATIC_ALIGNMENT_ONLY` | none |
| `SEQ-GK2013-026` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (23) | Household direct security holdings FOCs. | `S^h_t`, `B^h_t` depend on excess returns and adjustment costs. | yes | `Sh,Bh,kappa,Lambda,Rk,Rb,R` | `DER-DU-028` | `ALIGN-013` | none |
| `SEQ-GK2013-027` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (24) | Total market clearing with household holdings. | `S=S^p+S^h+S^g`; `B=B^p+B^h+B^g`. | yes | `S,Sp,Sh,Sg,B,Bp,Bh,Bg` | `DER-DU-029` | `ALIGN-012` | none |
| `SEQ-GK2013-028` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (25) | Bank constraint with household holdings. | Household holdings modify purchase effects. | yes | `bank_constraint,Sh,Bh` | `DER-DU-030` | `ALIGN-012` | none |
| `SEQ-GK2013-029` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (29) | Production function. | `Y_t=A_tK_t^alpha L_t^(1-alpha)`. | yes | `Y,A,K,L,alpha` | `DER-DU-031` | `ALIGN-014` | none |
| `SEQ-GK2013-030` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (30) | Labor demand. | Wage relation from marginal product of labor. | yes | `W,Pm,Y,L` | `DER-DU-032` | `ALIGN-014` | none |
| `SEQ-GK2013-031` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (31) | Capital payoff / profits. | `Z_t` feeds private-security return. | yes | `Z,Pm,Y,K` | `DER-DU-033` | `ALIGN-004` | none |
| `SEQ-GK2013-032` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (32) | Capital accumulation / quality shock. | `K_{t+1}=xi_{t+1}[I_t+(1-delta)K_t]`. | yes | `K,I,xi,delta` | `DER-DU-034` | `ALIGN-015` | none |
| `SEQ-GK2013-033` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (33) | Capital producer objective. | Investment adjustment-cost primitive. | yes | `capital_producer_objective` | `DER-DU-035` | `ALIGN-016` | none |
| `SEQ-GK2013-034` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (34) | Investment / Tobin's Q FOC. | `Q_t` relation for investment goods. | yes | `Q,I,Lambda` | `DER-DU-036` | `ALIGN-016` | none |
| `SEQ-GK2013-035` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eqs. (35)-(37) | Calvo retail price rigidity. | Retail/price rigidity equations. | yes | `Calvo,epsilon,P,Pstar` | `DER-DU-037` | `ALIGN-017` | none |
| `SEQ-GK2013-036` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (38) | Government budget. | Budget with debt and intermediation costs. | yes | `G,Rb,B,T,costs` | `DER-DU-038` | `ALIGN-018` | none |
| `SEQ-GK2013-037` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (39) | Taylor rule. | Policy rate responds to inflation/output. | yes | `i,pi,Y,Ystar` | `DER-DU-039` | `ALIGN-019` | none |
| `SEQ-GK2013-038` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (40) | Fisher relation. | Nominal and real rate relation. | yes | `i,R,P` | `DER-DU-040` | `ALIGN-007` | none |
| `SEQ-GK2013-039` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (41) | LSAP fraction rule. | Crisis intervention shares `phi_s`, `phi_b`. | yes | `phi_s,phi_b,Sg,Bg` | `DER-DU-041` | `ALIGN-012` | none |
| `SEQ-GK2013-040` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (42) | Resource constraint. | `Y=C+I+G+Phi`. | yes | `Y,C,I,G,Phi` | `DER-DU-042` | `ALIGN-020` | none |
| `SEQ-GK2013-041` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (43) | Private-security supply. | Private securities tied to investment/capital. | yes | `S,I,K` | `DER-DU-043` | `ALIGN-012` | none |
| `SEQ-GK2013-042` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (44) | Fixed long-term government bond supply. | `B` supply condition. | yes | `B` | `DER-DU-044` | `ALIGN-012` | none |
| `SEQ-GK2013-043` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (45) | Labor market clearing. | Labor market equilibrium. | yes | `labor_market` | `DER-DU-045` | `ALIGN-014` | none |
| `SEQ-SW2007-001` | `SRC-BGS-002` | `PF-BGS-001` | SW2007 eq. (1), lines 344-353 | Resource constraint. | BGS/SW macro resource mapping. | yes | `Y,C,I,G,utilization` | `DER-DU-046` | `ALIGN-020` | `EXT-SW-001` |
| `SEQ-SW2007-002` | `SRC-BGS-002` | `PF-BGS-001` | SW2007 eq. (2), lines 374-420 | Consumption Euler. | SW consumption dynamics map to BGS. | yes | `c,h,l,r,pi,riskpremium` | `DER-DU-047` | `ALIGN-008` | `EXT-SW-001` |
| `SEQ-SW2007-003` | `SRC-BGS-002` | `PF-BGS-001` | SW2007 eq. (3), lines 421-450 | Investment equation. | Investment adjustment dynamics. | yes | `i,q,investment_shock` | `DER-DU-048` | `ALIGN-016` | `EXT-SW-001` |
| `SEQ-SW2007-004` | `SRC-BGS-002` | `PF-BGS-001` | SW2007 eq. (4), lines 451-464 | Capital value relation. | `q`, returns, and capital valuation. | yes | `q,Rk,R` | `DER-DU-049` | `ALIGN-004` | `EXT-SW-001` |
| `SEQ-SW2007-005` | `SRC-BGS-002` | `PF-BGS-001` | SW2007 eqs. (5)-(8), lines 465-517 | Production, utilization, capital. | SW/BGS production backbone. | yes | `Y,K,L,z,utilization,capital` | `DER-DU-050` | `ALIGN-014,ALIGN-015` | `EXT-SW-001` |
| `SEQ-SW2007-006` | `SRC-BGS-002` | `PF-BGS-001` | SW2007 eq. (10), lines 536-588 | Price Phillips curve. | SW/BGS price-setting block. | yes | `Pi,markup,Calvo` | `DER-DU-051` | `ALIGN-017` | `EXT-SW-001` |
| `SEQ-SW2007-007` | `SRC-BGS-002` | `PF-BGS-001` | SW2007 eq. (13), lines 614-653 | Wage Phillips curve. | SW/BGS wage block. | yes | `wage_Phillips` | `DER-DU-052` | `ALIGN-021` | `EXT-SW-001` |
| `SEQ-SW2007-008` | `SRC-BGS-002` | `PF-BGS-001` | SW2007 eq. (14), lines 654-681 | Monetary policy rule. | SW Taylor rule extended by BGS. | yes | `Taylor_rule` | `DER-DU-053` | `ALIGN-019` | `EXT-SW-001` |
| `SEQ-SW2007-009` | `SRC-BGS-002` | `PF-BGS-001` | SW2007 eq. (15), lines 712-747 | Measurement equations. | Observables/measurement mapping. | yes | `observables` | `DER-DU-054` | `ALIGN-022` | `EXT-SW-001` |
| `SEQ-GK2011-001` | `SRC-BGS-003` | `PF-BGS-001` | GK2011 eqs. (5)-(15) | Bank leverage lineage. | GK2011 bank constraint ancestor. | yes | `bank_leverage` | `DER-DU-055` | `ALIGN-003` | `EXT-GK2011-001` |
| `SEQ-GK2011-002` | `SRC-BGS-003` | `PF-BGS-001` | GK2011 eqs. (19)-(20) | Credit policy. | Central bank intermediation ancestor. | yes | `credit_policy` | `DER-DU-056` | `ALIGN-012` | `EXT-GK2011-001` |
| `SEQ-BGS-003` | `SRC-BGS-004` | `PF-BGS-001` | BGS C.22-C.38, lines 2671-2853 | BGS bank block. | BGS extension of GK bank mechanism. | yes | `BGS_bank_block` | `DER-DU-057` | `ALIGN-003-ALIGN-010` | `EXT-BGS-001` |
| `SEQ-BGS-004` | `SRC-BGS-004` | `PF-BGS-001` | BGS C.39-C.43, lines 2854-2924 | BGS policy/ZLB/QE/liquidity block. | BGS policy extensions. | yes | `ZLB,QE,liquidity` | `DER-DU-058` | `ALIGN-019,ALIGN-012,ALIGN-023` | `EXT-BGS-001` |
| `SEQ-BGS-005` | `SRC-BGS-004` | `PF-BGS-001` | BGS C.52-C.68, lines 2973-3152 | BGS nonfinancial linearized block. | SW block in BGS. | yes | `SW_nonfinancial_block` | `DER-DU-059` | `ALIGN-008,ALIGN-016,ALIGN-017,ALIGN-021` | `EXT-BGS-001` |
| `SEQ-BGS-006` | `SRC-BGS-004` | `PF-BGS-001` | BGS C.69-C.77, lines 3153-3228 | BGS financial linearized block. | BGS bank linearized block. | yes | `BGS_financial_block` | `DER-DU-060` | `ALIGN-003-ALIGN-010` | `EXT-BGS-001` |
| `SEQ-BGS-007` | `SRC-BGS-004` | `PF-BGS-001` | BGS C.80, lines 3244-3247 | ZLB max operator. | `r=max` / constrained rate mapping. | yes | `r=max` | `DER-DU-061` | `ALIGN-024` | `EXT-BGS-001` |
| `SEQ-BGS-008` | `SRC-BGS-004` | `PF-BGS-001` | BGS C.82-C.85, lines 3260-3279 | QE-to-GDP scaling / observables. | BGS QE observable scaling. | yes | `QE_observables` | `DER-DU-062` | `ALIGN-012,ALIGN-022` | `EXT-BGS-001` |
| `SEQ-BGS-009` | `SRC-BGS-004` | `PF-BGS-001` | BGS C.86-C.96, lines 3282-3317 | BGS shock processes. | Eleven-ish BGS shocks and policy processes. | yes | `BGS_shocks` | `DER-DU-063` | `ALIGN-025` | `EXT-BGS-001` |
| `SEQ-GI2015-001` | `SRC-BGS-005` | `PF-BGS-001` | GI2015 M1/M2 lines 121-160 | OBC piecewise systems. | Method comparator for ZLB/OBC. | no | `M1,M2,OBC` | `DER-DU-064` | `ALIGN-026` | `EXT-GI2015-001` |
| `SEQ-BS2020-001` | `SRC-BGS-006` | `PF-BGS-001` | Boehl-Strobel 2020 eqs. (6)-(8), lines 459-487 | Closed-form ZLB spell representation. | BGS method lineage. | no | `l,k,ZLB_spell` | `DER-DU-065` | `ALIGN-027` | `EXT-BS2020-001` |
| `SEQ-BS2020-002` | `SRC-BGS-006` | `PF-BGS-001` | Boehl-Strobel 2020 EnKF eq. (9), lines 488-515 | EnKF update. | BGS likelihood/filter method. | no | `EnKF` | `DER-DU-066` | `ALIGN-028` | `EXT-BS2020-001` |
| `SEQ-BOEHL2021-001` | `SRC-BGS-007` | `PF-BGS-001` | Boehl 2021 eqs. (1)-(21), lines 180-537 | Closed-form OBC computation. | pydsge/OBC method lineage. | no | `closed_form_OBC` | `DER-DU-067` | `ALIGN-027` | `EXT-BOEHL2021-001` |
| `SEQ-CODE-001` | `CODE-BGS-003` | `PF-BGS-001` | BGS estimation script lines 40-56 | Posterior/MCMC/extraction path. | Forbidden run path witness. | no | `MCMC,posterior,extract` | `DER-DU-068` | `ALIGN-029` | `NO_RUN_BGS_MS02_2026_05_30` |

## Displayed Equation Permission

No displayed equation may enter `foundation_chapters.tex`, thesis foundation prose, literature
review prose, or Snapshot prose unless its `source_equation_id` exists here and later passes
notation and derivation linkage through MS05/MS06 and the substrate block gate.

Simplified or stripped-down equations must be recorded as transformations of a specific
`source_equation_id`; the linked derivation row must explain what was dropped.

## Minimum Floors

| floor | measured_value | pass_fail | evidence |
| --- | ---: | --- | --- |
| core primary-source equations inventoried for Step 0 GK2013 benchmark | 43 GK2013 rows plus BGS composition rows | PASS_FOR_MS04_LOCAL | `SEQ-GK2013-001` through `SEQ-GK2013-043`; `SEQ-BGS-001` and `SEQ-BGS-002`. |
| displayed-equation candidates with `source_equation_id` = 100% | 68/68 | PASS_FOR_CURRENT_LEDGER | Every current DU row has a corresponding `SEQ-*` row. |
| broad claims without exact source location = 0 | 0 | PASS | Each row has source equation, lines, appendix, or code-block location. |
| serious DSGE 100-200 unit target | 68/100 minimum | BLOCKED_FOR_FULL_FOUNDATION | The current inventory covers the accepted Step 0 ledger only; more source-grounded units are needed before full substrate acceptance. |
| counted rows marked as padding | 0 | PASS | Derived from `derivation_unit_ledger.md` anti-padding verdict. |

## MS04 Verdict

```text
MS04_SOURCE_EQUATION_INVENTORY_LOCAL_PREREQUISITE_READY_FOR_REVIEW
```

This local verdict does not authorize `MS05` until Claude review accepts this micro-step. Even if
review accepts, the certification scope remains:

```text
Certification scope: MS04 local prerequisite only.
Blocked downstream targets: literature-review prose, foundation prose, model reconstruction,
thesis synthesis, Snapshot authorization, benchmark-completion claims, product-capability claims.
Required next frontier: continue within MS01-MS06 substrate block.
```

The serious-foundation scale status remains:

```text
not_full_100_200_unit_foundation_package
```

## MS06D Accepted Explanatory Delta Overlay

Date: 2026-05-31

This base MS04 inventory contains the original 68 accepted source-equation rows. The accepted
MS06D explanatory delta adds 38 GK2013 source-equation rows without rewriting the historical
68-row close record:

```text
ms04_source_equation_inventory_delta_2026_05_31.md
```

Accepted delta review:

```text
09_reviews/explanatory_derivation_delta_review.md
09_reviews/explanatory_derivation_delta_round_01_accept.md
```

For the MS06G substrate-gate rerun, the accepted source-equation substrate is:

| component | rows | status |
| --- | ---: | --- |
| base MS04 inventory | 68 | `MS04_ACCEPTED_LOCAL_PREREQUISITE_ONLY` |
| accepted MS06D GK2013 explanatory delta | 38 | `EXPLANATORY_DERIVATION_DELTA_ACCEPTED_AS_SUBSTRATE_ONLY` |
| candidate MS06G source-equation substrate | 106 | `READY_FOR_FOUNDATION_SUBSTRATE_BLOCK_GATE_RERUN` |

The delta rows are `SEQ-GK2013-D069` through `SEQ-GK2013-D106`. They remain substrate only and do
not authorize literature prose, foundation prose, model reconstruction, Snapshot material,
executable validation, benchmark completion, or product-capability claims without the MS06G gate.
