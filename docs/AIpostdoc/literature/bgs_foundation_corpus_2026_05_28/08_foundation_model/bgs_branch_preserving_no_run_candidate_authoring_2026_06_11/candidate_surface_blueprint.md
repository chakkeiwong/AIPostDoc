# Candidate Surface Blueprint

Date: 2026-06-11

## Allowed Surface Type

```text
COMMENTS_AND_TABLES_ONLY_NO_RUN_AUTHORING_SURFACE
```

This blueprint is not a `.mod`, not YAML, not pydsge input, and not executable pseudo-code. It
defines the metadata shape that a future candidate-surface artifact must satisfy before any later
model-file authorization can even be discussed.

## Candidate Surface Header

A future surface must begin with a header equivalent to:

```text
candidate_surface_id: BGS-NR-SURFACE-YYYYMMDD-<BRANCH-VECTOR>
surface_status: COMMENTS_AND_TABLES_ONLY_NO_RUN
baseline_authority: BASELINE-REFRESH-20260611
macro_carrier: AUTH-SW2007-PFEIFER-MACRO
bank_qe_mechanism: AUTH-GK2013-GK2011-BANK-QE
target_witness: AUTH-BGS-PAPER-YAML-WITNESS
primary_line64_for_planning: L64-A_CODE_EULER_NEGATIVE_RD_LAG
primary_line64_status: OFFICIAL_CODE_SUPPORTED_PLANNING_BRANCH_NOT_SOURCE_CERTIFIED
retained_line64: L64-B_PRINTED_C75_POSITIVE_RD_LAG; L64-C_C75_IDENTITY_TIMING_HAZARD
primary_line68: L68-A_BANK_HELD_KB_BB
retained_line68: L68-B_YAML_TOTAL_K_B
primary_eq8: EQ8-A_BGS_SOURCE_YAML_FACTOR
retained_eq8: EQ8-B_SW_PFEIFER_NO_FACTOR
guard_flags: CBL_EXECUTABLE_CONVENTION_FLAG; OBC_ZLB_NO_RUN_GUARD; QE_OBSERVABLE_MEASUREMENT_FLAG
runtime_status: NOT_AUTHORIZED_TO_RUN
authoring_status: NOT_AUTHORIZED_TO_CREATE_EXECUTABLE_MODEL_FILE
```

## Required Row Template

Each future row must be table metadata with this shape:

| required field | example value |
| --- | --- |
| `row_id` | `NRP-015A` |
| `row_family` | banker SDF, YAML/Euler branch |
| `source_authority_id` | `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-OPTION3-SIDECAR` |
| `interface_id` | `IFACE-RATES`; `IFACE-BREAKS` |
| `break_id` | `BREAK-L64-001` |
| `target_witness_id` | `WIT-BGS-L64-C75-YAML64` |
| `branch_status` | `OFFICIAL_CODE_SUPPORTED_PLANNING_BRANCH_NOT_SOURCE_CERTIFIED` |
| `diagnostic_later` | `SOURCE_OR_ERRATUM_SEARCH_IF_BRANCH_REOPENS`; `STATIC_ROW_RESIDUAL_DIAGNOSTIC_IF_AUTHORIZED` |
| `non_claim` | `NO_BGS_CORRECTNESS`; `NO_SINGLETON_BGS_MODEL`; `NO_EXECUTABLE_BGS_MOD` |

## Candidate Branch Families

The next future no-run surfaces, if authorized by a separate plan, may update the older three-world
dossier into v2 metadata:

| future surface | selected L64 | selected L68 | selected EQ8 | required retained branches |
| --- | --- | --- | --- | --- |
| `SURFACE-BASE-C-V2` | `L64-C_C75_IDENTITY_TIMING_HAZARD` | `L68-A_BANK_HELD_KB_BB` | `EQ8-A_BGS_SOURCE_YAML_FACTOR` | `L64-A`; `L64-B`; `L68-B`; `EQ8-B` |
| `SURFACE-L64A-V2` | `L64-A_CODE_EULER_NEGATIVE_RD_LAG` | `L68-A_BANK_HELD_KB_BB` | `EQ8-A_BGS_SOURCE_YAML_FACTOR` | `L64-B`; `L64-C`; `L68-B`; `EQ8-B` |
| `SURFACE-L64B-V2` | `L64-B_PRINTED_C75_POSITIVE_RD_LAG` | `L68-A_BANK_HELD_KB_BB` | `EQ8-A_BGS_SOURCE_YAML_FACTOR` | `L64-A`; `L64-C`; `L68-B`; `EQ8-B` |

## Forbidden Content

```text
var declarations
parameters declarations
calibration assignments
model equations
YAML key-value replacements
pydsge commands
Dynare commands
solver or estimation commands
claims that a branch is corrected or final
claims that a runtime has validated the candidate
```

## Blueprint Verdict

```text
CANDIDATE_SURFACE_BLUEPRINT_READY_FOR_FUTURE_SEPARATE_PLAN
MODEL_FILE_AUTHORING_REMAINS_BLOCKED
```
