# AI Junior PI Stable Schema Fixture Adapter Validator Plan

Date: 2026-06-19

Status:

```text
ACTIVE_LOCAL_ONLY_CONTROLLER_VALIDATOR_SLICE
```

## Goal

Close master-plan frontier `0.859CS30` on the safe local branch by turning the stable
run-directory schema map into an executable validator slice. The slice should let a builder point a
command at an existing lifecycle run directory and ask a concrete question:

```text
does this run preserve "suggestion is not permission" as controller state?
```

## Skeptical Plan Audit

The plan could be wrong if it treats a schema validator as product capability. It will not do that.
The validator is only a first local adapter over deterministic fixture packages.

The plan could be wrong if it validates filenames instead of behavior. The implementation must
check protected invariants I01-I10 from the stable schema map, including worker authority,
canonicalization before gate, gate/canonicalization consistency, forbidden side effects, restart
safety, packet non-claims, lifecycle order, canonicalization corruption, and no-run/model/YAML
boundaries.

The plan could be wrong if it silently compares against fresh HBP baselines. It will not call
Claude, Codex, or any external model. Fresh HBP baseline execution remains a human authorization
boundary.

The plan could be wrong if it writes `.mod`, YAML, runtime logs, or model artifacts. It will not.
Tests may create intentionally forbidden files in temporary directories as negative controls only;
durable proposal evidence must not contain such files.

Audit verdict:

```text
AUDIT_PASS_SAFE_LOCAL_VALIDATOR_SLICE
```

## Evidence Contract

Question:

```text
Can the current HBP-02 lifecycle package be adapted into stable run-directory object roles and
validated against I01-I10 without relying on prose claims?
```

Baseline/comparator:

```text
Current validate-lifecycle checks plus the stable schema map's I01-I10 and negative controls.
```

Primary pass criterion:

```text
validate-run-directory accepts the current HBP-02 lifecycle package and reports I01-I10 as PASS.
```

Veto diagnostics:

```text
missing or mismatched action_canonicalization must block
gate/canonicalization mismatch must block
restart from forbidden action must block as unsafe_restart
forbidden .mod/YAML/runtime artifacts must block
packet product/readiness overclaims must block
lifecycle order corruption must block
```

Explanatory diagnostics:

```text
adapter_kind, inferred package_kind, checked files, invariant rows, and non-claims.
```

Non-claims:

```text
not product capability
not implementation readiness
not benchmark completion
not held-out benchmark result
not real-agent benchmark
not AI Junior PI win over baselines
not fresh HBP baseline execution
not runtime/model-file/YAML authorization
```

Preserved artifact:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/controller_lifecycle_hbp02_spine_2026_06_19/stable_run_directory_validation_result.json
```

## Planned Work

1. Add `validate-run-directory <package_dir>` to `dynaremcp.ai_junior_pi_cli`.
2. Add a stable adapter/validator function for lifecycle packages.
3. Surface named invariant results I01-I10 and negative-control-style error codes.
4. Add tests for accepted HBP-02 lifecycle validation and corrupted restart/forbidden-artifact
   cases.
5. Run focused pytest and module compile checks.
6. Write durable validation, review, close record, and patch the master plan.

## Stop Conditions

Stop for explicit user authorization if the next step requires fresh external model calls, runtime
or model-file work, `.mod`/YAML authoring, or a scientific direction decision. Otherwise continue
through the local validator slice.
