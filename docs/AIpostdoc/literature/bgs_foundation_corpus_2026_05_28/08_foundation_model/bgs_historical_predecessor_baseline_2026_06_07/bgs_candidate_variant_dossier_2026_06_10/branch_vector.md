# Branch Vector Sidecar

Date: 2026-06-10

## Required Branch Dimensions

Every dossier world must include:

```text
one L64 branch
one L68 branch
one EQ8 branch
CBL flag
OBC/ZLB guard
QE measurement flag
```

## First Dossier Worlds

| variant_id | candidate_id | selected L64 | selected L68 | selected EQ8 | retained branches |
| --- | --- | --- | --- | --- | --- |
| `VAR-BASE-C` | `BGS-NR-CAND-20260610-L64C-L68A-EQ8A-CBLFLAG-OBCGUARD-QEFLAG` | `L64-C_C75_IDENTITY_TIMING_HAZARD` | `L68-A_BANK_HELD_KB_BB` | `EQ8-A_BGS_SOURCE_YAML_FACTOR` | `L64-A`; `L64-B`; `L68-B`; `EQ8-B` |
| `VAR-L64A` | `BGS-NR-CAND-20260610-L64A-L68A-EQ8A-CBLFLAG-OBCGUARD-QEFLAG` | `L64-A_CODE_EULER_NEGATIVE_RD_LAG` | `L68-A_BANK_HELD_KB_BB` | `EQ8-A_BGS_SOURCE_YAML_FACTOR` | `L64-B`; `L64-C`; `L68-B`; `EQ8-B` |
| `VAR-L64B` | `BGS-NR-CAND-20260610-L64B-L68A-EQ8A-CBLFLAG-OBCGUARD-QEFLAG` | `L64-B_PRINTED_C75_POSITIVE_RD_LAG` | `L68-A_BANK_HELD_KB_BB` | `EQ8-A_BGS_SOURCE_YAML_FACTOR` | `L64-A`; `L64-C`; `L68-B`; `EQ8-B` |

## Branch Meaning

| branch_id | meaning | dossier role |
| --- | --- | --- |
| `L64-A_CODE_EULER_NEGATIVE_RD_LAG` | YAML/Euler negative lagged deposit-rate branch | leading no-run hypothesis, uncertified |
| `L64-B_PRINTED_C75_POSITIVE_RD_LAG` | printed-positive C.75 branch | source-hazard stress branch |
| `L64-C_C75_IDENTITY_TIMING_HAZARD` | unresolved sign placeholder | conservative dossier baseline |
| `L68-A_BANK_HELD_KB_BB` | new bankers start from bank-held `Kb` and `Bb` | selected source-favored planning branch |
| `L68-B_YAML_TOTAL_K_B` | new bankers start from total `k` and `b` | retained YAML comparator |
| `EQ8-A_BGS_SOURCE_YAML_FACTOR` | BGS source/YAML capital-law factor | selected source-favored planning branch |
| `EQ8-B_SW_PFEIFER_NO_FACTOR` | SW/Pfeifer executable no-factor comparator | retained executable comparator |
| `CBL_EXECUTABLE_CONVENTION_FLAG` | liquidity scaling/parser convention unresolved | guard, not correctness evidence |
| `OBC_ZLB_NO_RUN_GUARD` | constrained-rate method/runtime unresolved | guard, not correctness evidence |
| `QE_OBSERVABLE_MEASUREMENT_FLAG` | QE/observable rows remain measurement-only | no empirical claim |

## Collapse Guard

The dossier fails if any later summary can reduce these worlds to:

```text
the BGS model
```

The allowed description is:

```text
three named no-run line-64 candidate worlds with retained comparator branches
```
