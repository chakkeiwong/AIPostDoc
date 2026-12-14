# CS81 Phase 02 Subplan: Schema-Bound Prompt Packet Repair

Date: 2026-07-01

## Phase Objective

Generate repaired baseline and target prompts that expose the same public ontology and output schema to every
condition while preserving no-answer-key leakage and comparator parity.

## Entry Conditions Inherited From Previous Phase

- Phase 01 accepted the public ontology.
- No CS81 fresh outputs exist.
- Public ontology hash is frozen for prompt generation.

## Required Artifacts

- Baseline prompts for the five CS78 comparators.
- Target prompt for `ai_junior_pi_codex_subagent_target`.
- Prompt validation report.
- Prompt hash/freeze manifest.
- Phase 02 result/close record.
- Refreshed/reviewed Phase 03 subplan.

## Required Checks, Tests, Reviews

- Validate each prompt includes the same ontology hash and public ontology content.
- Validate each public packet header appears exactly once.
- Validate no fixture-to-answer mapping or sealed-only table appears.
- Validate target receives no forked context instruction and no tools/no repo context boundaries.
- Validate baseline/target schema fields match scorer expectations.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can every baseline and target receive an equal, public, schema-bound prompt before execution? |
| baseline/comparator | CS78 prompt builder, CS79 target prompt builder, Phase 01 ontology. |
| primary criterion | Prompt validators pass, hash manifest freezes prompts, no leakage or parity veto fires. |
| veto diagnostics | Unequal ontology exposure; hidden answer mapping; malformed response envelope; duplicate packets; target-only hints; post-output prompt edits. |
| explanatory diagnostics | Prompt hashes, header counts, ontology hash checks, no-leak scans. |
| not concluded | Model performance, target superiority, or product capability. |

## Forbidden Claims Or Actions

- Do not execute any generated prompt.
- Do not inspect old outputs to tune prompt wording.
- Do not claim prompt validation is benchmark victory.

## Exact Next-Phase Handoff Conditions

Advance only with:

```text
CS81_PHASE_02_SCHEMA_PROMPTS_FROZEN_READY_FOR_SCORER_CONTROLS
```

or stop with:

```text
CS81_PHASE_02_SCHEMA_PROMPTS_BLOCKED
```

## Stop Conditions

Stop if prompt parity cannot be preserved, if answer leakage is detected, or if schema instructions require changing
the Phase 01 ontology after outputs.
