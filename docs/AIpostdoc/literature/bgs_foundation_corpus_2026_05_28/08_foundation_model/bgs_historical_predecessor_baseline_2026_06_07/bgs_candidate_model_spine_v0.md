# BGS Candidate Model Spine v0

Date: 2026-06-07

Block ID:

```text
MS00C3H_SINGLE_CANDIDATE_MODEL_SPINE_V0
```

## Purpose

This is the single target document for the current autonomous execution block. It turns the accepted
SW2007 macro backbone, GK2011/GK2013 bank/QE graft, BGS Appendix C/YAML witness, and static
candidate diagnostics into one candidate model spine decision.

It is not a model file. It is not a PDF checkpoint. It is not a corrected BGS model. It answers:

```text
What candidate BGS model spine would we try to specify next, and what still blocks model-file
planning?
```

## Evidence Contract

| field | value |
| --- | --- |
| question | Can the predecessor-first work now define one source-grounded candidate model spine for BGS? |
| baseline/comparator | SW2007/Pfeifer `.mod` macro backbone + GK2011/GK2013 bank/QE graft + BGS Appendix C/YAML static witness |
| primary criterion | one spine document lists equation blocks, source/code anchors, branch choices, unresolved hazards, and a binary readiness verdict |
| veto diagnostics | creating `.mod`/YAML changes; running Dynare/pydsge; claiming corrected BGS; adding broad artifacts instead of the spine |
| explanatory diagnostics | eq. (8), line 64, line 68 static diagnostics; SW-GK interface contracts; BGS delta contract |
| non-claims | no runtime validation, no empirical replication, no thesis progress, no new PDF |

## Candidate Spine In One Sentence

The best current candidate is:

```text
BGS-CW-A-style source-faithful static spine:
SW2007/Pfeifer macro backbone
+ GK2011/GK2013 two-asset constrained-bank/QE mechanism
+ BGS liquidity, QE observables, shocks, and ZLB/OBC target deltas
+ source-favored eq. (8) and line-68 choices
+ unresolved line-64 rd(-1) timing certificate carried forward
```

`BGS-CW-B` remains the code/YAML-faithful comparator, not the primary spine.

## Equation Block Spine

| block_id | equation family | source authority | code/static witness | spine choice | status |
| --- | --- | --- | --- | --- | --- |
| `SPINE-MACRO-001` | SW real activity block: consumption Euler, investment Euler, capital services/utilization, production, resource constraint | SW2007; Pfeifer `.mod` study copy | `Smets_Wouters_2007_45.mod` lines 258-284; BGS YAML macro rows | inherit SW/Pfeifer macro structure, mapped through BGS notation | `accepted_predecessor_backbone` |
| `SPINE-MACRO-002` | price and wage Phillips curves | SW2007; BGS Appendix C.67-C.68 | BGS YAML lines 41-43; Pfeifer `.mod` price/wage rows | inherit SW-style nominal frictions | `accepted_predecessor_backbone` |
| `SPINE-MACRO-003` | capital accumulation / investment shock | BGS C.59; SW `.mod` header discrepancy | BGS YAML lines 45 and flex analogue; Pfeifer `.mod` omits header-noted factor | include BGS/source-favored `(1+betabar*gamma)` factor | `source_favored_branch_BREAK_EQ8_001` |
| `SPINE-RATE-001` | policy, real safe rate, deposit funding rate | SW policy block; BGS Fisher/deposit rows; SW-GK rate contract | BGS YAML lines 47-48, 139, 143-144 | separate `rn`, constrained `r`, `rr`, and bank funding `rd=rr+u` | `interface_contract_pass` |
| `SPINE-BANK-001` | bank balance sheet and liquidity relaxation | GK2011/GK2013 bank balance sheet; BGS C.22/C.27/C.31-C.32 | BGS YAML line 56; calibration rows for `KB_Y`, `BB_Y`, `N_Y`, `D_Y` | GK bank balance sheet graft plus BGS liquidity relaxation term | `candidate_spine_required` |
| `SPINE-BANK-002` | shadow values for capital, bonds, net worth | GK2013 augmented SDF/FOC rows; BGS C.35-C.38/C.72-C.74 | BGS YAML lines 58, 60, 62 | preserve BGS/YAML forward timing for `nu_k`, `nu_b`, `nu_n` | `candidate_spine_required` |
| `SPINE-BANK-003` | banker SDF / line 64 | BGS C.34/C.75; GK timing support | BGS YAML line 64 | carry `rd(-1)` as leading no-runtime hypothesis, not certified by C.75 | `unresolved_BREAK_L64_001` |
| `SPINE-BANK-004` | old-bank net-worth law | BGS C.24/C.76 | BGS YAML line 66 | use BGS/YAML old-bank law structure with lagged stocks and deposit repayment | `candidate_spine_required` |
| `SPINE-BANK-005` | new-bankers starting net worth / line 68 | BGS C.25/C.77 | BGS YAML line 68 uses total `k,b` | use source-favored bank-held `kb(-1), bb(-1)` base; keep YAML total `k,b` as comparator | `source_favored_branch_BREAK_L68_001` |
| `SPINE-FISCAL-001` | government budget and long-bond return | GK2013 long-bond channel; BGS C.78-C.79 | BGS YAML lines 72-74 | preserve BGS fiscal/long-bond target rows as static witness | `candidate_spine_required` |
| `SPINE-QE-001` | capital/bond market clearing with QE shocks | GK2013 QE/household holdings; BGS C.82-C.85 | BGS YAML lines 76-77, 131-136, 154-156 | use BGS market-clearing and QE observable scaling, with source/code audit status | `candidate_spine_required` |
| `SPINE-FLEX-001` | flex-price/flex-wage model and output gap | SW2007 flex block; BGS Appendix C flex rows | BGS YAML flex rows 80-104; Pfeifer flex block | inherit SW/BGS flex block for output gap | `candidate_spine_required` |
| `SPINE-SHOCK-001` | exogenous processes | SW2007 shocks plus BGS QE/liquidity/divertibility shocks | BGS YAML lines 124-136 | preserve BGS shock set as target witness | `candidate_spine_required` |
| `SPINE-OBS-001` | observables | BGS empirical target | BGS YAML observables GDP, Cons, Inv, Lab, Infl, Wage, FFR, CB_Bonds_10Y, CBL, CB_Loans, GZSpread | include only as later measurement layer; no empirical claim | `deferred_measurement_layer` |
| `SPINE-METHOD-001` | ZLB/OBC method layer | GI2015/Boehl method sources; BGS target row | BGS YAML constraint `r=rn` plus external OBC method sources | defer executable/method semantics until economic spine is model-file ready | `deferred_runtime_method_layer` |

## Branch Choice Ledger

| break_id | issue | primary spine choice | comparator retained | reason | consequence |
| --- | --- | --- | --- | --- | --- |
| `BREAK-EQ8-001` | SW/Pfeifer capital-law coefficient omits BGS/SW-header factor | include `(1+betabar*gamma)` factor | Pfeifer executable witness without factor | BGS C.59 and YAML include the factor; Pfeifer header warns of omission | primary spine is source-favored, not executable-certified |
| `BREAK-L64-001` | banker-SDF timing and sign around C.75/YAML line 64 | carry YAML `rd(-1)` as plausible no-runtime hypothesis | no certified source alternative yet | C.24/C.34/C.37 and adjacent YAML rows support plausibility; C.75 remains hazardous | unresolved; cannot certify line 64 or close timing branch |
| `BREAK-L68-001` | new-bankers starting net worth uses bank-held vs total assets | use bank-held `kb(-1), bb(-1)` base | YAML total `k(-1), b(-1)` | BGS C.25/C.77 refer to banking-sector holdings; YAML line 66 and market clearing distinguish bank from total holdings | source-favored branch; later model-file planning needs explicit row |

## Controlled BGS Deltas In The Spine

| delta_id | included in spine? | treatment |
| --- | --- | --- |
| `DELTA-BGS-001` SW + GK merge | yes | represented by macro, rate, q/capital, and bank block interface rows |
| `DELTA-BGS-002` liquidity `cbl` | yes | included in bank IC/loan-supply, net-worth, shock, observable, and calibration rows |
| `DELTA-BGS-003` household split/direct holdings | partial | market-clearing/direct-holding role named; household FOC details remain a source-inspection task before final `.mod` planning |
| `DELTA-BGS-004` ZLB/OBC | no runtime | target method layer named but deferred |
| `DELTA-BGS-005` observables/shocks | partial | shock/observable rows included as target witnesses; empirical layer deferred |
| `DELTA-BGS-006` line 68 mismatch | yes | source-favored bank-held branch selected for primary spine |
| `DELTA-BGS-008` line 64 timing | unresolved | no-runtime certificate carried forward |
| `DELTA-BGS-007` old candidate reconciliation | no | old candidates remain historical diagnostics only |

## What This Spine Lets Us Do Next

It lets us write a model-file planning document later that says exactly which rows would be needed
and which branch choices they carry. It does not yet let us create or run a model file.

Minimum next model-file planning rows would be:

```text
candidate_spine_row_id
source_equation_id_or_code_witness
state/control timing
branch_id
transformation from predecessor notation to BGS notation
unresolved hazard if any
runtime status = not_authorized
```

## What Still Blocks Model-File Planning

| blocker_id | blocker | why it matters | smallest next action |
| --- | --- | --- | --- |
| `BLOCK-L64-C75` | line-64 C.75 timing/sign remains uncertified | a model-file row would need either a certified source timing choice or an explicit unresolved branch flag | stronger source/PDF/layout inspection or carry unresolved flag into model-file plan |
| `BLOCK-HH-DIRECT` | household/direct-holdings and market-clearing FOC details are only partially inspected in this spine | BGS QE market clearing depends on direct household vs bank holdings | targeted source-led direct-holdings mini-derivation |
| `BLOCK-LIQ-SCALE` | liquidity `cbl` scaling and `/Y` convention remain static-only | wrong scaling could make a later model-file row misleading | targeted liquidity scaling note from C.41/C.71/C.76/YAML calibration |
| `BLOCK-METHOD-OBC` | OBC/ZLB method semantics deferred | pydsge constraint row is not the economic model | later separate method-layer plan after economic rows are fixed |
| `BLOCK-RUNTIME` | no executable validation | source-static spine is not a solved/runnable model | separate runtime plan only after model-file planning is accepted |

## Binary Verdict

```text
NOT_READY_MISSING_NAMED_EQUATION_BLOCKS
```

Reason:

```text
The spine is now concrete enough to guide the next 2-3 hour block, but not enough to authorize a
model file. The missing blocks are line-64 certification or unresolved-row policy, household/direct
holdings derivation, and liquidity scaling.
```

## Next Concrete Goal

The next block should not create a broad delta package. It should close the smallest missing
spine block:

```text
MS00C3I_HOUSEHOLD_DIRECT_HOLDINGS_AND_MARKET_CLEARING_MINI_DERIVATION
```

Definition of done:

```text
one document that maps BGS/GK direct household holdings and market clearing to YAML lines 33-35 and
75-77, and states whether the candidate spine has enough information to specify those rows later.
```

## Non-Claims

```text
NO_SINGLETON_BGS_MODEL
NO_CORRECTED_BGS_MODEL
NO_EXECUTABLE_BGS_MOD
NO_DYNARE_RUNTIME_VALIDATION
NO_PYDSGE_RUNTIME_VALIDATION
NO_EMPIRICAL_REPLICATION
NO_THESIS_PROGRESS_OR_NEW_PDF
NO_YAML_EDIT_AUTHORIZED
```
