# Open Goal Final-Answer Stop Certificate Template

Use this before any final-answer-channel response during an active multi-phase
BGS, thesis, monograph, replication, AI-Postdoc, or committee-submission goal.
A polished final readout is a stop action. It is allowed only if this
certificate passes.

## Scope

Active goal:

```text

```

Latest phase/result being considered:

```text

```

Latest named next frontier:

```text

```

## Five-Question Stop Audit

| stop condition | yes/no | evidence path | explanation |
| --- | --- | --- | --- |
| final gates passed |  |  |  |
| declared time or budget frontier exhausted |  |  |  |
| all safe next frontiers have true blocker certificates |  |  |  |
| senior-PI decision or permission boundary crossed |  |  |  |
| environment or permission failure prevents all independent safe work |  |  |  |

## Final-Channel Decision

Allowed final-answer status:

```text
FORBIDDEN_UNTIL_ONE_STOP_CONDITION_PASSES
```

If every stop-condition row is `no`, the final-answer channel is forbidden.
The required action is:

```text
send_commentary_heartbeat
patch_or_cite_next_reviewed_subplan
execute_next_safe_frontier
```

If one stop condition is `yes`, state the exact stop condition:

```text

```

## Recovery Frontier

If the stop condition is later removed, resume from:

```text

```

## Failure Labels If Final Was Used Incorrectly

```text
final_readout_used_as_stop_action_without_stop_certificate
summary_answer_substituted_for_next_frontier_execution
polished_status_report_masked_open_goal
phase_pdf_rebuild_treated_as_stop_permission
stop_audit_failed_but_final_channel_used
phase_result_misused_as_conversational_stop
safe_next_frontier_named_but_not_executed
overall_goal_open_final_answer_invalid
```
