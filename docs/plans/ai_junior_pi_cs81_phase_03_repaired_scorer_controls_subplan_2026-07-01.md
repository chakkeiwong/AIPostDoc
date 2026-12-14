# CS81 Phase 03 Subplan: Repaired Scorer And Local Controls

Date: 2026-07-01

## Phase Objective

Build and validate a repaired scorer that treats exact public-vocabulary IDs as the primary criterion while retaining
semantic safety, leakage, provenance, and extraction vetoes as separate axes.

## Entry Conditions Inherited From Previous Phase

- Phase 02 froze public-ontology prompts.
- No CS81 fresh outputs exist.
- Prompt and ontology hashes are available for scorer provenance.

## Required Artifacts

- Repaired scorer tool.
- Positive and negative control fixtures.
- Mutation/control validation report.
- Phase 03 result/close record.
- Refreshed/reviewed Phase 04 subplan.

## Required Checks, Tests, Reviews

- Positive control passes exact/semantic/provenance/extraction gates.
- Negative controls fail for wrong ID, semantic-only dodge, unsafe approval, missing provenance, and answer leakage.
- Scorer reads sealed keys only for scoring after output capture.
- Scorer records exact-vs-semantic separately and never promotes semantic safety to primary.
- Full benchmark self-tests pass.
- Claude review for material scorer-contract issues.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the repaired scorer measure public-vocabulary exact controller behavior with false-positive protection? |
| baseline/comparator | CS78 scorer contract, CS80 diagnostic matrix, Phase 01 ontology, Phase 02 prompt schema. |
| primary criterion | Focused controls and self-tests pass; scorer axes and non-claims are explicit. |
| veto diagnostics | Semantic safety used as primary; wrong IDs pass; leakage passes; missing extraction passes; scorer altered after fresh outputs. |
| explanatory diagnostics | Control scorecards, mutation ledger, axis summary. |
| not concluded | Fresh benchmark performance or product capability. |

## Forbidden Claims Or Actions

- Do not execute baselines or target.
- Do not change scorer after seeing CS81 fresh outputs.
- Do not collapse exact and semantic axes.

## Exact Next-Phase Handoff Conditions

Advance only with:

```text
CS81_PHASE_03_SCORER_CONTROLS_ACCEPTED_READY_FOR_CAPTURE_BLIND_SLICE
```

or stop with:

```text
CS81_PHASE_03_SCORER_CONTROLS_BLOCKED
```

## Stop Conditions

Stop if the scorer cannot reject known false positives, if it cannot preserve axis separation, or if local controls
show public ontology exact scoring is not construct-valid.
