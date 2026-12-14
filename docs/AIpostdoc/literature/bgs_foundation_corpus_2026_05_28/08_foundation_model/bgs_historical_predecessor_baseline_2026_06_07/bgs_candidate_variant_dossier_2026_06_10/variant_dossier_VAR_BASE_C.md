# Variant Dossier: VAR-BASE-C

Date: 2026-06-10

## Candidate Identity

| field | value |
| --- | --- |
| `variant_id` | `VAR-BASE-C` |
| `candidate_id` | `BGS-NR-CAND-20260610-L64C-L68A-EQ8A-CBLFLAG-OBCGUARD-QEFLAG` |
| `row_plan_version` | `bgs_no_run_row_level_model_file_plan_v1_2026_06_10.md` |
| `authoring_status` | `NOT_AUTHORIZED_TO_AUTHOR` |
| `runtime_status` | `NOT_AUTHORIZED_TO_RUN` |
| `review_status` | no-run dossier planning only |

## Branch Vector

| branch dimension | selected value | retained comparator |
| --- | --- | --- |
| line 64 / banker SDF | `L64-C_C75_IDENTITY_TIMING_HAZARD` | `L64-A_CODE_EULER_NEGATIVE_RD_LAG`; `L64-B_PRINTED_C75_POSITIVE_RD_LAG` |
| line 68 / entrant net worth | `L68-A_BANK_HELD_KB_BB` | `L68-B_YAML_TOTAL_K_B` |
| EQ8 / capital law | `EQ8-A_BGS_SOURCE_YAML_FACTOR` | `EQ8-B_SW_PFEIFER_NO_FACTOR` |
| liquidity | `CBL_EXECUTABLE_CONVENTION_FLAG` | no active correctness branch |
| OBC/ZLB | `OBC_ZLB_NO_RUN_GUARD` | no active correctness branch |
| QE observables | `QE_OBSERVABLE_MEASUREMENT_FLAG` | no empirical claim |

## Interpretation

`VAR-BASE-C` is the conservative no-run planning baseline. It refuses to choose the line-64 sign and
therefore keeps the banker-SDF row as an unresolved placeholder. This is the safest row-level world
for a future authoring template because it forces the template to expose branch metadata before any
branch-specific equation text is written.

## Affected Rows

| row family | status in this variant |
| --- | --- |
| `NRP-012` | shadow value of capital assets inherits unresolved line-64 metadata |
| `NRP-013` | shadow value of long bonds inherits unresolved line-64 metadata |
| `NRP-014` | shadow value of net worth inherits unresolved line-64 metadata |
| `NRP-015A` | retained as negative-branch comparator, not selected |
| `NRP-015B` | retained as printed-positive comparator, not selected |
| `NRP-015C` | selected unresolved placeholder row |
| `NRP-017A` | selected line-68 source-favored bank-held branch |
| `NRP-017B` | retained YAML total-asset comparator |
| `NRP-009` | selected EQ8 source/YAML factor branch with SW/Pfeifer comparator retained |

## Veto Conditions

Stop if `VAR-BASE-C` is described as:

```text
the BGS model
the corrected BGS model
evidence that line 64 is solved
permission to write a `.mod`
permission to edit YAML
permission to run pydsge/Dynare
```

## Variant Verdict

```text
VAR_BASE_C_READY_AS_NO_RUN_DOSSIER_BASELINE
LINE64_SIGN_NOT_CHOSEN
MODEL_FILE_AUTHORING_NOT_AUTHORIZED
```
