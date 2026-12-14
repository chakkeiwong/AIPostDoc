# Audit-Replicate V39 Phase 00 Control-Plane Truth Result

Date: 2026-07-11

Status: `PASSED_WITH_LIMITS_CONTROL_PLANE_ONLY`

## Objective And Milestone

Repair active-frontier drift across Audit-Replicate mission prose, live state,
milestone 03, and the lane validator under
`arc_milestone_03_gate_engine`.

## Before And After

| Surface | Before | After |
| --- | --- | --- |
| Mission prose | Immediate frontier named completed milestone 00 and BGS backtest specification | Unique delimited JSON contract names V39 Phase 0-1 under milestone 03 |
| Live state | Named V38 Phase 2 worker-output ingestion | Names V39 evidence-bound controller repair and hard stop before Phase 2 |
| Milestone registry | Milestone 03 retained only its earlier `complete_with_limits` record | Earlier history preserved; separate `active_repair` records the open V39 work |
| Validator | Checked ID existence and required fields only | Cross-compares mission contract, state mirror/top-level/next-frontier, and milestone active repair; verifies repo-contained plan/evidence paths |
| Focused tests | None | 21 aligned/adversarial temporary-root tests plus CLI rejection test |

## Artifacts Changed

- `docs/AIpostdoc/audit_replicate_controller/mission_control.md`;
- `docs/AIpostdoc/audit_replicate_controller/state.json`;
- `docs/AIpostdoc/audit_replicate_controller/milestones.json`;
- `docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py`;
- `tests/test_audit_replicate_mission_control.py`.

No `src/` file, Audit-Replicate CLI test, repository-level mission control, or
other agent lane was changed in Phase 0.

## Checks Actually Run

| Command | Result |
| --- | --- |
| `PYTHONPATH=src python3 -m pytest tests/test_audit_replicate_mission_control.py -q` | 21 passed in 0.08s after review repair |
| JSON parse for lane state/milestones and validator `py_compile` | passed |
| Lane mission-control validator | accepted, no errors or warnings; active V39 fields reported |
| Repository mission-control validator | accepted; concurrent other-lane active state preserved |
| Focused plus Audit-Replicate CLI tests | 70 passed in 1.69s |
| Combined AI Junior PI/lane/Audit-Replicate CLI tests | 170 passed in 2.70s |
| Phase 0 `git diff --check` | passed |

## Adversarial Coverage

The focused suite proves rejection of:

- mission/state milestone mismatch;
- state phase mismatch;
- state plan mismatch;
- missing milestone active-repair record;
- active-repair plan mismatch;
- next-action-class mismatch;
- missing active plan file;
- missing required nonclaim;
- inactive state or milestone registry;
- deletion or mutation of the preserved milestone-03/V38 scheduler history
  identities;
- absolute, parent-traversal, or resolved-symlink escape for active-plan and
  active-repair evidence paths;
- duplicate mission-contract markers;
- malformed state through the script entry point with machine-readable nonzero
  rejection.

## Evidence Assessment

| Ledger | Result |
| --- | --- |
| Engineering correctness | The stated cross-artifact binding behavior is directly exercised and passes. |
| Numerical/sampler validity | `not_applicable_no_numerical_or_sampler_run`; GPU was not initialized. |
| Scientific interpretation | No scientific conclusion. Control-plane consistency is not paper/model truth. |

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Accept Phase 0 with limits | PASS: aligned live lane accepted and stale/missing copies rejected | PASS: V38 history preserved, no source implementation or other-lane edit | Validator proves declared control consistency, not that Phase 1 implementation is correct | Material read-only review of Phase 0, then execute Phase 1 if accepted | No evidence-bound closure yet; no generic support, worker safety, scientific correctness, or product readiness |

## Review Trail

The master/subplan package converged after three fresh local Codex read-only
fallback rounds. Claude Opus remained hard-policy-blocked before process
creation even after explicit user disclosure approval; no repository content
was sent. Phase 0 implementation review round 1 returned `REVISE` on inactive
lane acceptance, missing path-escape tests, and non-durable V38 history. Those
three findings were patched and all focused/regression checks rerun. Fresh
review round 2 returned `AGREE`; Phase 1 may advance under its existing local
authority and hard stop before Phase 2.

## Post-Run Red Team

Strongest alternative explanation: the live files may agree because they copy
the same wrong contract. This phase answers consistency and stale-frontier
drift only; Phase 1 behavioral evidence must determine whether the selected
repair is correct.

What would overturn this result: an adversarial copy with a changed binding is
accepted, the active plan/evidence path escapes the repository, or V38 history
is shown to have been erased rather than preserved.

Weakest evidence: the mission JSON block remains authored control state. It is
not independently derived from controller behavior.

## Handoff

```text
phase00_control_plane_truth_accepted
next_phase=phase01_evidence_bound_transitions
implementation_authority=local_phase01_only
phase02_authority=not_granted
```

The refreshed Phase 1 subplan has received material read-only review and Phase
0 implementation/result review converged. Phase 1 may begin under its allowed
file manifest.
