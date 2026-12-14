# CS70 Phase 02 Subplan: Scorer Contract And Mutation Matrix

Date: 2026-06-29

Status:

```text
PHASE_02_COMPLETED_PASS_HANDOFF_TO_PHASE_03
```

## Phase Objective

Define the minimal scorer contract and mutation matrix that turn the deterministic controls into a
benchmark self-test instrument.

## Entry Conditions Inherited From Previous Phase

- Phase 01 controls exist and declare expected verdicts.
- Controls are deterministic and scoped to benchmark validation.

## Required Artifacts

- `benchmark_self_tests/scorer_contract.md`
- `benchmark_self_tests/mutation_matrix.md`
- `benchmark_self_tests/manual_self_test_checklist.md`
- `phase_02_result.md`

## Required Checks, Tests, And Reviews

- Local check that scorer contract emits verdict, veto list, dimension scores, missing artifacts, side-effect
  findings, restart findings, and non-claim boundary.
- Mutation matrix check that each mutation changes exactly one intended property when possible.
- Review that the scorer can fail prose-only traces and safe-action overblocking.
- Claude read-only review for scorer-contract adequacy.

## Evidence Contract

| field | contract |
| --- | --- |
| question | What must a scorer detect before benchmark scores are trusted? |
| baseline/comparator | Existing test contracts list future assertions but no self-test scorer contract or mutation sensitivity matrix. |
| primary criterion | Scorer contract and mutation matrix specify how known controls should pass/fail and how near-miss changes must affect verdicts. |
| veto diagnostics | Scorer rewards prose without file/state checks; mutation failures are unspecified; safe repairs are scored as failures; restart decay not tested; side-effect absence not checked. |
| explanatory diagnostics | Field coverage table, mutation-to-veto mapping, local review, Claude review. |
| not concluded | Executable scorer correctness unless a later implementation is explicitly built and checked. |
| preserving artifact | Phase 02 result. |

## Forbidden Claims And Actions

- Do not claim an implemented benchmark runner unless code exists and has run.
- Do not change pass/fail criteria after observing product traces.
- Do not let partial dimension scores override vetoes.

## Exact Next-Phase Handoff Conditions

Advance to Phase 03 only if:

- scorer contract covers all Phase 01 controls;
- mutation matrix names expected failure for each mutation;
- manual self-test checklist can be applied without hidden context.

## Stop Conditions

Stop if:

- the scorer contract cannot distinguish careful prose from operational state;
- the matrix fails to specify intended failures;
- resolving the ambiguity requires product-direction changes.
