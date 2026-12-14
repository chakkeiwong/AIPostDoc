# BGS Branch Quarantine Rules

Date: 2026-06-10

## Purpose

These rules prevent candidate-world planning from collapsing unresolved BGS branches into a fake
singleton model.

## Quarantine Rules

| rule_id | rule | failure label |
| --- | --- | --- |
| `BQ-001` | Every candidate name must include `L64*`, `L68*`, and `EQ8*` branch codes. | `candidate_name_missing_branch_vector` |
| `BQ-002` | `L64A` may be called leading/plausible, never certified. | `l64a_overclaimed_as_certified` |
| `BQ-003` | `L64B` may not be deleted while C.75 remains a source/layout hazard. | `printed_c75_branch_erased` |
| `BQ-004` | `L64C` must remain available when no sign decision is licensed. | `unresolved_line64_placeholder_removed` |
| `BQ-005` | `L68A` may be source-favored, but `L68B` YAML comparator must remain visible. | `line68_yaml_comparator_erased` |
| `BQ-006` | `EQ8A` may be source-favored, but `EQ8B` SW/Pfeifer comparator must remain visible. | `eq8_sw_code_comparator_erased` |
| `BQ-007` | `CBL_EXECUTABLE_CONVENTION_FLAG` must appear on liquidity rows until parser/runtime scaling is explicitly authorized and checked. | `cbl_scaling_treated_as_solved` |
| `BQ-008` | `OBC_ZLB_NO_RUN_GUARD` must appear on constrained-rate/method rows. | `obc_method_guard_erased` |
| `BQ-009` | QE/observable rows must carry measurement-only status unless an empirical plan is separately authorized. | `measurement_rows_promoted_to_empirical_evidence` |
| `BQ-010` | Review acceptance can approve planning discipline only, not BGS correctness. | `review_acceptance_misused_as_model_certification` |

## Candidate Collapse Test

Reject any future candidate artifact if this sentence could be written from it:

```text
This is the corrected BGS model.
```

The allowed sentence is:

```text
This is a named no-run candidate world with explicit branch choices and unresolved hazards.
```

## Non-Claims

```text
NO_SINGLETON_BGS_MODEL
NO_CORRECTED_BGS_MODEL
NO_EXECUTABLE_BGS_MOD
NO_DYNARE_RUNTIME_VALIDATION
NO_PYDSGE_RUNTIME_VALIDATION
NO_EMPIRICAL_REPLICATION
NO_THESIS_PROGRESS_OR_FINAL_PDF_CLAIM
NO_YAML_EDIT_AUTHORIZED
NO_PRODUCT_CAPABILITY_CLAIM
NO_IMPLEMENTATION_READINESS_CLAIM
NO_FUNDING_PANEL_READINESS_CLAIM
```
