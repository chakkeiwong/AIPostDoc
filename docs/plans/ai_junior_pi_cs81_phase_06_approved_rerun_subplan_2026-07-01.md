# CS81 Phase 06 Subplan: Approved Baseline And Target Rerun

Date: 2026-07-01

## Phase Objective

Execute the exact approved CS81 repaired benchmark conditions, capture outputs durably, and score them with the frozen
public-vocabulary exact scorer.

## Entry Conditions Inherited From Previous Phase

- Phase 05 produced an approval packet.
- User explicitly approved the exact packet ID and hash.
- Prompts, ontology, scorer, capture manifests, call caps, and retry policy are frozen.

## Required Artifacts

- Captured outputs for approved baseline and target conditions.
- Command manifests and stderr/stdout capture records.
- Updated capture manifests.
- Repaired benchmark score report JSON/Markdown.
- Phase 06 result/close record.
- Refreshed/reviewed Phase 07 subplan.

## Required Checks, Tests, Reviews

- Verify packet ID/hash before every condition.
- Verify executor/context parity fields before every condition, including wrapper or command prefix, repo visibility,
  tool allowance, conversation-context source, spawned-vs-in-thread status, working directory, and artifact write
  permission boundary.
- Verify no output overwrite.
- Enforce call caps and retry policy.
- Score outputs with frozen scorer.
- Run capture validation after execution.
- Run local self-tests.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Under the public-vocabulary exact contract, how do repaired baselines and target perform? |
| baseline/comparator | Primary comparison is among CS81 fresh conditions executed under one frozen public-vocabulary packet. CS78 old-contract baselines and CS79 old-contract target are historical diagnostic references only. |
| primary criterion | Approved outputs are captured, scored, and interpreted with frozen exact primary plus veto diagnostics. |
| veto diagnostics | Packet mismatch; executor/context parity mismatch; output overwrite; scorer/prompt drift; missing capture; retry violation; target sees forked context beyond approved packet; semantic-only promotion. |
| explanatory diagnostics | Per-condition exact/semantic/provenance/extraction scorecards and comparison tables. |
| not concluded | Product runtime evidence, product capability, funding/implementation/scientific readiness, proposal acceptance. |

## Forbidden Claims Or Actions

- Do not execute if exact approval is missing.
- Do not execute if executor/context parity cannot be verified against the approved packet.
- Do not change prompts/scorer/ontology after outputs.
- Do not call this product/controller runtime.
- Do not rank by semantic safety if exact primary fails.

## Exact Next-Phase Handoff Conditions

Advance only with:

```text
CS81_PHASE_06_RERUN_CAPTURED_SCORED_READY_FOR_QUALITY_AUDIT
```

or stop with:

```text
CS81_PHASE_06_RERUN_BLOCKED
```

## Stop Conditions

Stop on packet mismatch, missing approval, output overwrite risk, command failure that violates capture, exhausted
retry policy, or any need to change pass/fail criteria after seeing outputs.
