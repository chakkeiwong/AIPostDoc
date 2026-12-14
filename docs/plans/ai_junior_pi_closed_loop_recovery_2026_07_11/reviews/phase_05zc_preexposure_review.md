# Phase 5ZC Pre-Exposure Review

Date: 2026-07-13

Reviewer: fresh Codex read-only reviewer

Scope: Phase 5ZC pre-exposure execution integrity after the original review
findings were repaired. The review was not a scientific-content verdict and
did not authorize worker effects or broader claims.

## Review History

The first completed review returned `REVISE` because response absence did not
consume a slot, manifest rows were not reconciled with the first replay stop,
and prompt invariance was circular. A focused rereview confirmed those three
repairs but returned `REVISE` because the execution-freeze binding set was not
exact and dispatch-before-launch was only a boolean attestation.

The final repair added:

- an exact unique execution-freeze role/path/hash/size set and zero-slot check;
- an exclusive-create and fsynced per-slot dispatch receipt;
- an atomically updated manifest written before collaboration spawn;
- exact receipt-file, embedded-receipt, row, prompt, and recorder bindings;
- a completion-only finalizer that preserves any nonempty raw response for
  replay, including malformed or oversized output;
- a step-2 gate requiring a successful step-1 replay;
- focused negative tests for the discovered failure modes.

Root-reported final checks supplied to the reviewer were `18 passed` focused,
`201 passed` selected regressions, live validator accepted with zero slots,
and no manifest, receipt, or response file present.

## Final Verdict

The replacement fresh reviewer reported:

> No material unresolved findings.
>
> VERDICT: AGREE

Evidence boundary: actual dispatch ordering is supported by root tool
chronology plus the exclusive local receipt, not by a platform attestation.
It cannot establish worker identity, context isolation, model identity,
reliability, general transfer, or scientific correctness.
