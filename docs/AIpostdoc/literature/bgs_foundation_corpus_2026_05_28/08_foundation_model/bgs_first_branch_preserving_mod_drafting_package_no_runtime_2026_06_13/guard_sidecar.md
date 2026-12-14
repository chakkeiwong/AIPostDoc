# Guard Sidecar

Date: 2026-06-13

## Guard Header

```text
runtime_status = NOT_AUTHORIZED_TO_RUN
yaml_status = TARGET_WITNESS_NOT_ORACLE
branch_truth_status = NOT_CERTIFIED
authoring_status = FIRST_DRAFT_ONLY
empirical_status = NO_DATA_OR_LIKELIHOOD_CLAIM
```

## Guard Matrix

| guard | first-draft treatment | draft locations | diagnostic before promotion | forbidden claim |
| --- | --- | --- | --- | --- |
| `CBL_EXECUTABLE_CONVENTION_FLAG` | carry every liquidity occurrence with unit ambiguity visible | `NRP-011`; `NRP-016`; `NRP-024`; `NRP-025`; `NRP-029` comments | level/GDP-ratio/parser-scaling review before any runtime | executable CBL scaling solved |
| `OBC_ZLB_NO_RUN_GUARD` | represent YAML constraint row as guarded placeholder only | `NRP-026`; `NRP-027`; `NRP-028`; `NRP-029` comments | separate OBC/ZLB method semantics and runtime evidence contract | OBC/ZLB runtime validated |
| `QE_OBSERVABLE_MEASUREMENT_FLAG` | keep QE rows measurement-facing with no data claim | `NRP-023`; `NRP-025`; `NRP-027`; `NRP-029` comments | observable/data/measurement contract before empirical work | empirical replication |
| `YAML_AS_TARGET_WITNESS_NOT_ORACLE` | use YAML as target/code witness, not source truth | whole draft; especially YAML-transliterated rows | compare paper, derivation, YAML, and code witnesses separately | YAML is oracle |
| `RUNTIME_NO_RUN_BOUNDARY` | no parser, solver, likelihood, posterior, or runtime command | whole package | separate runtime authorization and evidence contract | runtime readiness |

## Later Runtime Evidence Contract Required

No runtime may start until a later plan states:

```text
exact_candidate_artifact
runtime_environment
command_class
baseline_or_comparator
primary_pass_fail_criterion
veto_diagnostics
explanatory_diagnostics
artifact_preserving_result
what_will_not_be_concluded
```

## Guard Non-Claims

```text
NO_DYNARE_RUNTIME_VALIDATION
NO_PYDSGE_RUNTIME_VALIDATION
NO_PARSER_VALIDATION
NO_SOLVER_VALIDATION
NO_STEADY_STATE_OR_RESIDUAL_VALIDATION
NO_LIKELIHOOD_OR_POSTERIOR_VALIDATION
NO_EMPIRICAL_REPLICATION
NO_EXECUTABLE_READINESS_CLAIM
```
