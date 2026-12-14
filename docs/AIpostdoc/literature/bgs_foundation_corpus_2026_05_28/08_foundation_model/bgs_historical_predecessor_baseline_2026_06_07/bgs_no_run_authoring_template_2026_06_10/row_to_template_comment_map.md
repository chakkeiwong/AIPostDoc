# Row To Template Comment Map

Date: 2026-06-10

Artifact class:

```text
no_run_row_to_comment_map
```

Source row plan:

```text
../bgs_no_run_row_level_model_file_plan_v1_2026_06_10.md
```

Dossier row coverage:

```text
../bgs_candidate_variant_dossier_2026_06_10/row_coverage.md
```

## Mapping Rule

Rows are mapped to comment metadata only. No row below authorizes an equation, calibration, parser
syntax, YAML key, Dynare declaration, pydsge object, or runtime command.

## Shared Row Families

| row_id | row family | template treatment |
| --- | --- | --- |
| `NRP-001` | effective capital services | shared comment anchor in all variants |
| `NRP-002` | investment Euler / Tobin q | shared comment anchor in all variants |
| `NRP-003` | risky capital return | shared comment anchor; SW/GK/BGS interface note only |
| `NRP-004` | consumption Euler and household split | shared comment anchor in all variants |
| `NRP-005` | household direct capital and bond holdings | shared comment anchor; demoted direct-holdings baseline |
| `NRP-006` | resource constraint | shared comment anchor in all variants |
| `NRP-007` | production and marginal product | shared comment anchor in all variants |
| `NRP-008` | price and wage Phillips curves | shared comment anchor in all variants |
| `NRP-009` | capital accumulation / investment shock | shared selected branch `EQ8-A`; retained comparator `EQ8-B` visible |
| `NRP-010` | Fisher equation and deposit funding rate | shared comment anchor in all variants |
| `NRP-011` | bank incentive / loan-supply row with liquidity | shared guard comment: `CBL_EXECUTABLE_CONVENTION_FLAG` |
| `NRP-016` | old-bank net-worth law | shared guard comment with line-64 context only |
| `NRP-017A` | new-bankers net worth, source-favored | shared selected branch `L68-A_BANK_HELD_KB_BB` |
| `NRP-017B` | new-bankers net worth, YAML comparator | retained comparator comment in all variants |
| `NRP-018` | government budget and tax rule | shared comment anchor in all variants |
| `NRP-019` | long-bond return | shared comment anchor in all variants |
| `NRP-020` | capital and bond market clearing with QE | shared comment anchor; holder distinction support only |
| `NRP-021` | flex-price/wage block and output gap | shared source-static comment; runtime not validated |
| `NRP-022` | excess-return and leverage definitions | diagnostic definitions; no runtime claim |
| `NRP-023` | growth-rate measurement helper rows | measurement comment with `QE_OBSERVABLE_MEASUREMENT_FLAG` |
| `NRP-024` | exogenous macro and financial shocks | shock-map comment; `CBL_EXECUTABLE_CONVENTION_FLAG` retained |
| `NRP-025` | aggregate QE identity | measurement comment with QE/CBL flags |
| `NRP-026` | notional monetary policy rule | source-static comment with `OBC_ZLB_NO_RUN_GUARD` |
| `NRP-027` | QE feedback rules | measurement/method-boundary comment |
| `NRP-028` | OBC/ZLB constraint row | method guard comment only |
| `NRP-029` | observable equations | measurement-layer comment only |

## Line-64 Quarantine Rows

| row_id | template treatment |
| --- | --- |
| `NRP-012` | comment must cite selected L64 branch plus retained alternatives |
| `NRP-013` | comment must cite selected L64 branch plus retained alternatives |
| `NRP-014` | comment must cite selected L64 branch plus retained alternatives |
| `NRP-015A` | selected only in `VAR-L64A`; retained in `VAR-BASE-C` and `VAR-L64B` |
| `NRP-015B` | selected only in `VAR-L64B`; retained in `VAR-BASE-C` and `VAR-L64A` |
| `NRP-015C` | selected only in `VAR-BASE-C`; retained in `VAR-L64A` and `VAR-L64B` |

## Variant-Specific Comment Map

| variant | selected line-64 row | retained line-64 rows | required dependency-row note |
| --- | --- | --- | --- |
| `VAR-BASE-C` | `NRP-015C` | `NRP-015A`; `NRP-015B` | `NRP-012`; `NRP-013`; `NRP-014` carry unresolved line-64 metadata |
| `VAR-L64A` | `NRP-015A` | `NRP-015B`; `NRP-015C` | `NRP-012`; `NRP-013`; `NRP-014` carry `L64-A` dependency and retained hazards |
| `VAR-L64B` | `NRP-015B` | `NRP-015A`; `NRP-015C` | `NRP-012`; `NRP-013`; `NRP-014` carry `L64-B` dependency and retained hazards |

## Rejection Conditions

```text
NRP-012_to_NRP-014_without_line64_metadata
NRP-015A_B_C_collapsed_without_branch_label
NRP-017B_missing_from_template_comments
EQ8-B_missing_from_template_comments
CBL_OBC_QE_flags_treated_as_solved_economic_rows
row_comment_map_claimed_as_runtime_readiness
```
