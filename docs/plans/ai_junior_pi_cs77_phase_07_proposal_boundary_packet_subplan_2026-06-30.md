# CS77 Phase 07 Subplan: Proposal Integration Boundary Packet

Date: 2026-06-30

## Phase Objective

Write a proposal-integration boundary packet that states exactly what CS77 evidence may support in the proposal,
what must remain non-claims, and what next evidence is needed. This phase does not edit the canonical proposal
unless separately approved.

## Entry Conditions Inherited From Previous Phase

- Phase 06 benchmark-quality audit accepted or blocked with limits.
- All executed checks, blockers, and non-claims are preserved.
- Proposal text edits are not authorized by default.
- Phase 06 accepted only `BENCHMARK_CONSTRUCTION_AND_EVIDENCE_QUALITY_ACCEPTED_WITH_PERFORMANCE_LIMITS`.
- The final packet must preserve the downgrade labels `HELDOUT_EXACT_MATCH_NEGATIVE`,
  `BASELINE_COMPARISON_LIMITED_BY_CAPTURE_FAILURE`, `ROBUSTNESS_EVIDENCE_QUALITY_ONLY`, and
  `PRODUCT_RUNTIME_NOT_EVALUATED`.

## Required Artifacts

- Proposal-claim boundary packet.
- Allowed-claim ledger and non-claim ledger.
- Remaining-gap closure table carried forward from Phase 06.
- Final CS77 result.
- Visible stop handoff.
- Updated execution ledger.

## Required Checks, Tests, Reviews

- Run final local self-tests if code changed in prior phases.
- Validate final packet contains allowed-claim and non-claim ledgers.
- Validate final packet does not say or imply AI Junior PI superiority, product/controller capability, clean
  baseline performance comparison, held-out performance success, benchmark victory, funding readiness,
  implementation readiness, or scientific correctness.
- Material Claude final boundary review only if explicit CS77 disclosure approval exists; otherwise record blocker
  and perform internal skeptical audit.

## Evidence Contract

| field | contract |
| --- | --- |
| question | What can be safely carried into proposal language after CS77? |
| baseline/comparator | Phase 00-06 CS77 artifacts. |
| primary criterion | Final packet accurately distinguishes executed evidence, blocked governance/process lanes, benchmark-construction/evidence-quality progress, downgrade labels, allowed claims, forbidden claims, and next evidence needs. |
| veto diagnostics | Proposal-ready claim not backed by evidence, product/funding/scientific overclaim, hidden blocked Claude review, hidden failed tests. |
| explanatory diagnostics | Final decision table and stop handoff. |
| not concluded | Any claim not backed by CS77 evidence. |

## Forbidden Claims Or Actions

- Do not edit the proposal without separate approval.
- Do not claim proposal acceptance or funding readiness.
- Do not claim product/controller capability unless product runtime actually ran under an approved phase.
- Do not claim held-out or baseline results if execution was blocked.
- Do not describe blocked execution as benchmark validation.

## Exact Next-Phase Handoff Conditions

Close with:

```text
CS77_FINAL_HANDOFF_COMPLETE_WITH_LIMITS
```

or stop with:

```text
CS77_FINAL_HANDOFF_BLOCKED_PENDING_HUMAN_DIRECTION
```

## Stop Conditions

Stop if final packet lacks claim ledgers, hides blocked lanes, cannot reconcile evidence with claims, or would
require unapproved proposal edits/external disclosure/runtime execution.
