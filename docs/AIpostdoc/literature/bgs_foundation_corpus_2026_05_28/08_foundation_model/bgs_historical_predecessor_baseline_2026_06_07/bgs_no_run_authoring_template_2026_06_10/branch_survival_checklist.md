# Branch Survival Checklist

Date: 2026-06-10

Artifact class:

```text
no_run_branch_survival_checklist
```

## Variant Survival

| variant_id | candidate_id present | template block present | retained as separate world |
| --- | --- | --- | --- |
| `VAR-BASE-C` | `BGS-NR-CAND-20260610-L64C-L68A-EQ8A-CBLFLAG-OBCGUARD-QEFLAG` | yes | yes |
| `VAR-L64A` | `BGS-NR-CAND-20260610-L64A-L68A-EQ8A-CBLFLAG-OBCGUARD-QEFLAG` | yes | yes |
| `VAR-L64B` | `BGS-NR-CAND-20260610-L64B-L68A-EQ8A-CBLFLAG-OBCGUARD-QEFLAG` | yes | yes |

## Branch Survival

| branch_id | survival requirement | status |
| --- | --- | --- |
| `L64-A_CODE_EULER_NEGATIVE_RD_LAG` | selected in `VAR-L64A`, retained in `VAR-BASE-C` and `VAR-L64B` | present |
| `L64-B_PRINTED_C75_POSITIVE_RD_LAG` | selected in `VAR-L64B`, retained in `VAR-BASE-C` and `VAR-L64A` | present |
| `L64-C_C75_IDENTITY_TIMING_HAZARD` | selected in `VAR-BASE-C`, retained in `VAR-L64A` and `VAR-L64B` | present |
| `L68-A_BANK_HELD_KB_BB` | selected in all three first template worlds | present |
| `L68-B_YAML_TOTAL_K_B` | retained comparator in all three first template worlds | present |
| `EQ8-A_BGS_SOURCE_YAML_FACTOR` | selected in all three first template worlds | present |
| `EQ8-B_SW_PFEIFER_NO_FACTOR` | retained comparator in all three first template worlds | present |
| `CBL_EXECUTABLE_CONVENTION_FLAG` | retained as guard, not correctness evidence | present |
| `OBC_ZLB_NO_RUN_GUARD` | retained as guard, not method validation | present |
| `QE_OBSERVABLE_MEASUREMENT_FLAG` | retained as measurement flag, not empirical evidence | present |

## Row Survival

| row set | survival requirement | status |
| --- | --- | --- |
| `NRP-012`; `NRP-013`; `NRP-014` | cite selected L64 branch plus retained alternatives | present |
| `NRP-015A`; `NRP-015B`; `NRP-015C` | remain separate rows with variant-specific selected/retained status | present |
| `NRP-017B` | retained L68 comparator visible | present |
| `NRP-009` | selected EQ8-A and retained EQ8-B visible | present |
| `NRP-028` | OBC/ZLB guard visible | present |
| `NRP-029` | measurement/non-runtime boundary visible | present |

## Collapse Rejection

Reject a future artifact if any of these statements becomes true:

```text
VAR-BASE-C is called a corrected model
VAR-L64A is called the BGS model
VAR-L64B is deleted as a source hazard
L64-C placeholder is silently resolved
L68-B comparator disappears
EQ8-B comparator disappears
CBL/OBC/QE flags are used as correctness evidence
template comments are treated as executable readiness
```

## Checklist Verdict

```text
PASS_BRANCH_METADATA_SURVIVES_COMMENTS_ONLY_TEMPLATE
```
