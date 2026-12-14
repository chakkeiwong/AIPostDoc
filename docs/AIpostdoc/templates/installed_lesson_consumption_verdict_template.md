# Installed Lesson Consumption Verdict Template

Artifact class:

```text
installed_lesson_consumption_verdict
```

This verdict runs after an accepted `Lesson-To-Controller Installation Gate`. It prevents two
opposite failures:

- jumping straight into local artifact work because installation was accepted;
- recursively running the same installation decision again after it already passed.

## Inputs

Accepted installation/no-change/local-only evidence:

```text
<path>
```

Triggering lesson or failure:

```text
<path_or_label>
```

Tempting local action:

```text
<local_action_or_none>
```

## Verdict Rows

| row | required evidence | verdict |
| --- | --- | --- |
| accepted installation evidence | accepted review/close record for installation, no-change, or local-only status is named | `PASS | BLOCK` |
| recursion check | next frontier is not another installation decision unless new evidence reopens installation | `PASS | BLOCK` |
| authorization target | exact next Decision Kernel frontier or true blocker is named | `PASS | BLOCK` |
| execution boundary | no local mini-demo, proposal rewrite, implementation-spec work, or artifact repair is executed by this verdict | `PASS | BLOCK` |
| non-claims | no product/proposal/readiness/thesis/capability claim is made | `PASS | BLOCK` |

## Allowed Verdicts

```text
AUTHORIZED_NEXT_DECISION_KERNEL_FRONTIER
BLOCKED_PENDING_MISSING_INSTALLATION_EVIDENCE
BLOCKED_PENDING_CONTROLLER_PATCH
BLOCKED_PENDING_TRUE_EXTERNAL_BLOCKER
```

## Failure Labels

```text
accepted_installation_gate_recursed_to_installation_again
consumption_verdict_missing_after_installation_acceptance
consumption_verdict_substituted_for_local_action_plan
local_action_executed_before_consumption_verdict
accepted_controller_patch_treated_as_product_progress
```

## Verdict

Verdict:

```text
<allowed_verdict>
```

Exact next frontier:

```text
<next_decision_kernel_frontier_or_blocker>
```

## Non-Claims

This verdict does not certify product acceptance, proposal acceptance, product capability,
implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot
authorization, or monograph completion.
