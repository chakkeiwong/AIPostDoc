# Controller-Lesson Translation Gate Template

Artifact class:

```text
controller_learning_translation_gate
```

This gate must be filled in the live learning record or close artifact. A pointer to another file
without filled rows is non-authoritative.

## Gate Rows

| row | required evidence | verdict |
| --- | --- | --- |
| local experience | concrete artifact attempt, failure, review, or surprising success named with path | `PASS | BLOCK` |
| common-sense observation | what a fresh or ordinary reader/user could or could not understand | `PASS | BLOCK` |
| agent-behavior cause | planning, prompting, review, substrate, vocabulary, artifact-class, or execution behavior named | `PASS | BLOCK` |
| reusable controller lesson | lesson stated as reusable process behavior, not local taste | `PASS | BLOCK` |
| target controller surface | master program, subplan, template, skill, review prompt, or regression fixture named | `PASS | BLOCK` |
| anti-overfit check | why lesson generalizes beyond the local case and where it should not apply | `PASS | BLOCK` |
| regression fixture | positive/negative fixture delta or precise fixture-not-needed reason | `PASS | BLOCK` |
| test vehicle | smallest future artifact or benchmark needed to test the lesson, or reason none is needed | `PASS | BLOCK` |
| fixable plan blocker handling | if the trigger is a stale/wrong plan surface, severity, repair plan, review requirement, focused checks, blocker result, and meeting docket status are filled | `PASS | BLOCK | N/A` |
| installation status | whether the reusable lesson is already installed, newly patched, explicitly declined, or blocked | `PASS | BLOCK` |
| local action authorization | whether any proposed local repair/exhibit/rewrite is allowed after installation check | `PASS | BLOCK` |
| non-claims | states what the lesson does not certify | `PASS | BLOCK` |
| next frontier | plan patch, execution patch, test artifact, validated no-change verdict, or stop certificate named | `PASS | BLOCK` |

## Fail-Closed Labels

Use every applicable label:

```text
controller_learning_translation_gate_missing
local_artifact_substituted_for_controller_learning
lesson_overfit_to_local_case
controller_surface_not_named
regression_fixture_missing_for_controller_lesson
learning_verdict_missing
learning_record_ceremonial_summary_only
common_sense_success_substituted_for_controller_learning
local_repair_recommended_before_controller_lesson_installed
close_record_frontier_executed_without_installation_check
controller_lesson_capture_substituted_for_controller_patch
lesson_installation_status_missing
validated_no_change_missing_for_uninstalled_lesson
fixable_plan_blocker_routine_missing
stale_plan_pointer_executed_without_repair_plan
plan_repair_applied_without_visible_result
material_plan_blocker_repaired_without_review
fixable_blocker_severity_missing
focused_checks_missing_after_plan_repair
same_blocker_exceeded_five_review_rounds_without_stop
major_repeated_blocker_missing_meeting_docket
```

## Review Question

Would this record force a future agent to change, validate, or explicitly decline a process-code
change for a reusable reason?

```text
yes | no
```

If no, block as `learning_record_ceremonial_summary_only`.
