# CS71 Phase 08 Subplan: Held-Out Protocol And Blinding Package

Date: 2026-06-29

Status:

```text
PHASE_08_COMPLETED_PASS_HANDOFF_TO_PHASE_09
```

## Phase Objective

Create a held-out protocol and blinding package that prevents seed fixtures, public design sketches, or
scorer tuning from being treated as held-out performance.

## Entry Conditions Inherited From Previous Phase

- Seed and non-PR proof-slice contracts are clearly separated from held-out designs.
- Scorer criteria are frozen and versioned.
- No held-out execution has occurred.

## Required Artifacts

- held-out protocol document
- evaluator answer-key separation plan
- no-tuning-after-unblind rule
- held-out manifest template
- `phase_08_local_checks.md`
- `phase_08_result.md`

## Required Checks, Tests, And Reviews

- Verify public held-out design sketches do not include pass checklists.
- Verify answer keys live in a separate evaluator-only path or are not yet created.
- Verify scorer freeze/versioning before held-out execution.
- Verify rerun/tuning rules are explicit.
- Claude read-only review if CS71 disclosure is approved.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Is the held-out benchmark protocol protected from seed leakage and post-hoc tuning? |
| baseline/comparator | CS70 held-out variant designs and Phase 03 repair lesson. |
| primary criterion | Protocol separates seed/design/evaluator materials, freezes scorer version, and forbids tuning on held-out failures without new benchmark version. |
| veto diagnostics | Answer keys exposed; seed fixtures counted as held-out; scorer can change after held-out; model results claimed without execution. |
| explanatory diagnostics | Held-out manifest template and blinding checklist. |
| not concluded | Held-out performance or product capability. |
| preserving artifact | Phase 08 result. |

## Forbidden Claims And Actions

- Do not execute held-out runs in this phase.
- Do not create public answer keys.
- Do not claim held-out robustness.
- Do not tune scorer based on held-out outcomes.

## Exact Next-Phase Handoff Conditions

Advance to Phase 09 only if:

- held-out protocol preserves blinding and non-claim boundaries;
- final readiness review can distinguish executed PR-01 evidence from future held-out work.

## Stop Conditions

Stop if held-out protocol requires human evaluator assignment, private storage, model/API budget, or project
direction decisions not already approved.
