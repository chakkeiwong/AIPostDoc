# Sidecar Synchronization Report

Date: 2026-06-13

## Verdict

```text
SIDECARS_SYNCHRONIZED_FOR_PARSER_ENTRY_REQUEST_WITH_LIMITS
NO_BRANCH_OR_GUARD_DELETION_FOUND
```

## Branch Survival

| item | expected status | static status |
| --- | --- | --- |
| `L64-A_CODE_EULER_NEGATIVE_RD_LAG` | active planning branch in `.mod` | present in header and `NRP-015A` |
| `L64-B_PRINTED_C75_POSITIVE_RD_LAG` | retained stress branch in sidecar | present in branch sidecar |
| `L64-C_C75_IDENTITY_TIMING_HAZARD` | retained fallback branch in sidecar | present in branch sidecar |
| `L68-A_BANK_HELD_KB_BB` | active planning branch in `.mod` | present in header and `NRP-017A` |
| `L68-B_YAML_TOTAL_K_B` | retained comparator in sidecar | present in branch sidecar |
| `EQ8-A_BGS_SOURCE_YAML_FACTOR` | active planning branch in `.mod` | present in header and `NRP-009` sticky/flex rows |
| `EQ8-B_SW_PFEIFER_NO_FACTOR` | retained comparator in sidecar | present in branch sidecar |

## Guard Survival

| guard | static status |
| --- | --- |
| `CBL_EXECUTABLE_CONVENTION_FLAG` | present in `.mod`, guard sidecar, row sidecar, CBL ledger |
| `OBC_ZLB_NO_RUN_GUARD` | present in `.mod`, guard sidecar, row sidecar |
| `QE_OBSERVABLE_MEASUREMENT_FLAG` | present in `.mod`, guard sidecar, row sidecar |
| `YAML_AS_TARGET_WITNESS_NOT_ORACLE` | present in `.mod` header and guard sidecar |
| `RUNTIME_NO_RUN_BOUNDARY` | present in `.mod` header and guard sidecar |

## Sidecar Limits

The sidecars are synchronized enough to request parser/preprocessor entry. They do not certify
branch truth, CBL scaling, OBC/ZLB method semantics, QE measurement validity, runtime readiness, or
BGS correctness.
