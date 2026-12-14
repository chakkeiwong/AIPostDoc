# Row Coverage Sidecar

Date: 2026-06-10

Row plan:

```text
../bgs_no_run_row_level_model_file_plan_v1_2026_06_10.md
```

## Coverage Verdict

```text
NRP_001_TO_NRP_029_COVERED_FOR_DOSSIER_PLANNING
LINE64_QUARANTINE_ZONE: NRP-012; NRP-013; NRP-014; NRP-015A; NRP-015B; NRP-015C
NO_MODEL_FILE_AUTHORING_AUTHORIZED
```

## Row Coverage Table

| row_id | row family | dossier treatment | branch/guard status |
| --- | --- | --- | --- |
| `NRP-001` | effective capital services | shared across all three worlds | baseline substrate |
| `NRP-002` | investment Euler / Tobin q | shared across all three worlds | source-static plannable |
| `NRP-003` | risky capital return | shared across all three worlds | SW/GK/BGS interface note |
| `NRP-004` | consumption Euler and household split | shared across all three worlds | baseline substrate |
| `NRP-005` | household direct capital and bond holdings | shared across all three worlds | demoted direct-holdings baseline |
| `NRP-006` | resource constraint | shared across all three worlds | baseline substrate |
| `NRP-007` | production and marginal product | shared across all three worlds | baseline substrate |
| `NRP-008` | price and wage Phillips curves | shared across all three worlds | baseline substrate |
| `NRP-009` | capital accumulation / investment shock | shared selected branch `EQ8-A`; comparator retained | `EQ8-A_BGS_SOURCE_YAML_FACTOR`; retain `EQ8-B_SW_PFEIFER_NO_FACTOR` |
| `NRP-010` | Fisher equation and deposit funding rate | shared across all three worlds | source-static plannable |
| `NRP-011` | bank incentive / loan-supply row with liquidity | shared guard row | `CBL_EXECUTABLE_CONVENTION_FLAG` |
| `NRP-012` | shadow value of capital assets | line-64 metadata changes by variant | SDF-dependent quarantine row; cite all `L64-A/B/C` worlds |
| `NRP-013` | shadow value of long bonds | line-64 metadata changes by variant | SDF-dependent quarantine row; cite all `L64-A/B/C` worlds |
| `NRP-014` | shadow value of net worth | line-64 metadata changes by variant | SDF-dependent quarantine row; cite all `L64-A/B/C` worlds |
| `NRP-015A` | banker SDF, YAML/Euler branch | selected only in `VAR-L64A`; retained in others | `L64-A_CODE_EULER_NEGATIVE_RD_LAG` |
| `NRP-015B` | banker SDF, printed-positive branch | selected only in `VAR-L64B`; retained in others | `L64-B_PRINTED_C75_POSITIVE_RD_LAG` |
| `NRP-015C` | banker SDF, unresolved placeholder | selected only in `VAR-BASE-C`; retained in others | `L64-C_C75_IDENTITY_TIMING_HAZARD` |
| `NRP-016` | old-bank net-worth law | shared guard row | `CBL_EXECUTABLE_CONVENTION_FLAG`; line-64 context only |
| `NRP-017A` | new-bankers net worth, source-favored | shared selected branch | `L68-A_BANK_HELD_KB_BB` |
| `NRP-017B` | new-bankers net worth, YAML comparator | retained comparator in all worlds | `L68-B_YAML_TOTAL_K_B` |
| `NRP-018` | government budget and tax rule | shared across all three worlds | source-static plannable |
| `NRP-019` | long-bond return | shared across all three worlds | source-static plannable |
| `NRP-020` | capital and bond market clearing with QE | shared across all three worlds | supports line-68 holder distinction |
| `NRP-021` | flex-price/wage block and output gap | shared across all three worlds | source-static plannable; runtime not validated |
| `NRP-022` | excess-return and leverage definitions | shared across all three worlds | diagnostic definitions; no runtime claim |
| `NRP-023` | growth-rate measurement helper rows | shared measurement layer | `QE_OBSERVABLE_MEASUREMENT_FLAG` where relevant |
| `NRP-024` | exogenous macro and financial shocks | shared shock map | `CBL_EXECUTABLE_CONVENTION_FLAG` for liquidity shock |
| `NRP-025` | aggregate QE identity | shared measurement layer | `QE_OBSERVABLE_MEASUREMENT_FLAG`; `CBL_EXECUTABLE_CONVENTION_FLAG` |
| `NRP-026` | notional monetary policy rule | shared source-static row | `OBC_ZLB_NO_RUN_GUARD` |
| `NRP-027` | QE feedback rules | shared measurement/method boundary | `QE_OBSERVABLE_MEASUREMENT_FLAG` |
| `NRP-028` | OBC/ZLB constraint row | shared method guard | `OBC_ZLB_NO_RUN_GUARD` |
| `NRP-029` | observable equations | shared measurement layer | `QE_OBSERVABLE_MEASUREMENT_FLAG`; `CBL_EXECUTABLE_CONVENTION_FLAG` |

## Candidate-Specific Row Delta

| variant | selected line-64 row | retained line-64 rows | affected dependency rows |
| --- | --- | --- | --- |
| `VAR-BASE-C` | `NRP-015C` | `NRP-015A`; `NRP-015B` | `NRP-012`; `NRP-013`; `NRP-014` carry unresolved line-64 metadata |
| `VAR-L64A` | `NRP-015A` | `NRP-015B`; `NRP-015C` | `NRP-012`; `NRP-013`; `NRP-014` carry `L64-A` dependency and retained hazards |
| `VAR-L64B` | `NRP-015B` | `NRP-015A`; `NRP-015C` | `NRP-012`; `NRP-013`; `NRP-014` carry `L64-B` dependency and retained hazards |

## Stop Conditions

Reject any future candidate artifact if:

```text
NRP-012 to NRP-014 omit line-64 branch metadata
NRP-015A/B/C are collapsed into one row without branch label
NRP-017B disappears
EQ8-B disappears
CBL/OBC/QE flags are treated as solved economic rows
row coverage is used as runtime readiness
```
