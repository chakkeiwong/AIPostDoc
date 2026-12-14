# Future Authoring Sidecar

Date: 2026-06-10

Artifact class:

```text
future_model_authoring_sidecar_non_executable
```

## Candidate Authoring Status

```text
REAL_MODEL_FILE_AUTHORING_BLOCKED_NOW
COMMENTS_ONLY_OR_SIDECAR_METADATA_READY
```

## Primary Future Candidate

| field | value |
| --- | --- |
| `candidate_id` | `BGS-FUTURE-CAND-20260610-L64A-L68A-EQ8A-CBLFLAG-OBCGUARD-QEFLAG` |
| `candidate_status` | `future_authoring_sidecar_only` |
| `row_plan_version` | `bgs_no_run_row_level_model_file_plan_v1_2026_06_10.md` |
| `selected_L64_branch` | `L64-A_CODE_EULER_NEGATIVE_RD_LAG` |
| `selected_L64_branch_status` | `official_public_code_supported_planning_branch_not_source_certified` |
| `retained_L64_branches` | `L64-B_PRINTED_C75_POSITIVE_RD_LAG`; `L64-C_C75_IDENTITY_TIMING_HAZARD` |
| `selected_L68_branch` | `L68-A_BANK_HELD_KB_BB` |
| `retained_L68_branches` | `L68-B_YAML_TOTAL_K_B` |
| `selected_EQ8_branch` | `EQ8-A_BGS_SOURCE_YAML_FACTOR` |
| `retained_EQ8_branches` | `EQ8-B_SW_PFEIFER_NO_FACTOR` |
| `guard_flags` | `CBL_EXECUTABLE_CONVENTION_FLAG`; `OBC_ZLB_NO_RUN_GUARD`; `QE_OBSERVABLE_MEASUREMENT_FLAG` |
| `authoring_status` | `NOT_AUTHORIZED_TO_AUTHOR_MODEL_FILE` |
| `runtime_status` | `NOT_AUTHORIZED_TO_RUN` |

## Required Source Provenance

| provenance_id | required anchor |
| --- | --- |
| `O3-SRC-001` | `bgs_line64_external_source_erratum_retrieval_2026_06_10/external_witness_registry.md` |
| `O3-SRC-002` | `bgs_line64_external_source_erratum_retrieval_2026_06_10/branch_consequence_update.md` |
| `O3-SRC-003` | `bgs_option3_branch_preserving_model_runtime_entry_gate_2026_06_10/branch_preservation_contract.md` |
| `O3-SRC-004` | `bgs_no_run_row_level_model_file_plan_v1_2026_06_10.md` |
| `O3-SRC-005` | `bgs_candidate_variant_dossier_2026_06_10/variant_dossier_VAR_L64A.md` |

## Future Model-File Authoring Prerequisites

A future authoring plan must satisfy:

| prerequisite | required state |
| --- | --- |
| row coverage | every equation row maps to an `NRP-*` row or a reviewed new row |
| branch metadata | selected and retained branches are embedded in file header comments and sidecar |
| line-64 quarantine | `NRP-012` through `NRP-015C` carry all `L64-A/B/C` consequences |
| comparator retention | `L68-B` and `EQ8-B` remain visible |
| guard retention | `CBL`, OBC/ZLB, and QE/measurement flags remain visible |
| review | sidecar and candidate artifact receive bounded review before any runtime |
| runtime contract | parse/smoke commands are named with exact stop conditions |

## Stop Conditions

Stop before authoring a real model file if:

```text
any retained branch is omitted
candidate name omits branch vector
runtime status is anything stronger than NOT_AUTHORIZED_TO_RUN
official code is called source truth
line 64 is described as solved
YAML edit is described as correction
```

## Sidecar Verdict

```text
FUTURE_AUTHORING_BRANCH_VECTOR_READY
REAL_MODEL_FILE_AUTHORING_STILL_BLOCKED
RUNTIME_STILL_BLOCKED
```

