# H7R3 Scholarly Harness Repair And Recoverable Comparison Plan

Date: 2026-07-21

Status: `EXECUTED_DETERMINISTIC_PREFLIGHT_COMPLETE_MODEL_AUTHORIZATION_PENDING`

## Objective

Repair the two failures exposed by H7/H7R2 and prepare a new deterministic
comparison boundary:

1. A persistent conversational worker must never be silently retried after a
   local edit/readback failure. Its arm must become an explicit terminal veto.
2. Rendered-page scope must be derived from the controller's post-edit artifact,
   not accepted from an inconsistent worker page declaration.
3. A new `h7r3` contract and implementation namespace must be frozen and
   preflighted without resuming H7/H7R2 or launching a model-backed call.

The scientific question remains:

> Does durable argument state and ordered regression improve long-horizon
> scholarly authoring relative to a recoverable direct-prompt baseline while
> preserving source, mathematical, and claim boundaries?

This plan does not edit M7, integrate the readability skill, build a DSGE
model, or claim that deterministic harness tests establish readable writing.

## Evidence Contract

Primary engineering criterion: a failed persistent-worker validation leaves no
logical action in `running`, marks the affected arm as `arm_vetoed`, preserves
the attempt and workspace evidence, and prevents retry or ranking of that arm.

Secondary engineering criterion: a candidate edit is validated against the
controller-computed post-edit rendered-page map and rejects stale or extra
worker declarations without changing the accepted artifact.

Comparison criterion: the new contract passes deterministic contract, scope,
budget, restart, and fixture checks and reaches a new authorization boundary
with zero model calls.

Hard vetoes:

- H7/H7R2 fixture, run, contract, or result mutation;
- implementation or contract drift after preflight;
- persistent arm failure represented as retryable or still `running`;
- page scope accepted from worker output when it disagrees with controller
  evidence;
- insufficient worst-case call reservation;
- model-backed execution during this repair;
- a deterministic result promoted to a writing-quality or scientific claim.

Diagnostics only: token count, page count, packet count, compilation success,
test count, and number of populated fields.

## Design Decision: Persistent B0 Boundary

Persistent conversation state is not rollback-capable. H7R3 therefore treats
the persistent B0 arm as non-retryable after any post-call validation failure:

```text
call -> local artifact validation -> accepted
                         \-> arm_vetoed (terminal, preserved evidence)
```

The primary recoverable baseline remains fresh-call B1. B0 is retained only as
a diagnostic arm and cannot contribute to a promotion or ranking decision if it
fires its veto. This is an explicit limitation, not a claim that a remote
conversation can be restored.

## Skeptical Plan Audit

### Wrong baseline

The plan does not compare against the invalid H7/H7R2 runs. It preserves the
same B1/C1/C2 ladder and labels persistent B0 diagnostic-only when recovery is
not possible. This prevents an unrecoverable arm from contaminating a ranking.

### Proxy promotion

Controller state, page maps, compilation, and tests are engineering screens.
They cannot promote readability, source fidelity, or scientific correctness.
The next model run remains unauthorized until this plan's deterministic gates
pass.

### Hidden state and transaction risk

The remote B0 thread cannot be rolled back. The arm-veto transition is the only
honest recovery boundary. Workspace restoration is allowed only for fresh-call
arms whose conversation is not persistent.

### Pagination assumption

Worker-reported pages are treated as an observation to cross-check, not as the
source of truth. The controller computes the active-unit page map after the
candidate artifact is rendered and requires exact agreement.

### Budget and stop conditions

The new contract must reserve mandatory actions, conditional repairs, fresh
retry reserve, and failure allowance before launch. Any infeasible preflight
stops before a model call. The plan ends at the new explicit authorization
boundary.

### Scholarly validity

H7R3 uses the repaired h7r2 source-bound fixture contract and keeps its
mechanism, estimand, timing, shock-history, and claim-boundary obligations.
Fixture acceptance remains engineering/evaluation evidence only.

Audit verdict: `PASS_WITH_EXPLICIT_PERSISTENT_ARM_NONRETRYABLE_BOUNDARY`.

## Execution Steps

### R3.1 Controller repair

- Add a controller-derived post-edit page-map check.
- Add explicit `arm_vetoed` and `persistent_validation_veto` states.
- Atomically close failed persistent actions and their call records.
- Prevent `next_action` from selecting actions in vetoed arms.
- Preserve raw output, manifest, pre-state, candidate workspace, and failure
  reason.

### R3.2 Regression tests

Add deterministic tests for:

- stale worker page declarations;
- post-edit page-map mismatch;
- persistent validation failure terminally vetoing the arm;
- no retry after a persistent veto;
- no action left `running` after the failure;
- fresh-call validation failure still restoring and retrying;
- unchanged H7/H7R2 recovery behavior.

### R3.3 New namespace and preflight

- Create `tests/fixtures/scholarly_harness/h7r3/` from the immutable h7r2
  fixture content, with a new contract schema/hash and the adjusted condition
  description.
- Recompute the implementation manifest and fixture hashes.
- Run contract validation, deterministic schedule preflight, fixture builds,
  focused tests, and mission validators.
- Record zero model calls and the exact new worst-case ceiling.

### R3.4 Closeout

Write one result record and one reset memo that state what was repaired, what
was tested, what remains unproved, and the exact human authorization boundary.

Execution outcome: complete through deterministic preflight. The result record
and reset memo are:

- `docs/AIpostdoc/results/ai_junior_pi_long_horizon_scholarly_authoring_harness_h7r3_repair_result_2026_07_21.md`
- `docs/AIpostdoc/reset_memos/ai_junior_pi_scholarly_harness_h7r3_repair_reset_memo_2026_07_21.md`

No model-backed call was launched. The next frontier is a new explicit human
authorization decision, not an automatic continuation.

## Nonclaims

This plan cannot establish model superiority, blind-reader advantage, general
writing capability, scientific correctness, publication readiness, context-rot
elimination, or improvement to M7. Those require a valid, replicated,
model-backed and independently read comparison after authorization.
