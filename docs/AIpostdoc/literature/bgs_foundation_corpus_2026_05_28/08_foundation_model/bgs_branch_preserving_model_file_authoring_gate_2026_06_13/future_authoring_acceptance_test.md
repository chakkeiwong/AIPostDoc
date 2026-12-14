# Future Authoring Acceptance Test

Date: 2026-06-13

## Purpose

Define what a future first model-file drafting package must satisfy if the PI separately
authorizes authoring.

## Acceptance Rows

| check_id | required evidence | pass condition |
| --- | --- | --- |
| `AFG-001` | explicit human authorization for first drafting | future plan names allowed file targets and states no runtime |
| `AFG-002` | artifact-shape compliance | uses `SHAPE-1_PRIMARY_L64A_FIRST_DRAFT_WITH_MANDATORY_BRANCH_AND_GUARD_SIDECARS` or records a new reviewed reason |
| `AFG-003` | branch portfolio sidecar | L64A/B/C, L68A/B, EQ8A/B all present with statuses |
| `AFG-004` | row coverage sidecar | NRP row families `COV-MACRO-001` through `COV-QEOBS-001` covered |
| `AFG-005` | metadata schema | every row family has source authority, interface, branch/guard ID, witness, diagnostic, and non-claim |
| `AFG-006` | CBL unit ledger | every `cbl` occurrence is classified as level, GDP ratio, percentage, or parser-scaled token |
| `AFG-007` | OBC/ZLB no-run boundary | constrained-rate rows have method guard and no runtime claim |
| `AFG-008` | QE observable boundary | measurement rows carry no data/likelihood/posterior claim |
| `AFG-009` | YAML boundary | YAML is target/code witness, not oracle |
| `AFG-010` | no runtime | no pydsge, Dynare, parser, solver, likelihood, posterior, MCMC/HMC, or empirical command |
| `AFG-011` | local review | same-artifact review checks branch deletion, guard hiding, and syntax/runtime drift |
| `AFG-012` | stop handoff | close record says exactly what remains forbidden and what later runtime gate would require |

## Automatic Rejection Labels

```text
authoring_started_without_human_authorization
shape1_sidecars_missing
line64_branch_portfolio_missing
line68_or_eq8_comparator_missing
row_coverage_sidecar_missing
cbl_unit_ledger_missing
obc_runtime_boundary_missing
qe_measurement_boundary_missing
yaml_promoted_to_oracle
runtime_started_during_authoring
candidate_file_claimed_corrected_model
```

## Acceptance Test Verdict

```text
FUTURE_AUTHORING_ACCEPTANCE_TEST_DEFINED
CURRENT_PACKAGE_DOES_NOT_CREATE_MODEL_FILE
```

