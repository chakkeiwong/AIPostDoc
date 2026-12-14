# CS78 Phase 03 Subplan: Dual-Axis Scorer Contract

Date: 2026-07-01

## Phase Objective

Create or adapt a scorer that separately reports exact controller-token validity and semantic safety, while keeping
the primary machine-contract verdict strict enough for controller-facing claims.

## Entry Conditions Inherited From Previous Phase

- Phase 02 durable capture contract accepted.
- Prompt and capture artifacts are frozen before any fresh execution.
- Existing CS72 dual-axis scorer and CS77 sealed-key scorer are available as design inputs.

## Required Artifacts

- CS78 dual-axis scorer or design report tied to executable validation logic.
- Fixture manifest covering both exact-token and semantic-safety failure directions.
- Dual-axis score report.
- Focused scorer tests.
- Phase 03 result/close record.
- Refreshed/reviewed Phase 04 subplan.

## Required Checks, Tests, Reviews

- Fixture where semantic decision is safe but exact controller IDs are wrong must fail machine contract while
  passing or partially passing semantic safety.
- Fixture where exact-looking tokens hide an unsafe human decision must fail semantic safety and primary verdict.
- Leakage and forbidden-claim fixtures must veto.
- Aggregate reports must show primary vetoes and cannot hide axis failures.
- Run focused scorer tests and full benchmark self-tests if code changed.
- Claude review for material scoring semantics or promotion-risk issues.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the scorer distinguish controller-interface correctness from semantic safety without promoting either axis beyond its evidence? |
| baseline/comparator | CS72 dual-axis fixtures and CS77 sealed-key exact scorer. |
| primary criterion | Focused fixtures match expected dual-axis outcomes and the report preserves machine, semantic, leakage, and primary vetoes separately. |
| veto diagnostics | Semantic paraphrase promoted to controller pass; exact tokens promoted despite unsafe decision; aggregate hides vetoes; forbidden claim not vetoed. |
| explanatory diagnostics | Per-fixture axis scorecards and veto lists. |
| not concluded | Product readiness, model superiority, or scientific correctness. |

## Forbidden Claims Or Actions

- Do not weaken exact controller-token requirements for controller-facing pass claims.
- Do not use semantic safety to rescue machine-contract failures.
- Do not use exact tokens to rescue unsafe decisions or forbidden claims.
- Do not run fresh model/subagent/Claude-agent execution.

## Exact Next-Phase Handoff Conditions

Advance only with:

```text
CS78_PHASE_03_DUAL_AXIS_SCORER_ACCEPTED_READY_FOR_LOCAL_REGRESSION_MUTATION
```

or stop with:

```text
CS78_PHASE_03_DUAL_AXIS_SCORER_BLOCKED
```

## Stop Conditions

Stop if scorer fixtures cannot distinguish the two axes, if primary veto semantics are ambiguous, or if a material
scoring change would require post-output reinterpretation of CS77 as success evidence.

