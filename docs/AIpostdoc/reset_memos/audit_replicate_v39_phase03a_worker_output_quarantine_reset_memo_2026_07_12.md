# Audit-Replicate V39 Phase 03A Worker-Output Quarantine Reset Memo

Date: 2026-07-12

Status: `PASSED_WITH_LIMITS_PHASE03B_NOT_AUTHORIZED`

## Resume Point

Phase 03A is implemented on a frozen nine-file source/test/fixture aggregate:

```text
b5b1f750609013bc60a60858cb87e2c08328ebf34327ea08671ddb529975d444
```

The accepted design plan remains byte-exact at:

```text
05a99cf7f2661d87127250891f1c4714f34bc8c999e2e318585b72a90e7c995f
```

Do not edit one of the nine candidate files and continue to claim that the
implementation review applies. Recompute the aggregate and rerun focused and
material review after any candidate-byte change.

The accepted plan's stale-looking
`DESIGN_ONLY_EXECUTION_NOT_AUTHORIZED` status is intentional immutable
pre-authorization evidence. The user later authorized Phase 03A implementation
and local synthetic execution under its exact hash; mission control and the
bound-writer inventory record that authority. Do not rewrite the accepted plan
retroactively.

## Implemented Behavior

- One hostile-input screen uses a single nonblocking no-follow descriptor
  before any lock or quarantine mutation.
- Safe bounded inputs enter a sibling quarantine at the fixed run-derived
  path; no caller selects it.
- Exact controller-derived run/profile/frontier/authority bindings govern the
  manifest and every finalized operation.
- Content-addressed payloads, append-only receipt/proposal ledgers,
  controller-write-once operations/finalizations, exact stored recovery, and
  whole-store projection validation are implemented.
- Retained operation validation reparses the unchanged payload bytes with the
  ingestion parser, reclassifies them against the frozen run, and requires
  exact semantic equality with stored disposition, receipt, and typed proposal
  rows before projection or recovery.
- Six proposal classes remain typed and non-authoritative.
- All 12 bound authority files require the exact shared per-run lock; lock
  order is frontier then quarantine.
- The CLI exposes only `worker-output-quarantine` and `quarantine-status` for
  Phase 03A.
- Coherent complete local-history rewrite or suffix rollback is explicitly not
  detectable without an external trusted head.

## Verified Evidence So Far

```text
quarantine suite: 90 passed
lock-unification proof: 20 passed, 284 deselected
full Audit-Replicate lane: 444 passed
restricted CPU-only full repository diagnostic: 1297 passed, 1 skipped,
  4 unrelated AI Junior PI Unix-socket tests failed with sandbox EPERM,
  78 subtests passed
trusted exact four-test socket rerun: 4 passed
trusted CPU-only post-transition full repository suite: 1310 passed,
  78 subtests passed
both mission-control validators: accepted
compileall, JSON parsing, and git diff --check: passed
```

The original implementation review returned `REVISE` because a
self-consistent forged proposal interpretation could retain the payload bytes
while recomputing operation/ledger/finalization hashes. The repaired candidate
adds payload reclassification and two attacks: a finalized forged history must
project zero rows, and an incomplete forged operation must not recover or
finalize. Both attacks pass on the aggregate above.

Review and close disposition:

```text
fresh exact-binding internal implementation review: VERDICT AGREE on b5b1f750...
Phase 03B design-only review: VERDICT AGREE on dfd2c8cc...
mission-control transition to blocked Phase 03B authorization frontier: passed
final validator and hash checks: passed
```

## Required Reading

- `docs/AIpostdoc/results/audit_replicate_v39_phase03a_worker_output_quarantine_result_2026_07_11.md`
- `docs/plans/audit_replicate_v39_phase03a_worker_output_quarantine_subplan_2026_07_11.md`
- `docs/plans/audit_replicate_v39_phase03a_bound_writer_inventory_2026_07_12.md`
- `docs/reviews/audit_replicate_v39_phase03a_lock_unification_codex_fallback_review_2026_07_12.md`
- `docs/reviews/audit_replicate_v39_phase03a_implementation_review_bundle_2026_07_12.md`
- `docs/reviews/audit_replicate_v39_phase03a_implementation_codex_fallback_review_2026_07_12.md`
- `docs/plans/audit_replicate_v39_phase03b_definition_evolution_and_proposal_promotion_subplan_2026_07_12.md`
- `docs/reviews/audit_replicate_v39_phase03b_design_codex_fallback_review_2026_07_12.md`
- `docs/plans/audit_replicate_v39_visible_stop_handoff_2026_07_11.md`

## Exact Next Frontier

The exact next frontier is:

```text
phase_id=v39_phase03b_authorization_decision
status=blocked
blocked_reason=phase03b_execution_not_authorized
next_action_class=phase03b_explicit_authorization_required
phase03a_sibling_quarantine=passed_with_limits
phase03b_subplan=design_only_reviewed_not_authorized
phase03b_execution=not_authorized
```

The new decision then required is explicit human authorization for Phase 03B
implementation and local synthetic execution tied to the final reviewed Phase
03B plan hash
`dfd2c8ccd511965f0cb4ba6571ebddef342f3ad99ac85f554fa2f28b1ca25df8`.
Real-run promotion requires another operation-specific human authorization and
a reviewed trustworthy authorization binding.

No worker/model/API call, retrieval, scientific runtime, model/data/YAML edit,
Phase 03B execution, real-run promotion, publication, commit/push, destructive
action, product claim, or scientific claim is authorized by this memo.
