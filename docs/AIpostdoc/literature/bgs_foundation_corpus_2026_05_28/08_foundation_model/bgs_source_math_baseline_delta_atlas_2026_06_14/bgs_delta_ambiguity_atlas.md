# BGS Delta And Ambiguity Atlas

Date: 2026-06-14

## Purpose

This atlas maps BGS onto the baseline stack:

```text
GK2013 bank/QE mechanism
-> SW/Pfeifer medium-scale macro backbone
-> ZLB/OBC method layer
-> BGS target deltas and ambiguities
```

The goal is not to identify a final BGS model. The goal is to make clear which parts are baseline,
which parts are BGS deltas, and which parts remain ambiguous before any debugging.

## Baseline Stack Used

| layer | source role | current status |
| --- | --- | --- |
| GK2013 | primary bank/QE foundation: balance sheet, incentive constraint, bank SDF, spreads, LSAP/QE purchases | inherited accepted layer |
| SW/Pfeifer | medium-scale macro backbone: habit, investment, utilization, price/wage rigidities, policy, shocks, observables | consolidated in `sw_pfeifer_baseline_layer.md` |
| GI2015 / Boehl-Strobel / Boehl 2021 | ZLB/OBC method layer | consolidated in `zlb_obc_baseline_layer.md` |
| BGS Appendix C / YAML | target model and static implementation witness | source and code witness, not oracle |

## Main Delta Atlas

| atlas_id | source location | source math / claim | source notation | unified notation | baseline role | BGS delta | consistency status | ambiguity or missing step | branch implication | pre-debug action |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `BGS-DELTA-001` | BGS lines 208-233; Appendix C lines 2235-2240 | BGS combines SW macro structure and GK financial accelerator/QE mechanism. | paper composition claim | `BGS = SW macro + GK bank/QE + ZLB/OBC + BGS measurement/policy deltas` | maps layers | composite target model | consistent as high-level statement | does not specify all line-level equations | none by itself | use as organizing frame only |
| `BGS-DELTA-002` | SW `.mod` lines 230-329; BGS YAML lines 14-48 and 79-107 | SW-style nonfinancial block: marginal cost, utilization, investment, capital, resource, production, price/wage Phillips curves. | SW `mc,zcap,rk,kp,inve,pinf,w`; BGS `mc,cap,mpk,keff,i,Pi,w` | macro backbone variables with row-local renaming | SW/Pfeifer | BGS imports and renames backbone equations | broadly aligned | coefficient and notation differences must be row-local | EQ8 affects capital-law row | carry SW source order into report |
| `BGS-DELTA-003` | BGS YAML lines 27-32; SW `.mod` lines 269-273 | SW representative habit Euler becomes BGS Ricardian/H2M household split. | SW `c,lab,r,pinf,b`; BGS `c_r,c_h2m,l_r,l_h2m,wh` | `c = lambda c_h2m + (1-lambda)c_r`, same for labor | SW household backbone | heterogeneous household/liquidity split | source-consistent as BGS delta | detailed FOC derivation not completed here | not part of 8-branch finite family | later derivation expansion before final prose |
| `BGS-DELTA-004` | BGS YAML lines 33-35; GK direct-holdings rows; BGS reading note C.5-C.6 | households can hold capital and bonds with portfolio costs. | BGS `kh,bh`; GK `S^h,B^h`; YAML `pac*KH*kh`, `pac*BH*bh` | direct household asset holdings | GK direct-holding extension and SW household layer | portfolio-cost/direct-holding channel | source-grounded but not fully derived in this atlas | exact mapping of capital assets vs GK private securities needs careful notation | affects line 68 total-vs-bank-held distinction | keep direct-holdings row visible |
| `BGS-DELTA-005` | BGS C.22-C.38; YAML lines 50-68 | BGS bank block: incentive multiplier, asset shadow values, net worth, banker SDF. | `mu,nu_k,nu_b,nu_n,omeg,n,nn,kb,bb,cbl` | GK-style bank block with BGS linearized variables | GK2013 bank/QE | empirical/linearized bank extension plus liquidity term | partially aligned to GK mechanism | line 64 and line 68 unresolved | L64 A/B/C; L68 A/B | preserve branches before debug |
| `BGS-DELTA-006` | YAML line 56 | bank loan/asset supply equation includes capital assets, bonds, net worth, and CBL term. | `kb,bb,nu_k,nu_b,nu_n,cbl,lamb_cbl` | balance-sheet/incentive interface | GK balance sheet/incentive constraint | adds CBL liquidity term to bank FOC/interface | static witness only | CBL unit/convention not settled | CBL guard, not A/B candidate branch here | create CBL convention row before runtime |
| `BGS-DELTA-007` | line 64 witness package; YAML line 64; BGS C.75 | banker SDF equation differs by sign/source timing of lagged deposit-rate term. | YAML `omeg*OM = -rd(-1)*OM + ...`; printed C.75 positive-lag witness | banker SDF / marginal value recursion | GK bank SDF and net-worth recursion | BGS linearized SDF implementation | conflict remains live | printed/PDF and YAML/code witnesses disagree on sign; local TeX absent | L64-A code/Euler negative, L64-B printed positive, L64-C timing hazard | do not collapse; later debug contract must state L64 success/veto |
| `BGS-DELTA-008` | line 68/C.77 witness package; YAML line 68; BGS C.25/C.77 | net worth of new bankers uses either bank-held assets or total assets. | source `Kb,Bb`; YAML `k,b` | entrant banker asset base | GK/BGS bank net worth | BGS new-bankers transfer/net-worth extension | source-static branch favored, YAML comparator retained | total vs bank-held distinction is economically meaningful because household/QE holdings exist | L68-A bank-held, L68-B YAML total | keep both in atlas and future candidate family |
| `BGS-DELTA-009` | EQ8 witness package; BGS YAML lines 45/104; SW `.mod` lines 251/313 | capital law differs by investment-shock coefficient factor. | BGS `(1+betabar*gamma)*k_1*gamma^2*phiss*eps_i`; SW no-factor comparator | installed capital law | SW/Pfeifer macro backbone | BGS target-side factor branch | BGS source/YAML favored for target planning, SW comparator retained | primitive proof/full model proof not certified here | EQ8-A factor, EQ8-B no-factor | retain warning; no SW bug claim |
| `BGS-DELTA-010` | BGS YAML lines 70-77 | fiscal equations and market clearing tie total capital/bonds to household, bank, and QE holdings. | `k,b,kh,bh,kb,bb,eps_qe_k,eps_qe_b` | total asset = household + bank + central-bank/QE | GK market clearing plus SW macro closure | BGS asset market clearing and QE measurement | static aligned | units/timing for QE stocks need measurement contract | affects L68 and QE observables | use for notation and measurement rows |
| `BGS-DELTA-011` | BGS YAML line 133; observables lines 154-156 | CBL is liquidity injection and observable. | `cbl`, `CBL : 0 + cbl` | central-bank liquidity injection | not GK primitive; BGS extension over bank/QE mechanism | adds liquidity injection beyond asset purchases | extension recognized | level/GDP-ratio/unit convention unresolved | CBL guard | do not include as solved QE object |
| `BGS-DELTA-012` | BGS YAML lines 131-136, 154-156 | QE variables scaled to GDP and aggregated. | `eps_qe_b_GDP`, `eps_qe_k_GDP`, `qe_all` | QE-to-GDP measurement | GK LSAP purchase variables and SW observables | empirical QE observables | source-static only | measurement convention and data mapping not validated | QE/YAML guard | later measurement contract before empirical claim |
| `BGS-DELTA-013` | BGS YAML lines 138-144; BGS C.39-C.40/C.80 | notional rate `rn`; constrained actual rate `r`; YAML declares `constrained: [r]`. | `rn`, `r`, `Pi`, `y_gap`, spread `rd-rk(+1)` | notional rule plus actual constrained rate | SW Taylor rule + ZLB/OBC method layer | adds credit-spread response and ZLB/OBC machinery | static hook present | precise bind/relax semantics not executed or audited in solver | OBC/ZLB guard | keep method/economics boundary |
| `BGS-DELTA-014` | GI2015; Dynare OccBin example lines 67-110; Boehl notes | OBC requires regime/spell logic, not ordinary linear residuals. | `M1,M2`, bind/relax, `l,k` spell indexes | OBC method layer | method comparator | BGS uses nonlinear ZLB-aware method lineage | source-consistent as method layer | local pydsge/Dynare method not run | not a candidate branch | no runtime claim; later separate method plan |
| `BGS-DELTA-015` | BGS YAML lines 122-141; source inventory `SEQ-BGS-009` | BGS shock block extends SW shocks with bank, QE, and liquidity shocks. | `eps_r,eps_i,eps_qe_b,eps_qe_k,cbl,lamb_k` | shock/process map | SW shock backbone | extra bank/QE/liquidity policy shocks | static aligned | shock interpretation/posterior importance unchecked | no branch truth | report as content map only |
| `BGS-DELTA-016` | BGS YAML lines 146-157; SW `.mod` lines 315-329 | observables extend SW seven macro measurements with Fed balance-sheet and spread data. | `GDP,Cons,Inv,Lab,Infl,Wage,FFR,CB_Bonds_10Y,CBL,CB_Loans,GZSpread` | observable map | SW measurement equations | BGS empirical observables | static aligned | data scaling and likelihood not validated | QE/YAML/CBL guard | no empirical replication claim |

## Ambiguity Family Summary

| ambiguity | current best reading | retained alternatives | why not resolved here |
| --- | --- | --- | --- |
| line 64 banker SDF | L64-A is leading code/Euler hypothesis | L64-B printed source stress; L64-C source/timing hazard | printed and YAML witnesses conflict; no local TeX/source adjudication |
| line 68 new bankers | L68-A bank-held assets source-static branch favored | L68-B YAML total-asset comparator | YAML line 68 differs from source-static C.25/C.77 context |
| EQ8 capital law | EQ8-A BGS source/YAML factor branch favored | EQ8-B SW/Pfeifer no-factor executable comparator | source-target and predecessor executable code differ |
| CBL | BGS liquidity injection and observable | unit/convention alternatives not yet formalized | not a GK primitive; YAML witness not enough for final convention |
| OBC/ZLB | notional/actual constrained-rate distinction required | OccBin/Boehl method choices remain no-run | method not executed or compared |
| QE/YAML | YAML is strong static witness | printed paper/predecessor structure can override or branch | YAML is not an oracle; measurement/data path unchecked |

## Candidate Implication Without Candidate Dominance

The finite-family candidate labels are downstream audit names for three unresolved binary choices:

```text
L64 A/B
L68 A/B
EQ8 A/B
```

The current planning-leading candidate is:

```text
cand_l64a_l68a_eq8a
```

Human meaning:

```text
use the code/Euler line-64 reading,
use the bank-held new-bankers asset base,
use the BGS source/YAML capital-law factor.
```

But this atlas does not certify that candidate. It only explains why that candidate is a reasonable
first debugging target if a separate debug contract is later authorized.

## Phase 2 Verdict

```text
BGS_DELTA_AMBIGUITY_ATLAS_COMPLETE_FOR_NO_RUNTIME_REPORT_STAGE
```

Non-claims:

```text
NO_FINAL_BGS_MODEL
NO_BRANCH_TRUTH
NO_BGS_CORRECTNESS
NO_EXECUTABLE_READINESS
NO_RUNTIME_READINESS
NO_DEBUGGING_AUTHORIZATION
NO_THESIS_PROGRESS
```

