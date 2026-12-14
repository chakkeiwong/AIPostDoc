# Phase 5Y Plan Fresh-Codex Review R1

Date: 2026-07-13

Target: open, noncomparative, bounded repair-loop development diagnostic.

Reviewer: fresh `fork_turns="none"` Codex read-only reviewer. The first review
worker was interrupted after failing to return a bounded verdict; its partial
inspection is not used as review evidence. A fresh replacement reviewer read
only the Phase 5Y plan and returned the findings below.

## Verdict

```text
REVISE
```

## Material Findings

1. The proposed hash change plus lexical field checks could still accept a
   keyword-bearing but contradictory PI packet, so the inherited generic packet
   could launder a task-grounded handoff claim.
2. `no-state-change` and infrastructure outcomes were underspecified, leaving
   post-outcome discretion about whether blocks, timeouts, incomplete outputs,
   tool use, or spawn failure consume a turn or permit retry.
3. The handoff could promote `C0`-only direct-executor closure into a
   controller-mechanism feasibility result despite materially different
   processor semantics.
4. Required artifacts did not preserve worker task/agent identifiers,
   `fork_turns` configuration, or supervisor tool/followup attestations.

## Visible Repairs

- Added frozen record-linked assertions plus a five-row substantive consistency
  veto with exact packet quotes and contradiction checks. Deterministic lexical
  checks now nominate only; they cannot close the branch alone.
- Defined no state change solely as equality of pre/post
  `PublicSeedState.sha256`; every requested invocation consumes one slot, and
  spawn failure, timeout, incomplete/missing response, or observed tool use
  stops the branch without retry.
- Qualified the successor decision by branch: only `C5` closure can support a
  controller-processed candidate-feasibility result; `C0`-only closure cannot.
- Added an invocation manifest with requested and returned worker identities,
  `fork_turns="none"`, prompt/response bindings, completion status, budget, and
  root attestations. The record is explicitly not independent proof of platform
  isolation or hidden-tool absence.

No worker-facing Phase 5Y implementation or response exposure occurred before
these repairs.

## Focused Rereview

The same bounded reviewer reread only the revised plan against the four R1
findings and returned:

```text
No material findings. All four R1 defects are materially closed.

VERDICT: AGREE
```

This agreement supports pre-exposure implementation and mutation tests only.
It does not authorize worker execution, establish closure, or certify a
comparative, product, scientific, G4/G5, or supervision-interval claim.
