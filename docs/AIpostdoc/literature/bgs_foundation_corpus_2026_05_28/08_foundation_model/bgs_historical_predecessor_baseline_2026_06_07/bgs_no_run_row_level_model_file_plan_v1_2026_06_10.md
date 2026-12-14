# BGS No-Run Row-Level Model-File Plan v1

Date: 2026-06-10

Plan:

```text
docs/plans/bgs_no_run_row_level_model_file_plan_2026_06_10.md
```

## Verdict

```text
NO_RUN_ROW_LEVEL_MODEL_FILE_PLAN_V1_CREATED
MODEL_FILE_AUTHORING_NOT_AUTHORIZED
RUNTIME_NOT_AUTHORIZED
LINE64_UNRESOLVED_BRANCH_EXPOSED
```

This is a row-level planning surface, not a model file. It tells a future author which rows could be
planned and which branch or guard metadata must be visible if a candidate file is ever authorized.

## Row Status Vocabulary

| status | meaning |
| --- | --- |
| `BASELINE_SUBSTRATE` | inherited source-static baseline row family from SW/GK/BGS predecessor work |
| `SOURCE_STATIC_PLANNABLE` | source-static planning is adequate, but no model authoring is authorized |
| `SOURCE_FAVORED_WITH_COMPARATOR` | a leading branch exists, but comparator branch must remain visible |
| `UNRESOLVED_BRANCH_REQUIRED` | no singleton branch may be selected; row must carry unresolved branch metadata |
| `CONVENTION_FLAG_REQUIRED` | source-static economic role is mapped but executable/parser/measurement convention remains unresolved |
| `METHOD_RUNTIME_GUARD` | method or runtime layer cannot be used as economic evidence |
| `MEASUREMENT_ONLY` | row belongs to measurement/observable layer; no empirical claim |

## Branch IDs Required By This Plan

| branch_id | status | source |
| --- | --- | --- |
| `L64-A_CODE_EULER_NEGATIVE_RD_LAG` | leading no-run hypothesis; plausible, uncertified | `node_derivations_2026_06_09/BGS-NODE-L64-C75-SIGN/` |
| `L64-B_PRINTED_C75_POSITIVE_RD_LAG` | retained source/layout hazard branch | same |
| `L64-C_C75_IDENTITY_TIMING_HAZARD` | unresolved placeholder branch | same |
| `L68-A_BANK_HELD_KB_BB` | source-favored branch | `node_derivations_2026_06_09/BGS-NODE-L68-C77-ASSET-BASE/` |
| `L68-B_YAML_TOTAL_K_B` | YAML comparator branch | same |
| `EQ8-A_BGS_SOURCE_YAML_FACTOR` | source-favored branch | `node_derivations_2026_06_09/BGS-NODE-EQ8-CAPITAL-LAW/` |
| `EQ8-B_SW_PFEIFER_NO_FACTOR` | SW executable comparator branch | same |
| `CBL_EXECUTABLE_CONVENTION_FLAG` | convention flag, not active model branch | demoted-block note in node package |
| `OBC_ZLB_NO_RUN_GUARD` | method/runtime guard | tree disposition audit and v1 spine |
| `QE_OBSERVABLE_MEASUREMENT_FLAG` | measurement flag | tree disposition audit and v1 spine |

## Row-Level Model-File Planning Table

| row_id | future model row family | source / witness anchor | timing / state-control note | branch metadata required | source-static status | authoring status | runtime status | unresolved hazard |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `NRP-001` | effective capital services | SW/Pfeifer capital services; BGS YAML line 21 and flex line 87 | predetermined total capital plus utilization; production uses effective capital | none | `BASELINE_SUBSTRATE` | `NOT_AUTHORIZED_TO_AUTHOR` | `NOT_AUTHORIZED_TO_RUN` | none |
| `NRP-002` | investment Euler / Tobin q | SW investment FOC; BGS C.58; YAML line 23 | forward-looking investment with lag, lead, q, and investment shock | none | `SOURCE_STATIC_PLANNABLE` | `NOT_AUTHORIZED_TO_AUTHOR` | `NOT_AUTHORIZED_TO_RUN` | none |
| `NRP-003` | risky capital return | SW q/return contract; GK capital return; BGS YAML lines 25, 58, 111 | capital return realized in bank FOC timing; q appears with lag in return row | none; cite `SW_RK_TO_BGS_RK_INTERFACE_NOTE` | `SOURCE_STATIC_PLANNABLE` | `NOT_AUTHORIZED_TO_AUTHOR` | `NOT_AUTHORIZED_TO_RUN` | interface note only |
| `NRP-004` | consumption Euler and household split | SW household block; BGS saver/H2M rows; YAML lines 27-32 | saver consumption forward-looking; H2M row static in source-static plan | none | `BASELINE_SUBSTRATE` | `NOT_AUTHORIZED_TO_AUTHOR` | `NOT_AUTHORIZED_TO_RUN` | none |
| `NRP-005` | household direct capital and bond holdings | GK direct holdings; BGS C.2/C.55-C.56; YAML lines 33-35 | household holdings respond to expected excess returns over deposit funding rate | demoted `HH_DIRECT_HOLDINGS_BASELINE` only | `SOURCE_STATIC_PLANNABLE` | `NOT_AUTHORIZED_TO_AUTHOR` | `NOT_AUTHORIZED_TO_RUN` | no active branch |
| `NRP-006` | resource constraint | SW resource row; BGS C.49; YAML line 37 | utilization resource costs; bank/QE quantities enter only through source-authorized identities | none | `BASELINE_SUBSTRATE` | `NOT_AUTHORIZED_TO_AUTHOR` | `NOT_AUTHORIZED_TO_RUN` | none |
| `NRP-007` | production and marginal product | SW/BGS production and FOCs; YAML lines 17-19, 38-39 | effective capital, not holder-specific assets, enters production | none | `BASELINE_SUBSTRATE` | `NOT_AUTHORIZED_TO_AUTHOR` | `NOT_AUTHORIZED_TO_RUN` | none |
| `NRP-008` | price and wage Phillips curves | SW nominal frictions; BGS C.67-C.68; YAML lines 41-43 | indexed nominal rigidities; parameter mapping static-only | none | `BASELINE_SUBSTRATE` | `NOT_AUTHORIZED_TO_AUTHOR` | `NOT_AUTHORIZED_TO_RUN` | parameter mapping static-only |
| `NRP-009` | capital accumulation / investment shock | BGS C.59; BGS YAML lines 45/104; SW/Pfeifer warning | lagged capital plus investment and investment shock | `EQ8-A_BGS_SOURCE_YAML_FACTOR` leading; `EQ8-B_SW_PFEIFER_NO_FACTOR` comparator | `SOURCE_FAVORED_WITH_COMPARATOR` | `NOT_AUTHORIZED_TO_AUTHOR` | `NOT_AUTHORIZED_TO_RUN` | comparator must remain visible |
| `NRP-010` | Fisher equation and deposit funding rate | BGS C.53-C.54; YAML lines 47-48 | real safe rate and bank funding wedge; current `rd_t` feeds adjacent FOCs | none | `SOURCE_STATIC_PLANNABLE` | `NOT_AUTHORIZED_TO_AUTHOR` | `NOT_AUTHORIZED_TO_RUN` | none |
| `NRP-011` | bank incentive / loan-supply row with liquidity | GK bank IC/FOC; BGS C.27/C.31-C.32/C.71; YAML line 56 | current bank asset quantities; liquidity support term relaxes constraint | `CBL_EXECUTABLE_CONVENTION_FLAG` | `CONVENTION_FLAG_REQUIRED` | `NOT_AUTHORIZED_TO_AUTHOR` | `NOT_AUTHORIZED_TO_RUN` | liquidity scaling/parser convention |
| `NRP-012` | shadow value of capital assets | GK/BGS C.35/C.72; YAML line 58 | uses expected next banker SDF, capital return, and current deposit rate | inherits all line-64 worlds: `L64-A_CODE_EULER_NEGATIVE_RD_LAG`; `L64-B_PRINTED_C75_POSITIVE_RD_LAG`; `L64-C_C75_IDENTITY_TIMING_HAZARD` | `SOURCE_STATIC_PLANNABLE_WITH_UNRESOLVED_SDF_DEPENDENCY` | `NOT_AUTHORIZED_TO_AUTHOR` | `NOT_AUTHORIZED_TO_RUN` | cannot be treated as certified under any singleton SDF interpretation |
| `NRP-013` | shadow value of long bonds | GK/BGS C.36/C.73; YAML line 60 | uses expected next banker SDF, bond return, and current deposit rate | inherits all line-64 worlds: `L64-A_CODE_EULER_NEGATIVE_RD_LAG`; `L64-B_PRINTED_C75_POSITIVE_RD_LAG`; `L64-C_C75_IDENTITY_TIMING_HAZARD` | `SOURCE_STATIC_PLANNABLE_WITH_UNRESOLVED_SDF_DEPENDENCY` | `NOT_AUTHORIZED_TO_AUTHOR` | `NOT_AUTHORIZED_TO_RUN` | cannot be treated as certified under any singleton SDF interpretation |
| `NRP-014` | shadow value of net worth | BGS C.37/C.74; YAML line 62 | `nu_n` linked to next-period `omeg` and current `rd` | inherits all line-64 worlds: `L64-A_CODE_EULER_NEGATIVE_RD_LAG`; `L64-B_PRINTED_C75_POSITIVE_RD_LAG`; `L64-C_C75_IDENTITY_TIMING_HAZARD` | `SOURCE_STATIC_PLANNABLE_WITH_UNRESOLVED_SDF_DEPENDENCY` | `NOT_AUTHORIZED_TO_AUTHOR` | `NOT_AUTHORIZED_TO_RUN` | cannot be treated as certified under any singleton SDF interpretation |
| `NRP-015A` | banker SDF, YAML/Euler branch | BGS C.24/C.34/C.37; YAML line 64; node package | current banker SDF uses negative lagged deposit-rate contribution | `L64-A_CODE_EULER_NEGATIVE_RD_LAG` | `UNRESOLVED_BRANCH_REQUIRED` | `NOT_AUTHORIZED_TO_AUTHOR_AS_SINGLETON` | `NOT_AUTHORIZED_TO_RUN` | plausible but uncertified |
| `NRP-015B` | banker SDF, printed-positive branch | BGS C.75 rendered/layout hazard; node package | printed-positive lagged deposit-rate branch retained as source hazard | `L64-B_PRINTED_C75_POSITIVE_RD_LAG` | `UNRESOLVED_BRANCH_REQUIRED` | `NOT_AUTHORIZED_TO_AUTHOR_AS_SINGLETON` | `NOT_AUTHORIZED_TO_RUN` | conflicts with Euler branch unless source/layout resolved |
| `NRP-015C` | banker SDF, unresolved placeholder | node package conservative branch | no singleton sign chosen | `L64-C_C75_IDENTITY_TIMING_HAZARD` | `UNRESOLVED_BRANCH_REQUIRED` | `NOT_AUTHORIZED_TO_AUTHOR_AS_SINGLETON` | `NOT_AUTHORIZED_TO_RUN` | safest branch for planning if no decision is licensed |
| `NRP-016` | old-bank net-worth law | BGS C.24/C.76; YAML line 66 | lagged bank-held assets, lagged deposits, lagged liquidity spread | `CBL_EXECUTABLE_CONVENTION_FLAG`; cite line-64 timing context but not dependent on C.75 sign choice as a row claim | `CONVENTION_FLAG_REQUIRED` | `NOT_AUTHORIZED_TO_AUTHOR` | `NOT_AUTHORIZED_TO_RUN` | liquidity level/GDP-ratio convention |
| `NRP-017A` | new-bankers net worth, source-favored | BGS C.25/C.77; line-68 node package | entrant net worth from lagged bank-held asset bases | `L68-A_BANK_HELD_KB_BB` leading | `SOURCE_FAVORED_WITH_COMPARATOR` | `NOT_AUTHORIZED_TO_AUTHOR` | `NOT_AUTHORIZED_TO_RUN` | YAML comparator retained |
| `NRP-017B` | new-bankers net worth, YAML comparator | YAML line 68; line-68 node package | entrant net worth from lagged total asset bases | `L68-B_YAML_TOTAL_K_B` comparator | `SOURCE_FAVORED_WITH_COMPARATOR` | `NOT_AUTHORIZED_TO_AUTHOR_AS_PRIMARY` | `NOT_AUTHORIZED_TO_RUN` | paper/code mismatch |
| `NRP-018` | government budget and tax rule | BGS C.78; YAML line 72 | long-bond stock/price, spending, tax feedback | none | `SOURCE_STATIC_PLANNABLE` | `NOT_AUTHORIZED_TO_AUTHOR` | `NOT_AUTHORIZED_TO_RUN` | none |
| `NRP-019` | long-bond return | GK long-bond return; BGS C.79; YAML line 74 | current bond return and lagged bond price | none | `SOURCE_STATIC_PLANNABLE` | `NOT_AUTHORIZED_TO_AUTHOR` | `NOT_AUTHORIZED_TO_RUN` | none |
| `NRP-020` | capital and bond market clearing with QE | GK LSAP clearing; BGS C.50-C.51/C.82-C.83; YAML lines 76-77 | total assets equal household, bank, and central-bank holdings | `HH_DIRECT_HOLDINGS_BASELINE`; supports `L68-A/B` distinction | `SOURCE_STATIC_PLANNABLE` | `NOT_AUTHORIZED_TO_AUTHOR` | `NOT_AUTHORIZED_TO_RUN` | no active branch |
| `NRP-021` | flex-price/wage block and output gap | SW flex block; BGS flex rows; YAML lines 79-107 | flex counterpart for output gap; bank frictions in flex block static-only | none; cite flex-bank boundary note | `SOURCE_STATIC_PLANNABLE` | `NOT_AUTHORIZED_TO_AUTHOR` | `NOT_AUTHORIZED_TO_RUN` | flex-bank runtime not validated |
| `NRP-022` | excess-return and leverage definitions | GK/BGS bank diagnostics; YAML lines 111-114 | spread definitions and leverage identity | depends on bank/QE row conventions; no active branch | `SOURCE_STATIC_PLANNABLE` | `NOT_AUTHORIZED_TO_AUTHOR` | `NOT_AUTHORIZED_TO_RUN` | no runtime claim |
| `NRP-023` | growth-rate measurement helper rows | SW/BGS measurement spine; YAML lines 116-120 | differenced macro variables for observables | `QE_OBSERVABLE_MEASUREMENT_FLAG` where relevant | `MEASUREMENT_ONLY` | `NOT_AUTHORIZED_TO_AUTHOR` | `NOT_AUTHORIZED_TO_RUN` | no data/likelihood claim |
| `NRP-024` | exogenous macro and financial shocks | SW shocks plus BGS `u`, `lambda_k`, QE, liquidity shocks; YAML lines 122-133 | AR/MA shock processes; liquidity process static-only | `CBL_EXECUTABLE_CONVENTION_FLAG` for `cbl` | `CONVENTION_FLAG_REQUIRED` | `NOT_AUTHORIZED_TO_AUTHOR` | `NOT_AUTHORIZED_TO_RUN` | parser/measurement scaling |
| `NRP-025` | aggregate QE identity | BGS QE observable construction; YAML line 136 | GDP-scaled QE quantities and `cbl` aggregate | `QE_OBSERVABLE_MEASUREMENT_FLAG`; `CBL_EXECUTABLE_CONVENTION_FLAG` | `MEASUREMENT_ONLY` | `NOT_AUTHORIZED_TO_AUTHOR` | `NOT_AUTHORIZED_TO_RUN` | no empirical claim |
| `NRP-026` | notional monetary policy rule | SW Taylor rule plus BGS spread/QE extension; YAML line 139 | notional rate before constraint; includes spread response | `OBC_ZLB_NO_RUN_GUARD` for later constrained-rate interpretation | `SOURCE_STATIC_PLANNABLE` | `NOT_AUTHORIZED_TO_AUTHOR` | `NOT_AUTHORIZED_TO_RUN` | OBC semantics deferred |
| `NRP-027` | QE feedback rules | BGS QE policy rows; YAML lines 140-141 | QE observables respond to shadow-rate gap dynamics | `QE_OBSERVABLE_MEASUREMENT_FLAG`; method boundary if ZLB feedback used | `MEASUREMENT_ONLY` | `NOT_AUTHORIZED_TO_AUTHOR` | `NOT_AUTHORIZED_TO_RUN` | policy/counterfactual runtime deferred |
| `NRP-028` | OBC/ZLB constraint row | BGS target row; YAML lines 143-144; external method lineage | constrained `r` vs notional `rn`; method semantics not economic evidence | `OBC_ZLB_NO_RUN_GUARD` | `METHOD_RUNTIME_GUARD` | `NOT_AUTHORIZED_TO_AUTHOR` | `NOT_AUTHORIZED_TO_RUN` | hard method/runtime blocker |
| `NRP-029` | observable equations | BGS empirical target; YAML lines 146-157 | macro observables, FFR, QE, CBL, spread observables | `QE_OBSERVABLE_MEASUREMENT_FLAG`; `CBL_EXECUTABLE_CONVENTION_FLAG` | `MEASUREMENT_ONLY` | `NOT_AUTHORIZED_TO_AUTHOR` | `NOT_AUTHORIZED_TO_RUN` | no data/likelihood/posterior claim |

## Branch Exposure Gate

Any future model-file plan or candidate authoring pass must satisfy:

| gate row | pass condition |
| --- | --- |
| line 64 | every banker-SDF row and every row depending on the banker SDF cites `BGS-NODE-L64-C75-SIGN` or explicitly lists all applicable line-64 worlds: `L64-A`, `L64-B`, and `L64-C`; no SDF-dependent row may be treated as certified under a singleton interpretation |
| line 68 | new-bankers net-worth row cites `L68-A` as source-favored and keeps `L68-B` as YAML comparator |
| EQ8 | capital law cites `EQ8-A` as source-favored and keeps `EQ8-B` as SW executable comparator |
| liquidity | every `cbl` row carries `CBL_EXECUTABLE_CONVENTION_FLAG` |
| OBC/ZLB | constrained-rate rows carry `OBC_ZLB_NO_RUN_GUARD` |
| measurement | observable/QE rows carry measurement-only status and no empirical claim |

## Readiness Verdict

```text
ROW_LEVEL_NO_RUN_MODEL_FILE_PLAN_READY_FOR_REVIEW
MODEL_FILE_AUTHORING_BLOCKED
RUNTIME_BLOCKED
LINE64_CARRIED_AS_UNRESOLVED_BRANCH
```

The row-level plan is ready for review as a planning artifact. It does not authorize writing a
candidate `.mod`, editing YAML, running pydsge/Dynare, or making a singleton BGS model claim.

## Next Action After Review

If this plan passes review, the next frontier can be either:

```text
NO_RUN_CANDIDATE_AUTHORING_PROTOCOL
```

to specify how future candidate variants would be named and separated, or:

```text
LINE64_SOURCE_CODE_WITNESS_PACKAGE
```

if reviewers decide the line-64 branch infects too many rows to proceed even as an unresolved flag.

## Non-Claims

```text
NO_SINGLETON_BGS_MODEL
NO_CORRECTED_BGS_MODEL
NO_EXECUTABLE_BGS_MOD
NO_DYNARE_RUNTIME_VALIDATION
NO_PYDSGE_RUNTIME_VALIDATION
NO_EMPIRICAL_REPLICATION
NO_THESIS_PROGRESS_OR_FINAL_PDF_CLAIM
NO_YAML_EDIT_AUTHORIZED
```
