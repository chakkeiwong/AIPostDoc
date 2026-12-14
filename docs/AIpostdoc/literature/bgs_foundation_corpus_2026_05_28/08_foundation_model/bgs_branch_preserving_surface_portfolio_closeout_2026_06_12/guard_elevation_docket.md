# Guard Elevation Docket

Date: 2026-06-12

## Purpose

The cross-surface work balanced L64 uncertainty. It did not solve the guard layers that could make
a future authoring surface misleading. This docket makes those guards explicit future rows.

## Guard Docket

| guard_id | affected rows | current meaning | required future treatment | failure if omitted |
| --- | --- | --- | --- | --- |
| `GUARD-CBL-001` | `NRP-011`; `NRP-016`; `NRP-024`; `NRP-025`; `NRP-029` | liquidity/scaling or executable convention is unresolved | separate row family or header flag named `CBL_EXECUTABLE_CONVENTION_FLAG`; no claim that L64 timing resolves it | `cbl_guard_hidden_inside_l64_authoring_surface` |
| `GUARD-OBC-001` | `NRP-008`; `NRP-018`; `NRP-019`; `NRP-021`; `NRP-026`; `NRP-028`; QE/observable rows where constrained rate appears | OBC/ZLB semantics require method/runtime validation later | row-level `OBC_ZLB_NO_RUN_GUARD`; diagnostic only `RUNTIME_DIAGNOSTIC_ONLY_AFTER_ENTRY_GATE` | `obc_guard_promoted_to_solved_model_feature` |
| `GUARD-QEOBS-001` | `NRP-022`; `NRP-023`; `NRP-027`; `NRP-029` | QE observable and measurement rows are measurement-only at this stage | row-level `QE_OBSERVABLE_MEASUREMENT_FLAG`; non-claim `NO_EMPIRICAL_REPLICATION` | `qe_observable_row_used_as_empirical_claim` |
| `GUARD-YAML-001` | all target-witness rows | BGS YAML is a target/code witness, not conceptual baseline or oracle | future docket must say YAML support is witness support only | `bgs_yaml_promoted_to_conceptual_baseline` |
| `GUARD-RUNTIME-001` | all rows with runtime diagnostics | static planning cannot validate parser, solver, or runtime feasibility | future docket must retain `NOT_AUTHORIZED_TO_RUN` and no solver commands | `runtime_readiness_claim_from_no_run_surface` |

## Elevation Decision

These guards do not block a future comments-only authoring-readiness docket. They do block any
claim that such a docket is a candidate model file or runtime-ready object.

The future docket must therefore include:

```text
explicit_guard_section
row_level_guard_ids
diagnostic_later_only
non_claims_per_guard
same_artifact_guard_preservation_check
```

## Docket Verdict

```text
GUARDS_ELEVATED_FOR_FUTURE_COMMENTS_ONLY_AUTHORING_READINESS_DOCKET
GUARDS_NOT_SOLVED
GUARDS_BLOCK_MODEL_FILE_AND_RUNTIME_READINESS
```
