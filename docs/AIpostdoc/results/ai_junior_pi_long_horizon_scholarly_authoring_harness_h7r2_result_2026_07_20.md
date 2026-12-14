# H7R2 Scholarly Harness Comparison Result

Date: 2026-07-20

Status: `continuation_veto_b0_persistent_edit_readback_state_unknown`

Run: `/tmp/scholarly_harness_h7r2_live_2026_07_20`

## Decision

The authorized h7r2 comparison is closed as incomplete evidence. It cannot be
scored or used to rank B0/B1/C1/C2 because the persistent B0 author thread and
workspace advanced through an edit whose rendered readback failed validation.
Retrying or manually repairing that frontier would change the frozen
comparison surface and could not establish a comparable B0 condition.

This is a continuation veto for the comparison, not a rejection of the
scientific writing direction or of the harness research question.

## Evidence Before Veto

- Attempts consumed: `12` of the frozen maximum `74`.
- Accepted attempts: `10`.
- Failed-counted attempts: `2`.
- f101 C1 completed both units, including independent semantic verifiers.
- f101 B0 unit-001 completed diagnosis, edit/readback, and verifier after one
  malformed packet-binding response was preserved and retried in a new attempt.
- f101 B0 unit-002 diagnosis completed.
- f101 B0 unit-002 edit attempt compiled and changed only the active unit, but
  its output declared rendered pages `[4,5,6]` while the current post-edit unit
  map was `[4,5]`. The controller rejected the readback.

## Failure Classification

| Ledger | Verdict |
| --- | --- |
| Engineering correctness | `continuation_veto`: a persistent B0 edit validation failure leaves the worker conversation and candidate workspace advanced; the frozen recovery path cannot safely retry or restore this state. |
| Scholarly argument | Not adjudicated at the whole-comparison level. The accepted C1 f101 unit verifiers are local evidence only. |
| Statistical/comparative inference | Not available. The run is incomplete and conditions are not comparable. |
| Live dossier | Unchanged. No M7 or industry-DSGE source was edited. |

## Preserved Artifacts

- Every model attempt remains under an immutable attempt directory, including
  the malformed B0 verifier response at `attempt-0001` and its successful
  retry at `attempt-0002`.
- The B0 edit failure has its raw output, invocation manifest, pre-state, and
  changed candidate workspace preserved.
- The run contract hash remains
  `0f71ceec6106e3757d06c8cfb3a7b4ab4b8f3e267b0aa67e10ad337accef6591`.

## What This Does Not Establish

- No condition is viable or superior on the h7r2 comparison.
- C1's local f101 acceptance does not certify whole-document readability.
- The malformed verifier response does not establish a model-quality failure;
  it establishes a protocol failure that was successfully retried once.
- The B0 pagination failure does not establish a scholarly failure; it exposes
  a persistent-worker recovery boundary in the harness.
- No universal writing capability, scientific correctness, publication
  readiness, or live-dossier improvement claim is justified.

## Required Next Repair Before Any New Authorization

1. Preserve this run as immutable evidence; do not resume it.
2. Repair the frozen harness implementation so a persistent B0 validation
   failure is either prevented before the worker can advance or is represented
   as an explicit comparison veto without a `running` logical action.
3. Add a regression test for a B0 edit that changes rendered pagination and
   fails readback, asserting that recovery cannot silently retry or leave the
   run ambiguously active.
4. Re-freeze the implementation manifest and contract in a new revision
   namespace. Do not mutate h7r2 or reuse its outputs.
5. Request a new explicit authorization only after deterministic preflight of
   the repaired revision.

