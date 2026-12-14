# Audit-Replicate V39 Master Program And Phase 0-1 Review Bundle

Date: 2026-07-11

Review name: `audit-replicate-v39-master-program-phase0-1-r1`

Supervisor/executor: Codex

Reviewer: Claude Opus read-only reviewer at max effort

## Role Boundary

READ-ONLY REVIEW ONLY.

Do not edit files, run commands or experiments, launch agents, change state,
approve execution, or authorize a human, runtime, model-file, funding, product,
scientific-claim, publication, or Phase 2 boundary.

## Objective

Decide whether the V39 program and first two subplans form a consistent,
feasible, evidence-bearing repair sequence for the two demonstrated defects:
stale lane frontier truth and evidence-free scheduler closure.

The proposed ordering is control-plane truth, then evidence-bound transitions,
then a hard stop before target-neutral initialization and worker ingestion.

## Bounded Artifacts To Inspect

Primary artifacts:

- `docs/plans/audit_replicate_v39_controller_repair_master_program_2026_07_11.md`;
- `docs/plans/audit_replicate_v39_phase00_control_plane_truth_subplan_2026_07_11.md`;
- `docs/plans/audit_replicate_v39_phase01_evidence_bound_transitions_subplan_2026_07_11.md`;
- `docs/plans/audit_replicate_v39_visible_gated_execution_runbook_2026_07_11.md`;
- `docs/plans/audit_replicate_v39_phase0_1_authorization_packet_2026_07_11.md`;
- `docs/AIpostdoc/results/audit_replicate_v39_planning_preflight_result_2026_07_11.md`.

Small controlling surfaces, only as needed to verify the stated defects:

- `docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py`;
- `src/dynaremcp/audit_replicate.py` around frontier constants, effective
  summary, stop-check, and scheduler-run functions;
- `tests/test_audit_replicate_cli.py` around the scheduler close and direct
  ledger-edit tests.

Do not broaden into the whole repository or review the other agent's
`ai_junior_pi_closed_loop_recovery_2026_07_11` lane.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Are Phase 0 and Phase 1 sufficient and correctly ordered to make lane authority truthful and frontier closure evidence-bound before the controller accepts new worker proposals? |
| Baseline/comparator | V38 BGS-only scheduler at `f42a7efd`, including mutable evidence-free close and a lane validator that misses prose/state/registry frontier drift. |
| Primary criterion | Plans define implementable negative gates such that no raw status edit, legacy row, or missing/invalid/unrelated/escaped/tampered evidence can create effective closure or an accepted safe-frontier stop. |
| Veto diagnostics | Wrong baseline; evidence relevance reduced to existence/hash; one closure consumer left raw; legacy provenance invented; path/symlink escape; compatibility bypass; Phase 2 implementation authorized; other lane overwritten; detached dirty baseline folded into candidate diff. |
| Explanatory diagnostics | Plan length, artifact count, test count, schema count, and reviewer agreement. |
| Not concluded | Implementation correctness, scientific truth, target-neutral paper support, worker safety, product readiness, or authorization to execute. |

## Specific Review Questions

Findings first, ordered by severity, with exact artifact references.

1. Does Phase 0 define a robust cross-artifact binding, or can incidental prose
   and a matching ID still hide stale frontier semantics?
2. Is Phase 1's typed close gate and manifest sufficient to establish
   node-specific relevance rather than only file existence and hash integrity?
3. Are all authority consumers enumerated so `frontier-status`, validation,
   stop-check, scheduler-next, and scheduler-run cannot disagree?
4. Are legacy open/closed semantics explicit, fail-closed, and compatible
   without invented provenance?
5. Are traversal, resolved symlink escape, tampering, duplicate transitions,
   definition/gate mutation or deletion, legacy migration, caller-declared
   endpoint bypass, and compatibility-bypass tests complete enough?
6. Does any command, handoff, allowed-file list, or wording accidentally
   authorize Phase 2, external workers, runtime, scientific claims, or edits to
   the other agent's lane?
7. Are the phase result/reset/review/handoff artifacts sufficient to resume and
   audit the work without mistaking governance artifacts for product progress?
8. Is the first execution tranche realistically implementable, or does it hide
   a material schema choice that needs to be resolved in the plan first?

## Required Output

Return concise findings. Distinguish material blockers from optional
improvements. Do not certify implementation that has not run.

End with exactly one final line:

```text
VERDICT: AGREE
```

or

```text
VERDICT: REVISE
```
