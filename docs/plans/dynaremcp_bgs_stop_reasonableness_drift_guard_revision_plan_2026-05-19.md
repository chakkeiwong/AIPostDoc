# BGS Stop-Reasonableness And Master-Drift Guard Revision Plan

Date: 2026-05-19
Review role: `modification_plan`

This is a governance-only revision plan. It does not execute new BGS research, regenerate a
monograph, run pydsge, edit source code, clone/install packages, or commit/tag/push.

## Motivation

The recent deep research-operation run exposed a new controller failure. Earlier governance
revisions correctly rejected fake round counts, fake tick rows, packet-row substitution, and
overclaiming. The next failure was subtler: the agent honestly reported
`budget_not_honestly_spent_with_substantive_partial_progress` after 34 valid operations out of a
150-operation budget, while safe frontier nodes remained open and no catastrophic blocker fired.

The missing governance law is:

```text
honest label != valid stop
```

The controller also needs to ask whether it is optimizing locally or drifting away from the master
program. A polished dossier, complete ledger, accepted label, or readable stop certificate does not
prove that the controller should stop.

## Revision Objective

Add a canonical `stop_reasonableness_and_master_drift_guard` to the master program and relevant
subplans so future BGS AI-postdoc runs cannot stop, synthesize, or hand off unless stopping is
reasonable relative to:

- declared budget;
- safe frontier state;
- catastrophic blockers or explicit user pause;
- available safe next operations;
- chapter-package readiness;
- hypothesis-world pruning;
- diagnostic `.mod` evidence;
- executable tool-design requirements;
- the master objective of thesis-useful chapter packages and reusable AI-postdoc tooling.

## Files To Patch

Learning notes already patched:

- `docs/AIpostdoc/learning_notes/ai_postdoc_process_failure_ledger_2026-05-17.md`
- `docs/AIpostdoc/learning_notes/ai_postdoc_remedy_outcome_ledger_2026-05-17.md`
- `docs/AIpostdoc/learning_notes/forensic_model_tree_search_notes_2026-05-15.md`

Governing files to patch:

- `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md`
- `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`
- `docs/plans/dynaremcp_bgs_real_test_phase_9_process_recording_backlog_2026-05-14.md`
- `docs/plans/dynaremcp_bgs_real_test_phase_10a_research_dossier_construction_2026-05-16.md`
- `docs/plans/dynaremcp_bgs_real_test_phase_10_final_review_decision_2026-05-14.md`
- `docs/plans/dynaremcp_bgs_thesis_grade_monograph_auto_writing_plan_2026-05-16.md`
- `docs/plans/dynaremcp_bgs_real_test_subplan_consistency_audit_2026-05-14.md`

Narrow optional patches if needed after final audit:

- Phase 4 and Phase 5 subplans, only to inherit the canonical guard where diagnostic `.mod`
  candidate work can otherwise become a local optimization endpoint.

## Planned Governance Changes

### 1. Canonical Stop-Reasonableness Law

Add to thesis-standard governance:

```text
stopping_is_invalid_until_proven_valid
```

Before any final answer, stop certificate, Phase 10 synthesis, or "next best move" handoff, the
controller must answer:

```text
If I were not allowed to stop, what concrete safe operation would I execute next?
```

If the answer identifies a safe operation that can add chapter readiness, source evidence,
derivation/proof evidence, hypothesis pruning, diagnostic `.mod` badge evidence, or tool-design
requirements, stopping is invalid.

### 2. Premature Under-Spend Veto

Add deterministic validation:

```text
if valid_operations_completed < declared_operation_budget
and safe_frontier_open
and not catastrophic_blocker
and not explicit_user_pause:
    stop_validity = invalid_premature_under_spend
    required_controller_action = continue_current_node | split_node | switch_to_higher_value_node
```

`budget_not_honestly_spent` becomes an internal failure/checkpoint state, not a normal final
closeout, unless the user explicitly asks for interim synthesis.

### 3. Master-Goal Drift Guard

Every five to ten research operations, and before any closeout, require:

```text
master_goal:
current_node:
current_activity:
artifact_created_or_updated:
target_chapter:
chapter_readiness_delta:
mod_badge_delta:
hypothesis_pruning_delta:
tool_design_delta:
same_node_repetition_count:
local_completion_risk:
log_compilation_risk:
reason_this_serves_master_program:
drift_verdict:
required_controller_action:
```

If two consecutive intervals produce no chapter, `.mod`, hypothesis-pruning, or tool-design delta,
the controller must `split_node`, `switch_to_higher_value_node`, or precisely prune/park the node.

### 4. Allowed Controller Actions

Limit guard outcomes to:

```text
continue_current_node
split_node
switch_to_higher_value_node
valid_stop
```

The following are invalid as standalone outcomes:

- write a better stop certificate;
- summarize the next best move;
- accept honest under-spend;
- continue polishing a local dossier;
- synthesize Phase 10 because the label is honest.

### 5. Review Target For Intention

Add Claude target class:

```text
controller_stop_validity_and_master_drift
```

This target reviews the controller's intention and stop/switch/split/synthesis decision, not merely
artifact quality. Claude must reject if a run stops while a safe concrete next operation is
available within scope, or if local artifact optimization has replaced master-program progress.

### 6. Tool-Design Requirement

Add a required tool-design harvesting item:

```text
controller_reasonableness_validator(stop_state, frontier_state, recent_delta_state,
master_goal_state)
```

Acceptance fixture:

```yaml
declared_operation_budget: 150
valid_operations_completed: 34
safe_frontier_open: true
safe_next_operation_available: true
catastrophic_blocker: false
explicit_user_pause: false
expected_stop_validity: invalid_premature_under_spend
expected_controller_action:
  - continue_current_node
  - split_node
  - switch_to_higher_value_node
```

## Acceptance Criteria

The plan revision is acceptable only if the governing files:

- define `stop_reasonableness_and_master_drift_guard`;
- define `stopping_is_invalid_until_proven_valid`;
- define `controller_stop_validity_and_master_drift`;
- define `invalid_premature_under_spend`;
- require the "if I were not allowed to stop" question;
- distinguish honest demotion from valid stop;
- forbid final response or Phase 10 closeout when unspent budget and safe frontier remain;
- require periodic master-goal drift checks;
- require controller actions to be one of continue/split/switch/valid-stop;
- preserve role-scoped review so learning notes and review records do not need to reproduce the
  full controller law;
- assign the future validator to the cross-MCP orchestrator/controller;
- include a consistency-audit check for this law.

File-level implementation acceptance:

- The master program must state the controller action set and make `valid_stop` unavailable unless
  the stop certificate proves budget exhaustion, safe frontier exhaustion, true veto, explicit user
  pause, or accepted target artifact with no safe higher-value in-scope work remaining.
- Phase 9 must record the stop-reasonableness and drift-guard fields in process logs, including
  whether a named next operation was executed, split, switched, or rejected by a valid stop proof.
- Phase 10a must reject Phase 10a closeout when a safe concrete next operation can add at least one
  of: `chapter_readiness_delta`, `mod_badge_delta`, `hypothesis_pruning_delta`,
  `tool_design_delta`, or new evidence/derivation.
- Phase 10 and the monograph plan must reject Phase 10 synthesis as final closeout unless
  `controller_stop_validity_and_master_drift` passes for the current research frontier. Honest
  label acceptance or artifact-quality acceptance cannot substitute for this review target.
- The consistency audit must require file-level evidence that execution and final-review plans
  reject summary-only "next best move" handoff, local dossier/label compliance without a controller
  action, and Claude artifact-quality acceptance as stop validity.
- All patched execution/final-review plans must encode concrete pass/fail rules for the only
  allowed guard outcomes:
  `continue_current_node`, `split_node`, `switch_to_higher_value_node`, and `valid_stop`.

## Claude Review Plan

Claude plan-review command:

```bash
claude -p --model claude-opus-4-7 --effort max '<review prompt>'
```

Review target class: `stop_reasonableness_plan_governance`.

Claude must review this actual plan file and the cited note entries. Claude has hard veto power
inside this target class. It must reject if the plan:

- adds another honesty label without a liveness guard;
- fails to distinguish artifact quality from stop validity;
- fails to audit the controller's intention;
- allows `budget_not_honestly_spent` to become a valid terminal state when safe frontier remains;
- creates recursive self-governance requirements for learning notes or review records;
- omits role-scoped protection for learning notes and review records;
- fails to require concrete file-level pass/fail rules for controller action outcomes and delta
  checks.

Loop up to five plan-review rounds or convergence.

## Execution Plan After Plan Acceptance

After Claude accepts the plan, patch the governing files listed above. Then run a final Claude
review using target class:

```text
full_master_subplan_stop_reasonableness_governance
```

Claude must inspect the actual modified files, not summaries. It must reject if any execution or
final-review plan still permits:

- stopping while a safe concrete next operation exists;
- treating honest under-spend as valid closeout;
- Phase 10 synthesis without stop-validity proof;
- local artifact optimization without master-goal drift response;
- Claude artifact-quality acceptance to substitute for controller-stop acceptance;
- summary-level rather than file-level review.

Loop up to five final-review rounds or convergence.
