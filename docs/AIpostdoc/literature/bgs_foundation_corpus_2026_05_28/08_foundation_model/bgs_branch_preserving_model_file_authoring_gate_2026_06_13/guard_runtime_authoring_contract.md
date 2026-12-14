# Guard And Runtime Authoring Contract

Date: 2026-06-13

## Guard Contract

| guard | future first-draft treatment | future diagnostic | forbidden claim |
| --- | --- | --- | --- |
| `CBL_EXECUTABLE_CONVENTION_FLAG` | every `cbl` row must carry a CBL unit ledger entry | level/GDP-ratio/parser-scaling check before runtime | executable CBL scaling solved |
| `OBC_ZLB_NO_RUN_GUARD` | constrained-rate rows are guarded metadata only | separate runtime evidence contract before pydsge/Dynare | OBC/ZLB runtime validated |
| `QE_OBSERVABLE_MEASUREMENT_FLAG` | QE/observable rows are measurement-facing | data/measurement consistency check before empirical work | empirical replication |
| `YAML_AS_TARGET_WITNESS_NOT_ORACLE` | YAML may guide target witness alignment only | compare source/paper/YAML/derivation witnesses separately | YAML is source truth |
| `RUNTIME_NO_RUN_BOUNDARY` | no parser, solver, likelihood, posterior, or runtime | separate runtime authorization and evidence contract | runtime readiness |

## Future First-Draft Header Requirements

If a future package is separately authorized to create a `.mod`, the first draft must have adjacent
sidecar metadata, not just comments in code. The sidecar must state:

```text
runtime_status = NOT_AUTHORIZED_TO_RUN
yaml_status = TARGET_WITNESS_NOT_ORACLE
branch_truth_status = NOT_CERTIFIED
authoring_status = FIRST_DRAFT_ONLY
empirical_status = NO_DATA_OR_LIKELIHOOD_CLAIM
```

## Runtime Evidence Contract For Later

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

## Contract Verdict

```text
GUARD_RUNTIME_AUTHORING_CONTRACT_READY
FIRST_DRAFT_AUTHORING_DOES_NOT_AUTHORIZE_RUNTIME
```

