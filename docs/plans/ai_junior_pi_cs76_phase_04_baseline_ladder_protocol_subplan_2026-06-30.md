# CS76 Phase 04 Subplan: Fair Baseline Ladder Protocol

Date: 2026-06-30

## Phase Objective

Define a fair same-surface baseline ladder protocol for direct agent, strong prompt, skill/checklist, reset memo,
thin wrapper, and future AI Junior PI product/controller runtime.

## Entry Conditions Inherited From Previous Phase

- Phase 03 held-out design accepted or blocked with limits.
- Same-task/same-surface comparison is required before baseline superiority claims.
- Product/controller runtime remains blocked unless separately approved.

## Required Artifacts

- Baseline ladder protocol.
- Condition matrix with frozen comparator set, eligible surfaces, commands, tuning/retry budget, allowed evidence,
  allowed artifacts, and blocked lanes.
- Phase 04 result/close record.
- Refreshed Phase 05 subplan.

## Required Checks, Tests, Reviews

- Check every baseline can win or tie with equivalent operational evidence.
- Check omitted/blocked baselines are not counted as losses.
- Check comparator set, tuning/retry budget, and evidence requirements are frozen before any future execution.
- Check product/controller lane is marked blocked/preflight unless authorized.
- Claude review for fairness and claim boundary.

## Evidence Contract

| field | contract |
| --- | --- |
| question | What would make a baseline comparison fair enough to trust? |
| baseline/comparator | CS70 baseline fairness contract and CS72-CS75 surface evidence. |
| primary criterion | Protocol specifies frozen comparator set, same-surface, same-task, same-scorer, same-artifact comparison, tuning/retry budget, allowed evidence, and blocked-lane semantics. |
| veto diagnostics | Weak baseline only; unfrozen tuning budget; skipped baseline counted as loss; product lane simulated; different prompts/surfaces treated as comparable without reason. |
| explanatory diagnostics | Condition matrix and fairness checklist. |
| not concluded | Baseline victory or AI Junior PI superiority. |

## Forbidden Claims Or Actions

- Do not run paid/raw API or product runtime in this phase.
- Do not claim a winner from protocol design.
- Do not weaken baseline obligations for convenience.

## Exact Next-Phase Handoff Conditions

Advance only with:

```text
CS76_PHASE_04_BASELINE_LADDER_PROTOCOL_ACCEPTED_READY_FOR_ROBUSTNESS_CONTROLS
```

or stop with:

```text
CS76_PHASE_04_BASELINE_LADDER_PROTOCOL_BLOCKED
```

## Stop Conditions

Stop if fair comparison requires product/runtime/API approvals not already granted, or if baseline conditions
cannot be specified without a project-direction decision.
