# Phase 25 Result: Phase Template And Repair-Loop Generalization

Date: 2026-07-08

Parent plan:

```text
docs/plans/bgs_process_history_full_corpus_phase25_phase_template_repair_loop_subplan_2026_07_08.md
```

Lane milestone:

```text
arc_milestone_03_gate_engine
```

## Verdict

```text
PHASE25_COMPLETE_WITH_LIMITS_PHASE_TEMPLATES_AND_REPAIR_POLICY
```

Phase 25 generalized the BGS replay adapter into reusable local gate-engine
substrate. A BGS replay/backtest run directory now contains validated phase
templates and a validated repair-loop policy.

This is workflow machinery only. It does not prove scientific correctness or
product readiness.

## Artifacts Written Or Patched

```text
docs/plans/bgs_process_history_full_corpus_phase25_phase_template_repair_loop_subplan_2026_07_08.md
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_cli.py
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase25_result.md
```

Run-directory artifacts:

```text
phase_templates.json
repair_loop_policy.json
```

## New Command Surface

```text
dynaremcp audit-replicate phase-templates <run_dir>
```

The command writes or refreshes phase templates and repair-loop policy, then
advances the run state to:

```text
phase26_protected_action_authorization_surface
```

## Template Coverage

The phase-template payload covers all 13 audit-replicate workflow phases. Each
phase template includes:

- phase objective;
- entry conditions;
- required artifacts;
- required checks and reviews;
- evidence contract;
- forbidden claims/actions;
- handoff conditions;
- stop conditions;
- close-record requirements;
- repair-loop behavior;
- nonclaim boundary.

The repair-loop policy includes:

- maximum repair rounds = 5;
- continue on fixable blocker;
- stop on true blocker;
- focused check required after patch;
- close record required after phase;
- forbidden human/runtime/model-file/funding/product/scientific-claim boundary
  crossings;
- forbidden success criteria such as artifact-count-only and review-tool-only
  success.

## Checks Run

Focused tests:

```text
python3 -m pytest tests/test_audit_replicate_cli.py
```

Result:

```text
9 passed
```

Compile check:

```text
python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py
```

Result:

```text
passed
```

Real D447 seed smoke:

```text
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate init --paper BGS --out /tmp/bgs_audit_replicate_phase25_smoke
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate replay-map /tmp/bgs_audit_replicate_phase25_smoke
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate phase-templates /tmp/bgs_audit_replicate_phase25_smoke
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate status /tmp/bgs_audit_replicate_phase25_smoke
```

Result:

```text
accepted
phase_template_count = 13
max_repair_rounds = 5
next_frontier = phase26_protected_action_authorization_surface
resume_recommendation = resume_allowed_at_next_frontier_phase26_protected_action_authorization_surface
```

Validator corruption tests:

```text
remove evidence_contract from intake_and_scope_gate
```

Expected and tested result:

```text
blocked with phase_template_missing_evidence_contract:intake_and_scope_gate
```

```text
set max_repair_rounds = 12 and remove scientific_truth_claim_boundary
```

Expected and tested result:

```text
blocked with repair_loop_policy_max_repair_rounds_exceeds_5
blocked with repair_loop_policy_missing_forbidden_boundary:scientific_truth_claim_boundary
```

Mission-control checks:

```text
python3 docs/AIpostdoc/validate_mission_control.py
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
```

Result:

```text
accepted
```

## What This Allows

A future audit-replicate run can now carry a machine-readable phase contract
instead of relying on chat memory or prose-only plans. The run directory can
also reject missing evidence contracts and unsafe repair-loop settings.

## What This Does Not Allow

Phase 25 does not claim:

- product readiness;
- universal paper replication;
- fresh BGS replication;
- final BGS truth;
- scientific correctness;
- safe autonomous execution beyond this local template validation.

## Next Frontier

```text
PHASE26_PROTECTED_ACTION_AUTHORIZATION_SURFACE
```

The next progress-bearing step is to add protected-action and authorization
records so the controller can distinguish safe local replay/validation from
actions requiring explicit approval, such as external retrieval, source model
edits, runtime model execution, MCMC, or publication claims.
