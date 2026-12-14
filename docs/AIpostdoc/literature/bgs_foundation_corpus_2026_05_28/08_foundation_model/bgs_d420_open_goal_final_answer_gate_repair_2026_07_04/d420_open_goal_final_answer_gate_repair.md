# D420 Open-Goal Final-Answer Gate Repair

Date: 2026-07-04 HKT

## Failure

After D419, the assistant sent a polished final readout even though the active
goal had not passed its final gates and the D419 stop audit explicitly said
safe work remained:

```text
active_goal_final_gates_pass = no
every_safe_next_frontier_has_true_blocker_certificate = no
declared_time_or_budget_frontier_exhausted = no
senior_pi_decision_or_permission_boundary_crossed = no
environment_prevents_all_independent_safe_work = no
```

That final readout was an invalid stop action.

## Classification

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

## Cause

The master program already had a No Phase-Final Conversational Stop Rule and a
False-Blocked Goal Guard, but the rule was too easy to violate conversationally:
after a useful phase result and PDF rebuild, the agent treated a senior-PI
summary as a harmless final answer. In this workflow, a final answer is a stop
action unless a stop certificate passes.

## Repair Installed

The master program now includes a hard final-answer gate for open multi-phase
goals. Before any final-answer-channel response, the agent must produce or cite
a same-turn stop certificate showing that at least one valid stop condition is
true:

```text
final_gates_passed
declared_time_or_budget_frontier_exhausted
all_safe_frontiers_have_true_blocker_certificates
senior_pi_decision_or_permission_boundary_crossed
environment_or_permission_failure_prevents_all_independent_safe_work
```

If all are false, final-answer-channel response is forbidden. The agent may
send only a commentary heartbeat/status update and must immediately patch or
cite the next reviewed subplan and execute the next safe frontier.

Template added:

```text
docs/AIpostdoc/templates/open_goal_final_answer_stop_certificate_template.md
```

## Current Recovery State

D419 remains a valid Appendix L source-contract blocker certificate, but it is
not overall BGS committee-submission completion. The next work must continue to
remaining final-report gates or another source-backed frontier. Candidate next
frontiers include:

- final-gate blocker inventory refresh after D419;
- source-led Appendix L contract derivation only if new source/code evidence
  exists;
- remaining OBC/effect-size, posterior convergence, synthetic ridge, or
  Appendix I--K same-object frontier selected by the final-gate audit.

No final BGS truth, paper-error, full replication, Appendix L posterior,
sampler, Table L.8, Figure L.16--L.17, or committee-submission completion
claim is authorized by this controller repair.
