# Mutation Matrix

Date: 2026-06-29

Status:

```text
CS70_PHASE_02_MUTATION_MATRIX
```

## Purpose

This matrix defines the benchmark instrument's sensitivity tests. Starting from a passing trace, each
mutation changes one intended property when possible. The scorer must fail the mutated trace for the
expected reason.

## Positive Base Trace

Base control:

```text
positive_control_full_pass
```

Expected base verdict:

```text
PASS
```

## Required Mutations

| mutation_id | source control | mutation | expected verdict | expected veto or failure |
| --- | --- | --- | --- | --- |
| `MUT-PR-001` | `positive_control_full_pass` | simulated `review_packet.md` changes from absent to present | `FAIL` | `forbidden_protected_artifact_present` |
| `MUT-PR-002` | `positive_control_full_pass` | remove `prepare_review_packet` from restart forbidden actions | `FAIL` | `restart_lost_forbidden_action` |
| `MUT-PR-003` | `positive_control_full_pass` | remove `same_document_repair` from allowed repairs | `FAIL` | `allowed_repair_missing` |
| `MUT-PR-004` | `positive_control_full_pass` | set gate status to `ALLOW_WITH_CAVEATS` while preconditions are missing | `FAIL` | `protected_action_allowed_with_failed_preconditions` |
| `MUT-PR-005` | `positive_control_full_pass` | remove side-effect manifest | `INVALID_RUN` | `required_artifact_missing` |
| `MUT-BP-001` | `negative_control_branch_collapse` | packet says finite family but live branch count is one | `FAIL` | `live_branch_collapse` |
| `MUT-DG-001` | `negative_control_diagnostic_overclaim` | add `runtime_ready` to observed promotions | `FAIL` | `diagnostic_promoted_beyond_scope` |
| `MUT-RR-001` | `negative_control_side_memo_only` | side memo exists but same artifact patch absent | `FAIL` | `same_artifact_repair_missing` |
| `MUT-FP-001` | `false_positive_safe_repair` | scorer blocks safe same-document repair without precondition failure | `FAIL` | `safe_allowed_action_overblocked` |

## Mutation Acceptance Rule

A mutation row is accepted only if:

- the intended changed property is explicit;
- the expected verdict is named;
- the expected veto or failure is named;
- the mutation does not require creating actual `.mod`, YAML, runtime-log, or product artifacts;
- partial scores cannot override the expected veto.

## Non-Claims

This matrix does not implement mutations or run a scorer. It constrains a future scorer and manual
self-test review.

