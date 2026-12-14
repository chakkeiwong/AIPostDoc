# Reset Memo: Audit-Replicate V39 Phase 01 Evidence-Bound Transitions

Date: 2026-07-11

Status: `PHASE0_1_PASSED_WITH_LIMITS_PHASE2_NOT_AUTHORIZED`

## Live Position

Phase 00 control-plane truth is accepted. The frozen-V38 heartbeat regression
is repaired without changing fixture bytes or relaxing post-prefix V39 rows.
All local verification passes. The fresh exact-binding internal Codex fallback
R4 review returned `AGREE` with no material correctness finding. Claude was
policy-blocked before process creation and no repository content was sent.
Phase 01 is closed with local limits; Phase 02 remains explicitly unauthorized.

The live lane is now stopped at:

```text
milestone_id=arc_milestone_03_gate_engine
phase_id=v39_phase02_authorization_decision
blocked_reason=phase02_execution_not_authorized
next_action_class=phase02_explicit_authorization_required
```

This is an authorization decision surface, not active Phase 02 execution. Do
not change it to an executing Phase 02 state without new explicit authority.

## What Changed

- Frontier definitions and typed close gates are canonical-hash anchored.
- Effective status replays append-only validated transitions.
- `frontier-close` is the only closure implementation.
- Scheduler close delegates to `frontier-close` and requires evidence.
- Manifest/artifact paths must be contained run-relative regular files.
- The controller recomputes size, SHA-256, and a fixed small validator set.
- Every authority consumer revalidates definitions, transition, manifest, and
  evidence bytes.
- Exact V38 BGS runs require explicit idempotent migration.
- Raw legacy `closed` remains `legacy_unverified_closed`.
- Caller-declared endpoint passage fails pending a future evidence schema.
- Definition append/change remains blocked pending a reviewed protocol.
- Future worker-output work is split: Phase 3A quarantines receipts/proposals
  without authority mutation; Phase 3B must separately prove append-only,
  crash-atomic definition evolution before promotion.

## Evidence

- exact V38/V39 schema diagnostic: 7 passed, 188 deselected;
- former migration/scheduler failure cluster: 50 passed, 145 deselected;
- Audit-Replicate suite: 195 passed;
- required combined suite: 295 passed;
- reviewed implementation-boundary repository suite: 851 passed, 1 skipped,
  78 subtests passed;
- terminal-state lane mission-control adversarial suite: 23 passed;
- terminal-state repository suite: 866 passed, 1 skipped, 78 subtests passed;
- both mission-control validators accepted without warnings;
- compile and `git diff --check` passed;
- no Phase 02 target-neutral or worker-output implementation symbol was added.

Exact implementation hashes are recorded in the Phase 01 result.

## Important Semantics

Do not infer closure from `frontier_node_ledger.jsonl` status. A definition row
with raw `closed` but no valid transition is unverified and stays on the open
safe frontier.

Do not infer migration eligibility from similarity. Only the exact canonical
V38 BGS node, canonical JSONL bytes, absent V39 authority files/gate, and V38
endpoint contract may migrate. Unknown or mixed state fails with zero writes.

Do not treat the evidence validator as scientific review. It validates a fixed
local engineering evidence object and its bytes, not paper truth.

## Concurrent Lane

Another agent owns repository-level AI Junior PI recovery files. This lane
edited only the Phase 01 source/CLI/test files and its own V39 documentation.
Preserve all unrelated worktree changes.

## Next Frontier

Hard-stop and ask for a new human decision before executing:

- target-neutral profiles;
- non-BGS initialization;
- any Phase 02 command;
- external retrieval or scientific runtime;
- detached/nested execution;
- commit/push or destructive action;
- new external disclosure.

## Nonclaims

This is local evidence-bound controller correctness for one seeded BGS
frontier. It is not generic paper support, worker-output safety, endpoint
evidence, scientific correctness, exact replication, product readiness,
publication readiness, or unsupervised autonomy.
