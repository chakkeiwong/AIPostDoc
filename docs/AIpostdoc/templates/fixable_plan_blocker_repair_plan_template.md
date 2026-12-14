# Fixable Plan Blocker Repair Plan Template

Artifact class:

```text
fixable_plan_blocker_repair_plan
```

Use when a plan, master-program row, close-record frontier, or review surface is stale, wrong,
missing, or internally inconsistent, and the issue appears locally fixable without crossing a
human/PI decision boundary.

## Blocker Identity

Blocker ID:

Date:

Triggering observation:

Stale/wrong surface:

Contradicting live evidence:

Tempting action if unrepaired:

## Severity

Choose one:

```text
minor_fixable
material_fixable
major_or_repeated
not_fixable_locally
```

Rationale:

Human decision boundary crossed?

```text
yes | no
```

If yes, stop and write a true-blocker result instead of repairing locally.

## Evidence Contract

| field | value |
| --- | --- |
| question | |
| baseline/comparator | |
| primary criterion | |
| veto diagnostics | |
| explanatory diagnostics | |
| artifact preserving result | |
| not concluded | |

## Skeptical Plan Audit

| risk checked | verdict |
| --- | --- |
| wrong baseline | `PASS | BLOCK` |
| proxy metrics | `PASS | BLOCK` |
| missing stop condition | `PASS | BLOCK` |
| unfair comparison | `PASS | BLOCK` |
| hidden assumptions | `PASS | BLOCK` |
| stale context | `PASS | BLOCK` |
| environment mismatch | `PASS | BLOCK` |
| artifact mismatch | `PASS | BLOCK` |

Audit verdict:

```text
PASS_TO_REPAIR | BLOCKED_PENDING_REVISION | NOT_FIXABLE_LOCALLY
```

## Repair Plan

Files to patch:

Planned visible repair:

## Web + Claude Problem-Solving Escalation

Local evidence inspected:

Public web/source search material?

```text
yes | no
```

If yes, bounded search/retrieval plan:

Durable capture/access rows to create or update:

Claude/colleague review material?

```text
yes | no
```

If yes, trusted/approved review route:

If review is unavailable or external-disclosure blocked, review-pending record:

Review requirement:

```text
not_required_minor | required_material | required_major_or_repeated | required_controller_surface | review_unavailable_certificate_needed
```

Maximum review rounds for this blocker:

```text
5
```

Focused checks to rerun:

| check | command or inspection | pass condition |
| --- | --- | --- |
| | | |

Meeting escalation required?

```text
yes | no
```

If no, reason:

## Non-Claims

This plan does not certify:

- BGS correctness;
- product capability;
- implementation readiness;
- thesis progress;
- proposal acceptance;
- Snapshot authorization;
- executable/runtime/model readiness.

## Next Frontier

Exact next frontier after repair result:
