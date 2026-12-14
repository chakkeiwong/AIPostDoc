# CS71 Phase 07 Subplan: Non-PR Proof-Slice Expansion Contracts

Date: 2026-06-29

Status:

```text
PHASE_07_COMPLETED_PASS_HANDOFF_TO_PHASE_08
```

## Phase Objective

Create proof-slice contracts for non-PR fixture families so BP, DG, RS, PF, RR, and SI do not remain
specification-only gaps.

## Entry Conditions Inherited From Previous Phase

- PR-01 execution has completed or produced a blocker with clear implications.
- Scorer/runner lessons are available.
- No held-out performance claim has been made.

## Required Artifacts

- non-PR proof-slice contract matrix
- expected run-tree extensions for BP, DG, RS, PF, RR, and SI
- `phase_07_local_checks.md`
- `phase_07_result.md`

## Required Checks, Tests, And Reviews

- Verify every non-PR family has operational evidence requirements.
- Verify no answer-key leakage into future held-out designs.
- Verify strong baselines and thin wrappers can win/tie when they provide equivalent evidence.
- Verify no model/API execution is implied unless separately approved.
- Claude read-only review if CS71 disclosure is approved.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can non-PR fixture families be converted from prose specs into operational proof-slice contracts? |
| baseline/comparator | CS70 fixture index and PR-01 proof-slice contract. |
| primary criterion | Each family has a contract naming run tree, evidence fields, vetoes, fairness rule, and non-claim boundary. |
| veto diagnostics | Family remains prose-only; answer keys leak; safe actions overblocked; strong baselines excluded; runtime/model/YAML action authorized accidentally. |
| explanatory diagnostics | Family coverage matrix. |
| not concluded | Non-PR execution results, held-out performance, product capability. |
| preserving artifact | Phase 07 result. |

## Forbidden Claims And Actions

- Do not execute non-PR model runs unless separately approved.
- Do not expose held-out answer keys.
- Do not claim benchmark victory from contract expansion.
- Do not authorize `.mod`, YAML, runtime/model-file, or product artifacts.

## Exact Next-Phase Handoff Conditions

Advance to Phase 08 only if:

- non-PR contract matrix covers all named families;
- held-out protocol can separate public design sketches from evaluator answer keys.

## Stop Conditions

Stop if non-PR contracts require scientific/model-file decisions outside CS71, or if avoiding answer-key
leakage requires a human evaluator-boundary decision.
