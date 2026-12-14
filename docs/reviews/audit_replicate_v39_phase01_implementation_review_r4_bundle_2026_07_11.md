# Audit-Replicate V39 Phase 01 Implementation Review R4 Bundle

Date: 2026-07-11

Review name: `audit-replicate-v39-phase01-implementation-r4`

Supervisor/executor: Codex

Reviewer: Claude Opus read-only reviewer at max effort

## Role And Scope Boundary

Review only the bounded Audit-Replicate artifacts and source/test regions named
below. Do not edit files, run mutating commands, launch agents, inspect the
whole repository, or act as execution authority. Do not inspect the concurrent
AI Junior PI Phase 4 lane.

This review can accept or revise V39 Phase 01 local controller engineering. It
cannot authorize Phase 02 implementation, worker/model calls, retrieval,
scientific runtimes, model/data edits, publication, commit/push, product
claims, or scientific claims.

## Objective

Decide whether V39 Phase 01 now has a coherent fail-closed evidence-bound
frontier and durable scheduler-operation contract, with particular emphasis on
the repaired `action_completed` journal semantics, post-finalization
cross-ledger correlations, and exact V38/V39 scheduler-row compatibility.

The exact residual question is:

```text
Can a completed scheduler journal or finalized scheduler ledger set be
self-consistently forged, replayed under caller retry arguments, or recovered
after a crash in a way that changes mode, selected node, verdict, accepted
action, stop condition, or frontier authority without validation blocking?
```

## Exact Review Binding

Aggregate SHA-256 over sorted path-bearing `sha256sum` rows for the eight named
files plus all 47 regular files under the frozen V38 fixture:

```text
f733773e4cf2ae04f2993a77190c4c5518b5981479a059c330a5c890ef54658c
```

Named file hashes:

```text
0f6fc2a9142fbccb4848d2bf716ed825e44fd724528ba803aed83f4a4d289be0  src/dynaremcp/audit_replicate.py
4b23deebc9d05e9f0c38dced96c14115cb672c671e629a0812f2a0f00d86c17e  src/dynaremcp/cli.py
5389f768bea4551a06732ad033ed1f059f3dceb84d64572d38286c64c2665bda  tests/test_audit_replicate_cli.py
8bfc64d26dc548feae2df7fd8f25e1c71348c041d95c2cb3b38fc444fb9f9c8e  docs/plans/audit_replicate_v39_controller_repair_master_program_2026_07_11.md
78f87c0fe375ace71b017c55b5fef7fdebf6dae0e1c75d8cc3f98fd4e3cb95dd  docs/plans/audit_replicate_v39_phase01_evidence_bound_transitions_subplan_2026_07_11.md
eac42f770dfa71200a7ea40814083200cbb977978f02b62efe10c08c56804d09  docs/plans/audit_replicate_v39_phase02_target_neutral_run_subplan_2026_07_11.md
a913cb1eab8218f4e55874ce8f84933eb5be229ab9ff8486bfbebacdb9f55208  docs/AIpostdoc/results/audit_replicate_v39_phase01_evidence_bound_transitions_result_2026_07_11.md
0378fe865f1deae11a545a9e41634874f8f1fb2078097956c0b6e04063d47c07  docs/AIpostdoc/reset_memos/audit_replicate_v39_phase01_evidence_bound_transitions_reset_memo_2026_07_11.md
```

Frozen fixture manifest aggregate:

```text
1ac097399257f57ebb005fa0cede2bb1344f646b2e403ebdc72fe5eb321cce40  tests/fixtures/audit_replicate_v38_golden (47 files)
```

Recompute the full binding only if needed:

```bash
paths='src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py tests/test_audit_replicate_cli.py docs/plans/audit_replicate_v39_controller_repair_master_program_2026_07_11.md docs/plans/audit_replicate_v39_phase01_evidence_bound_transitions_subplan_2026_07_11.md docs/plans/audit_replicate_v39_phase02_target_neutral_run_subplan_2026_07_11.md docs/AIpostdoc/results/audit_replicate_v39_phase01_evidence_bound_transitions_result_2026_07_11.md docs/AIpostdoc/reset_memos/audit_replicate_v39_phase01_evidence_bound_transitions_reset_memo_2026_07_11.md'
{ sha256sum $paths; find tests/fixtures/audit_replicate_v38_golden -type f -print0 | LC_ALL=C sort -z | xargs -0 sha256sum; } | LC_ALL=C sort | sha256sum
```

Do not review a changed binding as if it were this R4 target.

## Bounded Artifacts To Inspect

Use narrow reads only. Do not read either source or test file in full.

1. Scheduler execution and operation journal:

```bash
sed -n '3280,4275p' src/dynaremcp/audit_replicate.py
```

Pay particular attention to:

- `_prepare_scheduler_operation_transaction`;
- `_complete_scheduler_operation`;
- `_finalize_scheduler_operation`;
- `_recover_scheduler_operation_transaction`;
- `_canonical_scheduler_outcome`;
- `_validate_completed_scheduler_operation`;
- `_validate_scheduler_operation_transaction`;
- `_validate_scheduler_operation_pre_state`.

2. Finalized-ledger validators and correlations:

```bash
sed -n '10340,10955p' src/dynaremcp/audit_replicate.py
```

3. Scheduler concurrency, crash, and forgery tests:

```bash
sed -n '2120,2255p' tests/test_audit_replicate_cli.py
sed -n '2700,3335p' tests/test_audit_replicate_cli.py
```

4. Frozen V38 provenance contract, without reading the fixture tree broadly:

```bash
sed -n '1,220p' tests/fixtures/audit_replicate_v38_golden/README.md
sed -n '1,260p' tests/fixtures/audit_replicate_v38_golden/fixture_manifest.json
```

5. Phase contracts, using only the relevant regions:

```bash
sed -n '80,245p' docs/plans/audit_replicate_v39_phase01_evidence_bound_transitions_subplan_2026_07_11.md
sed -n '310,435p' docs/plans/audit_replicate_v39_phase01_evidence_bound_transitions_subplan_2026_07_11.md
sed -n '459,525p' docs/plans/audit_replicate_v39_phase01_evidence_bound_transitions_subplan_2026_07_11.md
sed -n '17,57p' docs/plans/audit_replicate_v39_phase02_target_neutral_run_subplan_2026_07_11.md
sed -n '145,275p' docs/plans/audit_replicate_v39_phase02_target_neutral_run_subplan_2026_07_11.md
sed -n '288,337p' docs/plans/audit_replicate_v39_phase02_target_neutral_run_subplan_2026_07_11.md
sed -n '202,286p' docs/plans/audit_replicate_v39_controller_repair_master_program_2026_07_11.md
sed -n '1,285p' docs/AIpostdoc/results/audit_replicate_v39_phase01_evidence_bound_transitions_result_2026_07_11.md
sed -n '1,125p' docs/AIpostdoc/reset_memos/audit_replicate_v39_phase01_evidence_bound_transitions_reset_memo_2026_07_11.md
```

## Prior Review Trail

- R1 found migration atomicity gaps, missing historical V38 endpoint binding,
  and lack of a real frozen V38 fixture. Repaired.
- R2 found concurrent scheduler lost-row risk and unsafe incomplete migration
  preparation recovery. Repaired.
- R3 found that heartbeat, action transition/stop, and progress were not one
  crash-recoverable scheduler operation. Repaired with a durable operation
  journal and canonical operation IDs.
- The supervisor's post-R3 skeptical audit found that `action_completed`
  validation checked shape but not deterministic semantics. The current R4
  binding adds canonical outcome/progress/post-state replay, exact correlated
  transition/stop checks, and durable post-finalization correlations.
- The post-R3 strict-schema patch then regressed frozen V38 heartbeat
  migration. `V39-P01-B04` now preserves the anchor-bound V38 heartbeat schema,
  requires strict V39 fields after the prefix, and restores strict validation
  of the blocker list already present in V38 progress rows.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Engineering question | Do evidence-bound frontier transitions, exact V38 migration, and scheduler mutation/recovery now fail closed under interruption, concurrency, and semantic tampering? |
| Exact baseline | V38 frozen fixture and the Phase 01 plan; R3 binding `6a4e9861ce119050f62379cbfb16d88d98597c1ea52d842e46ebb9f75ea8e4d6` before the completed-journal repair. |
| Primary criterion | Every effective close is backed by a validated append-only transition; every scheduler mutation is one durable operation whose stored invocation, canonical heartbeat, action witness, outcome, progress row, and pre/post commitments agree exactly. |
| Veto diagnostics | Caller retry arguments change recovery; `action_completed` payload can disagree with its correlated transition/stop; heartbeat/progress mode or selected node can diverge; accepted close lacks one exact transition; stop progress disagrees with its stop row; crash loses/duplicates a row; V38 provenance is invented; Phase 02 weakens the inherited contract. |
| Explanatory diagnostics | Test count, line count, runtime, and review agreement. |
| Not concluded | Cryptographic authenticity against an attacker allowed to rewrite every authority artifact; target-neutral paper support; worker safety; scientific truth; replication success; product readiness. |

## Local Evidence On This Binding

All commands deliberately used `CUDA_VISIBLE_DEVICES=-1` before Python import.

```text
exact V38/V39 schema diagnostic: 7 passed, 188 deselected
former migration/scheduler failure cluster: 50 passed, 145 deselected
full Audit-Replicate suite: 195 passed
combined AI Junior PI CLI + Audit-Replicate suite: 295 passed
both mission-control validators: accepted, zero errors
Python compilation: passed
git diff --check: passed
full repository diagnostic: 851 passed, 1 skipped, 78 subtests passed
```

No repository test failed on this binding. Two TensorFlow Probability
deprecation warnings are explanatory only.

## Required Skeptical Checks

1. Trace normal and crash recovery for `continue_once`, accepted/rejected
   `close_selected_node`, and accepted/rejected `attempt_stop`.
2. Confirm `action_completed.post_action_state` intentionally commits the
   action state before progress append, while pre-state strips only the exact
   operation ID during recovery.
3. Check that the canonical replay derives the action result from the stored
   invocation and the unique correlated transition/stop, not from caller retry
   arguments or stored outcome fields.
4. Check that a progress row already appended before a crash must equal the
   canonical stored progress row exactly.
5. Check post-journal validation: heartbeat/progress mode, selected node,
   frontier snapshot, accepted verdict, transition node, stop condition, and
   operation ID must agree.
6. Look for any path where malformed but self-consistent journal fields can
   delete the journal, append progress, close a node, or accept a stop.
7. Check that Phase 02 inherits scheduler journal/correlation semantics and
   remains a draft requiring new explicit authorization. Confirm the master
   program's Phase 3A/3B split does not imply that quarantined proposals may
   bypass the frozen-definition rule.
8. Confirm exact V38 progress and heartbeat schemas are distinguished only for
   the anchor-bound historical prefix and that post-prefix copied V38 rows fail
   strict V39 validation.
9. Separate a material correctness blocker from a hardening suggestion. Do not
   return `AGREE` if a material silent default or untested authority path
   remains.

## Required Output

Return concise findings with severity and exact file/line or function
references. State explicitly whether the R4 binding above was reviewed. End
with exactly one final line:

```text
VERDICT: AGREE
```

or

```text
VERDICT: REVISE
```
