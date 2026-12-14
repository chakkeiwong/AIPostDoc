# Lesson-To-Controller Installation Gate Template

Artifact class:

```text
lesson_to_controller_installation_gate
```

This gate runs after a failed review, close record, learning note, hostile guardian rejection, user
correction, or repeated next-step drift reveals a possible reusable controller lesson. It runs
before local artifact repair, mini-demo creation, proposal rewrite, implementation-spec scaling, or
execution of a close-record local frontier.

## Trigger

Triggering artifact or correction:

```text
<path_or_description>
```

Tempting local action:

```text
<local_repair_or_artifact_action>
```

## Gate Rows

| row | required evidence | verdict |
| --- | --- | --- |
| reusable lesson classification | classify as `reusable`, `local_only`, or `uncertain` with evidence | `PASS | BLOCK` |
| installation status | state whether lesson is installed, newly patched, not installed, validated no-change, or blocked | `PASS | BLOCK` |
| target surfaces | master program, subplans, templates, skill, review prompts, and fixtures considered | `PASS | BLOCK` |
| local action authorization | local action is allowed only after installation, validated no-change, or local-only verdict | `PASS | BLOCK` |
| regression fixture | recurrence fixture added or waived with reason | `PASS | BLOCK` |
| close-record frontier check | close-record local frontier is not treated as executable before this gate | `PASS | BLOCK` |
| live motivating artifact check | triggering close record or learning capture no longer encodes the old bypass as the immediate next step | `PASS | BLOCK` |
| review prompt surface | reusable review prompt or concrete review prompt rejects installation bypass and lesson-capture substitution | `PASS | BLOCK` |
| non-claims | no product/proposal/readiness/thesis/capability claim is made | `PASS | BLOCK` |
| next frontier | controller patch, validated no-change/local-only, true blocker, or authorized local action named | `PASS | BLOCK` |

## Allowed Verdicts

```text
INSTALL_PROCESS_CODE_BEFORE_LOCAL_ACTION
LOCAL_ACTION_AUTHORIZED_LESSON_ALREADY_INSTALLED
VALIDATED_LOCAL_ONLY_NO_PROCESS_PATCH
BLOCKED_PENDING_INSTALLATION_DECISION
```

## Accepted-Gate Exit

If this gate is accepted after installation, validated no-change, or local-only evidence, the next
frontier is not another installation decision. It is:

```text
installed_lesson_consumption_verdict
```

The consumption verdict authorizes only the next Decision Kernel frontier. It does not execute the
local action itself.

## Fail-Closed Labels

```text
local_repair_recommended_before_controller_lesson_installed
close_record_frontier_executed_without_installation_check
controller_lesson_capture_substituted_for_controller_patch
lesson_installation_status_missing
validated_no_change_missing_for_uninstalled_lesson
user_had_to_ask_is_this_in_master_program
memory_rule_not_reflected_in_master_program
master_program_rule_not_reflected_in_skill_or_templates
accepted_installation_gate_recursed_to_installation_again
consumption_verdict_missing_after_installation_acceptance
consumption_verdict_substituted_for_local_action_plan
local_action_executed_before_consumption_verdict
accepted_controller_patch_treated_as_product_progress
```

## Non-Claims

This gate does not certify product acceptance, proposal acceptance, product capability,
implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot
authorization, or monograph completion.
