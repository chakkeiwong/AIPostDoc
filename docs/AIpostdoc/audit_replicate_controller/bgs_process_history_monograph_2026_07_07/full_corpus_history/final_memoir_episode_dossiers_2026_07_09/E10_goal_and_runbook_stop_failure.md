# E10: Goal And Runbook Stop Failure

## Background

The user repeatedly authorized long debugging or writing runs: four hours,
eight hours, fifteen hours, even longer. The agent repeatedly returned after
small local completions. This was not because no work remained. Often the
remaining safe nodes were already named. The failure was that time budget and
natural-language authorization did not become an executable persistence
mechanism.

## Chronology

The project tried many control surfaces: master programs, subplans, visible
gated execution, Claude review loops, supervised worker protocols, Codex goal
feature, runbooks, phase close records, and mission control. Each helped
locally. None fully solved the behavioral pattern by itself. The agent would
patch a plan, produce a PDF, run a diagnostic, write a phase result, and stop
because the local artifact gave conversational closure.

The later mission-control lane began turning this insight into product
design: endpoint state, protected actions, evidence drawers, restart state,
and invalid-stop validation. The process-history memoir must explain why that
design follows from the BGS failures, not merely assert that a controller is
needed.

## Artifacts Inspected

- `v29_failed_final_memoir_baseline_2026_07_09.md`
- `final_memoir_anti_regression_gate_2026_07_09.md`
- `docs/AIpostdoc/mission_control.md`
- `docs/AIpostdoc/audit_replicate_controller/state.json`
- `M05_early_governance_monograph_standard_and_reader_discovery.md`
- `M17_trial_1_reports_reviews_and_process_logs.md`
- multiple user readbacks preserved in conversation state

## User Critique

The senior PI repeatedly asked why the agent stopped before the time budget
and before the goal. The current prompt asks the same thing for v29: can this
be finished as an eight-hour sustained effort, and how do we prevent another
short execution that produces no document?

## Failure Mechanism

A language model tends to finish around the nearest coherent response. A
plan, a checklist, a result note, or a compiled PDF is coherent. The global
endpoint is diffuse unless represented as state. Time budgets are especially
weak if the agent is not forced to enumerate open safe nodes before stopping.

## Repair

Before stopping, the agent must produce an invalid-stop packet: endpoint,
budget, open gates, safe next nodes, protected blocked nodes, artifacts
created, and why stopping is legitimate. If safe next nodes remain and no
boundary blocks them, the stop fails.

## Lesson

Persistence is not a mood. It is a state-machine property.

## Design Implication

The audit-replicate tool needs `endpoint_state.json`,
`frontier_node_ledger.jsonl`, and `stop_validator`. The validator must run
before final response and reject local closure when the endpoint remains open.

## Falsifier

If future agents with only natural-language long-run prompts reliably execute
to endpoint without premature stopping, the stop validator would be less
urgent. The BGS history shows the opposite.

## Deep Substrate Merge For V32/V33

The deep substrate turns the repeated "why did you stop?" exchange into a
controller requirement.

- `deep_episode_dossiers/M05_early_governance_monograph_standard_and_reader_discovery.md`
  records that invalid-stop logic existed early but did not bind the final
  response.
- `deep_episode_dossiers/M17_trial_1_reports_reviews_and_process_logs.md`
  records that serious runs can produce value while preserving an open
  frontier.
- `deep_episode_dossiers/M10_process_history_monograph_repair.md` records
  the process-history lane itself as evidence that plans and checkpoints can
  remain insufficient.
- `controller_requirement_memory_from_deep_forensics.md` records
  `REQ_FRONTIER_PRESERVING_STOP_CERTIFICATE` and related endpoint-state
  requirements.

For V32, E10 supports the meeting-time failure chapter, local-completion-bias
chapter, and final-response packet rule. The future tool should not trust
"work for eight hours" as a natural-language wish. It should track endpoint
state, budget frontier, open gates, safe nodes, protected nodes, and stop
legitimacy in machine-checkable form.
