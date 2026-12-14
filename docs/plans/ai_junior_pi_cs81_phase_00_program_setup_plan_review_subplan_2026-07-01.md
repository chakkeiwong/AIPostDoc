# CS81 Phase 00 Subplan: Program Setup And Plan Review

Date: 2026-07-01

## Phase Objective

Import the CS80 contract-repair recommendation into a CS81 master program, validate that every phase has a bounded
subplan, run local structural checks, obtain Claude read-only plan review, and launch only local-safe execution.

## Entry Conditions Inherited From Previous Phase

- CS80 ended with `CS80_FINAL_HANDOFF_COMPLETE_WITH_CONTRACT_REPAIR_RECOMMENDATION`.
- CS80 recommended `public_vocabulary_exact_primary`.
- User approved repo-artifact disclosure to Claude for read-only review.
- Codex remains supervisor and executor; Claude is read-only reviewer.
- No CS81 fresh baseline/target runtime outputs exist.

## Required Artifacts

- CS81 master program.
- Visible gated execution runbook.
- Execution ledger.
- Stop handoff draft.
- Phase 00-08 subplans.
- Claude plan review prompt and result.
- Phase 00 result/close record.
- Refreshed/reviewed Phase 01 subplan.

## Required Checks, Tests, Reviews

- Structural check that every subplan contains the required sections.
- Boundary check that Phase 06 fresh execution is blocked until Phase 05 approval.
- Check that no phase claims product/runtime/funding/scientific/proposal readiness.
- Run full local benchmark self-tests if quick.
- Bounded Claude read-only plan review, max five rounds for the same material blocker.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Is CS81 launchable as a concrete public-vocabulary benchmark repair program without conflating local repair, runtime execution, product capability, or claims? |
| baseline/comparator | CS80 final result, CS78/CS79 evidence, visible runbook template, current benchmark self-tests. |
| primary criterion | Plan artifacts exist, required subplan fields are present, local checks pass, Claude review converges or a precise blocker is written, and Phase 01 is safe to start. |
| veto diagnostics | Missing required subplan fields; Claude used as authority; fresh runtime execution in Phase 00; no Phase 05 approval gate; product/runtime/funding/scientific/proposal claims. |
| explanatory diagnostics | Path lists, structural check output, local self-test output, Claude findings, repair notes. |
| not concluded | Repaired benchmark performance, model/subagent superiority, product/runtime evidence, or proposal readiness. |

## Forbidden Claims Or Actions

- Do not launch baseline, target, model, subagent, or Claude-agent execution for benchmark outputs.
- Do not run product/controller runtime.
- Do not edit proposal text.
- Do not treat Claude review as authorization or truth.
- Do not claim benchmark repair beyond plan readiness.

## Exact Next-Phase Handoff Conditions

Advance only with:

```text
CS81_PHASE_00_ACCEPTED_READY_FOR_PUBLIC_ONTOLOGY
```

or stop with:

```text
CS81_PHASE_00_BLOCKED
```

## Stop Conditions

Stop if required plan fields are missing and cannot be patched, if Claude and Codex do not converge after five rounds
for the same material blocker, if local self-tests expose a blocker that invalidates Phase 01, or if continuing would
require unapproved runtime/model/product/proposal action.
