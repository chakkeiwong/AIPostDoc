# Fixable Plan Blocker Result Template

Artifact class:

```text
fixable_plan_blocker_result
```

This result closes a fixable plan blocker repair. It is not product, BGS, thesis, implementation,
proposal, Snapshot, runtime, or model acceptance.

## Blocker Summary

Blocker ID:

Repair plan path:

What was wrong:

Why it was locally fixable:

Severity:

```text
minor_fixable | material_fixable | major_or_repeated | not_fixable_locally
```

## Repair Applied

Patched files:

Visible repair summary:

Diff or line references:

## Review Rounds

Review required?

```text
yes | no
```

Review-unavailable certificate path, if applicable:

| round | prompt path | reviewer | verdict | Codex response path |
| --- | --- | --- | --- | --- |
| | | | | |

Round cap:

```text
5
```

Round-cap status:

```text
within_cap | exhausted_stop_required | not_applicable_minor
```

## Focused Checks

| check | command or inspection | result | evidence |
| --- | --- | --- | --- |
| | | `PASS | BLOCK` | |

## Meeting Escalation

Meeting docket required?

```text
yes | no
```

Meeting docket path or waiver reason:

## Decision Table

| field | verdict |
| --- | --- |
| blocker repaired | `PASS | BLOCK` |
| severity handled correctly | `PASS | BLOCK` |
| review discipline satisfied | `PASS | BLOCK` |
| focused checks passed | `PASS | BLOCK` |
| human decision boundary respected | `PASS | BLOCK` |
| non-claims preserved | `PASS | BLOCK` |
| next frontier authorized | |

## Failure Labels

Use every applicable label:

```text
fixable_plan_blocker_routine_missing
stale_plan_pointer_executed_without_repair_plan
plan_repair_applied_without_visible_result
material_plan_blocker_repaired_without_review
fixable_blocker_severity_missing
focused_checks_missing_after_plan_repair
claude_review_round_cap_missing
same_blocker_exceeded_five_review_rounds_without_stop
major_repeated_blocker_missing_meeting_docket
fixable_blocker_used_to_cross_human_decision_boundary
```

## Non-Claims

This result does not certify:

- BGS correctness;
- product capability;
- implementation readiness;
- thesis progress;
- proposal acceptance;
- Snapshot authorization;
- executable/runtime/model readiness.

## Next Frontier

Exact next frontier:
