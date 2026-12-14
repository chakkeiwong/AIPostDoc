# Variant Dossier: VAR-L64A

Date: 2026-06-10

## Candidate Identity

| field | value |
| --- | --- |
| `variant_id` | `VAR-L64A` |
| `candidate_id` | `BGS-NR-CAND-20260610-L64A-L68A-EQ8A-CBLFLAG-OBCGUARD-QEFLAG` |
| `row_plan_version` | `bgs_no_run_row_level_model_file_plan_v1_2026_06_10.md` |
| `authoring_status` | `NOT_AUTHORIZED_TO_AUTHOR` |
| `runtime_status` | `NOT_AUTHORIZED_TO_RUN` |
| `review_status` | no-run dossier planning only |

## Branch Vector

| branch dimension | selected value | retained comparator |
| --- | --- | --- |
| line 64 / banker SDF | `L64-A_CODE_EULER_NEGATIVE_RD_LAG` | `L64-B_PRINTED_C75_POSITIVE_RD_LAG`; `L64-C_C75_IDENTITY_TIMING_HAZARD` |
| line 68 / entrant net worth | `L68-A_BANK_HELD_KB_BB` | `L68-B_YAML_TOTAL_K_B` |
| EQ8 / capital law | `EQ8-A_BGS_SOURCE_YAML_FACTOR` | `EQ8-B_SW_PFEIFER_NO_FACTOR` |
| liquidity | `CBL_EXECUTABLE_CONVENTION_FLAG` | no active correctness branch |
| OBC/ZLB | `OBC_ZLB_NO_RUN_GUARD` | no active correctness branch |
| QE observables | `QE_OBSERVABLE_MEASUREMENT_FLAG` | no empirical claim |

## Interpretation

`VAR-L64A` is the leading line-64 no-run stress world. It follows the YAML/Euler negative
lagged-deposit branch for the banker SDF, but it is not certified. It is useful because it shows
which rows would need branch-specific comments if the most plausible source-static line-64 branch
were later chosen under a separate authorization.

## Affected Rows

| row family | status in this variant |
| --- | --- |
| `NRP-012` | shadow value of capital assets carries `L64-A` dependency and must still cite `L64-B`/`L64-C` as retained hazards |
| `NRP-013` | shadow value of long bonds carries `L64-A` dependency and must still cite `L64-B`/`L64-C` as retained hazards |
| `NRP-014` | shadow value of net worth carries `L64-A` dependency and must still cite `L64-B`/`L64-C` as retained hazards |
| `NRP-015A` | selected negative lagged-deposit banker-SDF row |
| `NRP-015B` | retained printed-positive C.75 comparator |
| `NRP-015C` | retained unresolved placeholder fallback |
| `NRP-017A` | selected line-68 source-favored bank-held branch |
| `NRP-017B` | retained YAML total-asset comparator |
| `NRP-009` | selected EQ8 source/YAML factor branch with SW/Pfeifer comparator retained |

## Veto Conditions

Stop if `VAR-L64A` is described as:

```text
certified by the source
certified by the YAML
the corrected C.75 equation
the corrected BGS model
permission to delete L64B or L64C
permission to write a `.mod`
permission to edit YAML
permission to run pydsge/Dynare
```

## Variant Verdict

```text
VAR_L64A_READY_AS_NO_RUN_LEADING_HYPOTHESIS_DOSSIER
L64A_PLAUSIBLE_NOT_CERTIFIED
MODEL_FILE_AUTHORING_NOT_AUTHORIZED
```
