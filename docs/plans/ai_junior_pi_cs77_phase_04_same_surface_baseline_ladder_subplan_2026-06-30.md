# CS77 Phase 04 Subplan: Same-Surface Baseline Ladder Execution

Date: 2026-06-30

## Phase Objective

Run or block the frozen same-surface baseline ladder on the CS77 held-out package. Eligible comparators are
`direct_agent`, `strong_prompt_baseline`, `skill_checklist_baseline`, `reset_memo_baseline`, and
`thin_wrapper_baseline`; the product/controller lane remains blocked unless separately approved.

## Entry Conditions Inherited From Previous Phase

- Phase 03 executed subagent held-out or wrote an execution blocker.
- Held-out package and scorer remain frozen.
- Baseline comparator protocol from CS76 remains the comparator contract.

## Required Artifacts

- Baseline execution approval or blocker record.
- Frozen comparator role/parity matrix.
- Frozen execution environment record.
- Captured outputs per eligible comparator if execution is approved.
- Same-surface comparator matrix with scorecards.
- Explicit void-status ledger covering comparator parity, hidden-key exposure, scorer/label drift, hash mismatch,
  and run-manifest reproducibility failure.
- Product/controller blocked-lane row.
- Phase 04 result/close record.
- Refreshed/reviewed Phase 05 subplan.

## Required Checks, Tests, Reviews

- Verify comparator set, comparator roles, retry budget, context budget, model/version or surface-class policy,
  scorer hash, wrapper behavior, tool permissions, trust context, and visible packet equality before execution.
- Score outputs using frozen scorer without wrapper-filled acceptance fields.
- Validate blocked product lane is not counted as a loss.
- Validate baseline report contains an explicit void-status field for every invalid-comparison condition.
- Run focused score validation and full local self-tests after any tool changes.
- Material Claude review only if CS77 disclosure approval exists.

## Evidence Contract

| field | contract |
| --- | --- |
| question | How do eligible non-product baselines behave on the same held-out surface under frozen rules? |
| baseline/comparator | CS76 baseline ladder protocol and Phase 02 held-out package. |
| primary criterion | Same-surface baseline outputs are captured/scored fairly under frozen parity rules. If execution is blocked, record a governance/process blocker only; blocked execution is not benchmark-quality evidence and is not counted as loss. |
| veto diagnostics | Comparator set drift, hidden answer-key access, unequal prompts, retry/prompt tuning after outputs, scorer changes, product lane counted as failed. |
| explanatory diagnostics | Per-comparator scorecards and invalid-comparison checks. |
| not concluded | AI Junior PI superiority unless a valid comparison actually ran and supports a scoped claim. |

## Forbidden Claims Or Actions

- Do not run product/controller runtime.
- Do not count blocked lanes as losses.
- Do not tune prompts after seeing outputs.
- Do not change scorer/labels after seeing outputs.
- Do not infer superiority from blocked or invalid comparisons.

## Exact Next-Phase Handoff Conditions

Advance only with:

```text
CS77_PHASE_04_BASELINE_LADDER_EXECUTED_READY_FOR_ROBUSTNESS
```

or:

```text
CS77_PHASE_04_BASELINE_LADDER_BLOCKED_READY_FOR_ROBUSTNESS_LOCAL_ONLY
```

or stop with:

```text
CS77_PHASE_04_BASELINE_EXECUTION_BOUNDARY_BLOCKED
```

## Stop Conditions

Stop if same-surface fairness cannot be preserved, execution approval is absent, or product/controller runtime is
needed to proceed.
