# Audit-Replicate V39 Phase 00 Subplan: Control-Plane Truth

Date: 2026-07-11

Status: `PASSED_WITH_LIMITS_PHASE01_COMPLETED`

## Phase Objective And Milestone Mapping

Make the Audit-Replicate lane mission prose, live state, milestone registry,
and validator agree that the active frontier is the V39 evidence-bound
transition repair under `arc_milestone_03_gate_engine`.

This phase repairs control truth only. It does not implement frontier
transitions or close any scheduler node.

## Entry Conditions Inherited From V38 And Planning Preflight

- Git implementation baseline is commit `f42a7efd`.
- V38 Phase 0-1 remains historical evidence for a local deterministic
  scheduler loop, with its published limitations intact.
- The lane validator currently accepts even though mission-control prose names
  milestone 00 while `state.json` names V38 Phase 2 under milestone 03.
- The V39 Decision Kernel validates and selects
  `A_repair_then_generalize_then_ingest`.
- Both repository and lane mission-control validators accept at baseline.
- Unrelated dirty work from the other repository lane is recorded and left
  untouched.
- The Phase 0 allowed-file manifest below has no overlapping concurrent edits.

If any allowed file changes after preflight but before its first edit, re-read
it and reconcile intentionally. If provenance is unclear or changes cannot be
merged without overwriting another lane, stop with
`phase00_concurrent_overlap_requires_coordination`.

## Exact Baseline And Comparator

| Item | Baseline |
| --- | --- |
| Code commit | `f42a7efd` plus explicitly preserved unrelated dirty work |
| Mission prose | Immediate frontier incorrectly says `arc_milestone_00_control_plane_activation` |
| Live state | V38 Phase 2 worker-output ingestion under `arc_milestone_03_gate_engine` |
| Registry | Milestone 03 says `complete_with_limits` and does not expose the open evidence-bound repair |
| Validator | Checks ID existence and required fields but not cross-artifact active-frontier agreement |
| Comparator | A temporary mismatched copy must be rejected after repair while the aligned live lane is accepted |

## Required Artifacts And Allowed Files

Phase 0 may modify or create only:

- `docs/AIpostdoc/audit_replicate_controller/mission_control.md`;
- `docs/AIpostdoc/audit_replicate_controller/state.json`;
- `docs/AIpostdoc/audit_replicate_controller/milestones.json`;
- `docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py`;
- `tests/test_audit_replicate_mission_control.py`;
- `docs/AIpostdoc/results/audit_replicate_v39_phase00_control_plane_truth_result_2026_07_11.md`;
- `docs/AIpostdoc/reset_memos/audit_replicate_v39_phase00_control_plane_truth_reset_memo_2026_07_11.md`;
- the V39 execution ledger, review bundle, review-record sidecars, and Phase 01
  subplan when refreshed after review.

Do not edit repository-level mission-control files, `src/`, the Audit-Replicate
CLI tests, or any other lane in Phase 0.

## Required Design Delta

1. Add one explicit, machine-readable active-frontier contract to lane mission
   prose. It must bind active milestone ID, phase ID, plan path, and next-action
   class.
2. Update lane state to the same V39 Phase 0/1 tranche and preserve V38 records
   as historical completed-with-limits evidence, not current authority.
3. Add an open repair record under milestone 03 without erasing its earlier
   completed-with-limits history.
4. Refactor the validator enough to validate a supplied root/lane in tests.
5. Make the validator reject disagreement among mission prose, state, and the
   selected milestone repair record for milestone, phase, plan, status, or
   next-action class.
6. Make every new path field fail if missing or outside the repository.

The validator must not infer scientific correctness from alignment. It checks
control-plane consistency only.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Engineering question | Does the lane control plane name one internally consistent active V39 repair frontier and reject a stale or contradictory copy? |
| Baseline/comparator | Current accepted-but-contradictory lane plus adversarial temporary copies with one field changed at a time. |
| Primary criterion | The aligned live lane is accepted and every mission/state/registry frontier mismatch fixture is rejected with a specific error. |
| Veto diagnostics | Stale milestone-00 prose survives; V38 Phase 2 remains current; a missing active plan passes; historical V38 evidence is erased; repository-level control files change. |
| Explanatory diagnostics | JSON formatting, validator output length, test count, diff size, and review agreement. |
| Not concluded | Frontier transition correctness, worker-output safety, target-neutral support, scientific correctness, or product readiness. |
| Preservation artifact | Phase 00 result, reset memo, focused test log, validator outputs, review record, and execution-ledger entry. |

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Promotion status |
| --- | --- | --- | --- | --- | --- |
| Milestone 03 remains active | Live V38 state and audited defect class | Evidence-bound closure is gate-engine work | Repair is misfiled as a new product milestone | Assert active ID in all three artifacts | Reviewed default |
| Preserve V38 history | V38 result/reset records | The unsafe close behavior does not erase work that was actually tested | Historical record is silently rewritten as verified closure | Diff completed records and nonclaims | Required constraint |
| Add explicit frontier binding in prose | Current prose/state drift | Free prose alone cannot be cross-validated reliably | Fragile parser accepts incidental mentions | Adversarial extra/stale mentions test | Reviewed design |
| Test through temporary lane roots | Validator is currently a standalone script | Prevent tests from mutating live control files | Refactor changes CLI output/exit behavior | Live CLI and import-level tests | Reviewed implementation tactic |
| No source implementation in Phase 0 | Master-program ordering | Control authority must be truthful before controller mutation | Documentation claims behavior that does not exist | Result nonclaim and changed-file check | Hard boundary |

## Skeptical Pre-Execution Audit

Before editing:

1. capture `git status --short` and hashes of every allowed existing file;
2. confirm the contradiction still exists rather than copying the audit claim;
3. confirm no other lane is editing a Phase 0 allowed file;
4. verify adversarial fixtures exercise semantic mismatches, not only malformed
   JSON;
5. verify the planned result cannot claim Phase 1 behavior;
6. record why the exact commands below answer the control-truth question.

Material failure of any item requires patching this subplan before execution.

## Required Checks And Tests

Run the focused test first:

```bash
PYTHONPATH=src python3 -m pytest tests/test_audit_replicate_mission_control.py -q
```

The focused test must cover at least:

- aligned live-equivalent fixture accepted;
- mission milestone differs from state;
- state phase or plan differs from mission binding;
- active milestone lacks the matching open repair record;
- repair record plan or phase differs from state;
- active plan path missing;
- required nonclaims removed;
- script entry point preserves machine-readable output and nonzero rejection.

Then run:

```bash
PYTHONPATH=src python3 docs/AIpostdoc/validate_mission_control.py
PYTHONPATH=src python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
PYTHONPATH=src python3 -m py_compile docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
PYTHONPATH=src python3 -m pytest tests/test_audit_replicate_mission_control.py tests/test_audit_replicate_cli.py -q
git diff --check
```

The repository validator is a compatibility check only because the other lane
may be changing it concurrently. A failure attributable solely to preserved
concurrent work is recorded separately and must not be patched from this lane.

## Promotion Criteria

Phase 0 passes only if:

- all focused mismatch tests pass;
- the live lane validator accepts;
- mission prose, state, and milestone 03 expose the same V39 frontier contract;
- the active plan exists and is the V39 master program;
- V38 evidence and nonclaims remain present as historical records;
- only Phase 0 allowed files changed in this lane;
- a compact material review returns `AGREE`, or the documented lower-evidence
  fallback route is accepted without hiding its status;
- the result and reset memo state that no controller behavior was implemented.

## Forbidden Actions And Claims

- Do not edit `src/dynaremcp/audit_replicate.py`, `src/dynaremcp/cli.py`, or
  `tests/test_audit_replicate_cli.py`.
- Do not edit repository-level mission-control files owned by the other lane.
- Do not mark milestone 03 or the whole controller complete.
- Do not delete, relabel, or backfill V38 history as evidence-bound closure.
- Do not start Phase 1 before the Phase 0 result, reset memo, checks, and review
  close.
- Do not claim scientific, target-neutral, worker, pilot, or product progress.

## Repair And Review Loop

For each fixable finding, assign `V39-P00-BNN`, patch this same subplan or the
Phase 0 implementation, rerun the smallest exposing test, rerun the required
checks, refresh the result and review bundle, and resubmit bounded read-only
review. Stop after five unresolved rounds for the same blocker, not after five
total findings.

Claude is advisory only and cannot authorize Phase 1 or broader claims.

## Phase Result And Close Record

Write:

- `docs/AIpostdoc/results/audit_replicate_v39_phase00_control_plane_truth_result_2026_07_11.md`;
- `docs/AIpostdoc/reset_memos/audit_replicate_v39_phase00_control_plane_truth_reset_memo_2026_07_11.md`.

The result must contain the before/after frontier mapping, exact commands and
exit statuses, focused negative cases, changed-file manifest, review trail,
decision table, three-ledger assessment, strongest alternative explanation,
and nonclaims.

## Exact Phase 01 Handoff Conditions

Phase 01 may begin only when the Phase 00 result says `PASSED_WITH_LIMITS`, all
promotion criteria above hold, and the current Phase 01 subplan has been
refreshed against the accepted live schema and reviewed for consistency,
correctness, feasibility, artifact coverage, and boundary safety.

The handoff must state:

```text
phase00_control_plane_truth_accepted
next_phase=phase01_evidence_bound_transitions
implementation_authority=local_phase01_only
phase02_authority=not_granted
```

## Stop Conditions

Stop with a durable blocker result if:

- a Phase 0 allowed file has conflicting concurrent edits that cannot be
  preserved;
- consistent binding would require falsifying or deleting V38 history;
- the validator cannot distinguish the live frontier from an adversarial stale
  copy without an unreviewed schema expansion;
- required review remains unavailable and the authorized fallback condition is
  not satisfied;
- five repair rounds for one blocker fail;
- a human, permission, destructive, or broader-lane boundary appears.
