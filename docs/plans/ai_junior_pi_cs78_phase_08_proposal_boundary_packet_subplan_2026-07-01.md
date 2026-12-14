# CS78 Phase 08 Subplan: Proposal Boundary Packet

Date: 2026-07-01

## Phase Objective

Prepare a proposal-boundary packet and final handoff that state exactly what CS78 adds, what claims remain
forbidden, and what evidence would be needed next. This phase does not edit the proposal text.

## Entry Conditions Inherited From Previous Phase

- Phase 07 benchmark-quality audit accepted.
- All CS78 evidence is preserved in phase artifacts.
- Proposal edits remain out of scope unless separately approved.

## Required Artifacts

- Proposal-boundary packet with allowed claims and non-claims.
- Allowed/non-claim ledger.
- Final CS78 result.
- Updated visible stop handoff.
- Claude final read-only review record for material claim-boundary issues.

## Required Checks, Tests, Reviews

- Validate boundary packet includes all active CS77/CS78 downgrade labels.
- Validate no product, funding, scientific, implementation, or superiority claim appears unless supported by the
  Phase 07 audit.
- Validate blocked or local-only evidence is not described as benchmark victory.
- Run focused boundary validator if implemented; otherwise run local text checks and full self-tests if code changed.
- Claude review for final claim-boundary safety.

## Evidence Contract

| field | contract |
| --- | --- |
| question | What can be safely said after CS78, and what remains blocked? |
| baseline/comparator | CS77 final boundary packet and CS78 benchmark-quality audit. |
| primary criterion | Final packet preserves allowed claims, non-claims, downgrade labels, evidence paths, and next evidence needs without editing proposal text. |
| veto diagnostics | Unsupported product/funding/scientific/readiness/superiority claim; blocked execution implied as success; missing downgrade label; proposal text changed without approval. |
| explanatory diagnostics | Claim ledger and final review trail. |
| not concluded | Anything outside the final allowed-claim ledger. |

## Forbidden Claims Or Actions

- Do not edit proposal text.
- Do not claim proposal acceptance or readiness.
- Do not turn benchmark construction progress into product capability.
- Do not weaken non-claim boundaries to sound more impressive.

## Exact Next-Phase Handoff Conditions

Finish only with:

```text
CS78_FINAL_HANDOFF_COMPLETE_WITH_LIMITS
```

or stop with:

```text
CS78_PHASE_08_PROPOSAL_BOUNDARY_PACKET_BLOCKED
```

## Stop Conditions

Stop if the final packet cannot be made honest from available evidence, if proposal edits are required, or if
Claude/Codex review cannot converge on claim-boundary safety after five rounds for the same blocker.

