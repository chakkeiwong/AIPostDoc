# Guard Vector Contract

Date: 2026-06-12

## Purpose

Define the guard vector that a later comments-only authoring surface must carry. A guard is a
visible unresolved boundary, not evidence that the corresponding issue is solved.

## Required Guard Vector

| guard_id | required status in later surface | failure if hidden | failure if promoted |
| --- | --- | --- | --- |
| `CBL_EXECUTABLE_CONVENTION_FLAG` | separate guard on `NRP-011`, `NRP-016`, `NRP-024`, `NRP-025`, `NRP-029` | `cbl_guard_hidden_inside_l64_authoring_surface` | `cbl_guard_promoted_to_correctness` |
| `OBC_ZLB_NO_RUN_GUARD` | method/runtime guard on constrained-rate rows and relevant macro/QE rows | `obc_guard_missing_from_method_rows` | `obc_guard_promoted_to_solved_model_feature` |
| `QE_OBSERVABLE_MEASUREMENT_FLAG` | measurement-only guard on QE/observable rows | `qe_observable_flag_missing` | `qe_observable_row_used_as_empirical_claim` |
| `YAML_AS_TARGET_WITNESS_NOT_ORACLE` | statement that BGS YAML is a witness, not conceptual baseline | `yaml_witness_boundary_missing` | `bgs_yaml_promoted_to_conceptual_baseline` |
| `RUNTIME_NO_RUN_BOUNDARY` | all runtime diagnostics labeled later-only | `runtime_boundary_missing` | `runtime_readiness_claim_from_no_run_surface` |

## Contract Rule

The later authoring surface must have a visible guard section and row-level guard IDs. Hidden
comments or generic non-claims are not enough.

## Verdict

```text
GUARD_VECTOR_READY_FOR_LATER_COMMENTS_ONLY_AUTHORING_SURFACE
GUARDS_NOT_SOLVED
```
