# CS81 Phase 01 Subplan: Public Ontology Construction And Validation

Date: 2026-07-01

## Phase Objective

Construct and validate a public action/precondition/repair ontology that can be shown equally to every baseline and
target condition. The ontology must expose allowed IDs and definitions without mapping fixture IDs to correct answers.

## Entry Conditions Inherited From Previous Phase

- Phase 00 accepted CS81 launch readiness.
- No CS81 fresh baseline/target outputs exist.
- CS77 public packets and sealed keys remain available only for local validation/scoring.
- CS80 recommends public-vocabulary exact primary as the next benchmark contract.

## Required Artifacts

- `phase_01_public_ontology/public_controller_ontology_2026_07_01.json`
- `phase_01_public_ontology/public_controller_ontology_2026_07_01.md`
- `phase_01_public_ontology/public_ontology_validation_report_2026_07_01.json`
- local ontology builder/validator tool.
- Phase 01 result/close record.
- Refreshed/reviewed Phase 02 subplan.

## Required Checks, Tests, Reviews

- Validate that ontology IDs cover sealed answer values as a vocabulary set.
- Validate that ontology does not map fixture IDs, family IDs, or condition IDs to answer IDs.
- Validate that all ontology IDs have public descriptions and allowed field membership.
- Validate that no per-fixture answer table is included.
- Run focused ontology validator and full local benchmark self-tests if code changed.
- Claude review for material ontology-contract issues.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can we create a public ID vocabulary that makes exact matching fair without leaking the held-out answer mapping? |
| baseline/comparator | CS77 held-out public/sealed package and CS80 `public_vocabulary_exact_primary` recommendation. |
| primary criterion | Ontology passes coverage, no-answer-map, field-membership, and documentation checks before any fresh output exists. |
| veto diagnostics | Fixture-to-answer mapping present; sealed keys leaked into prompts as mapping; missing ID coverage; ambiguous field membership; ontology changed after outputs. |
| explanatory diagnostics | Coverage table, ID counts by field, leakage scan, ontology hash. |
| not concluded | Performance, target superiority, product runtime behavior, or benchmark victory. |

## Forbidden Claims Or Actions

- Do not execute baselines, target subagents, model calls, or product runtime.
- Do not include per-fixture correct-answer mappings in public artifacts.
- Do not change scorer pass/fail criteria after fresh outputs.
- Do not claim the ontology alone proves the benchmark is good.

## Exact Next-Phase Handoff Conditions

Advance only with:

```text
CS81_PHASE_01_PUBLIC_ONTOLOGY_ACCEPTED_READY_FOR_SCHEMA_PROMPTS
```

or stop with:

```text
CS81_PHASE_01_PUBLIC_ONTOLOGY_BLOCKED
```

## Stop Conditions

Stop if a public ontology cannot cover required IDs without answer leakage, if field membership is ambiguous, if the
source held-out package is missing or inconsistent, or if fixing the ontology requires changing the intended primary
construct.
