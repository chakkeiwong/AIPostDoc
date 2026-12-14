# CS81 Phase 04 Subplan: Capture Contract And Blind Slice Design

Date: 2026-07-01

## Phase Objective

Create durable capture manifests for all planned fresh runs and design a small fresh blind slice so that CS81 can
separate old-contract repair evidence from cleaner held-out evidence.

## Entry Conditions Inherited From Previous Phase

- Phase 03 accepted the repaired scorer and controls.
- No fresh runtime outputs exist.
- Prompt and scorer hashes are frozen.

## Required Artifacts

- Capture manifest schema and per-condition pre-execution manifests.
- Planned output paths.
- Blind-slice design packet or explicit non-pristine limitation if no fresh blind slice is feasible.
- Capture validation report.
- Phase 04 result/close record.
- Refreshed/reviewed Phase 05 subplan.

## Required Checks, Tests, Reviews

- Every planned condition has output path, prompt hash, scorer hash, ontology hash, call cap, retry policy, and
  non-claim boundary.
- Missing output before execution is expected and recorded.
- Blind-slice packet does not expose sealed answers to the target executor.
- Product runtime remains excluded.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Are fresh runs capture-safe and is there a valid blindness story before execution approval? |
| baseline/comparator | CS78 capture contract, CS79 target execution manifest, CS81 frozen prompts/scorer. |
| primary criterion | Capture manifests validate and blind-slice design is either accepted or honestly bounded. |
| veto diagnostics | Missing manifest fields; output overwrite risk; stale prompt/scorer hash; target sees sealed keys; runtime authorized early. |
| explanatory diagnostics | Manifest table, blind-slice limitations, hash report. |
| not concluded | Runtime performance, target superiority, product capability, pristine held-out success. |

## Forbidden Claims Or Actions

- Do not run planned conditions.
- Do not use blind-slice design as performance evidence.
- Do not claim pristine heldout proof unless the blind-slice gate actually passes after execution.

## Exact Next-Phase Handoff Conditions

Advance only with:

```text
CS81_PHASE_04_CAPTURE_BLIND_SLICE_ACCEPTED_READY_FOR_APPROVAL_PACKET
```

or stop with:

```text
CS81_PHASE_04_CAPTURE_BLIND_SLICE_BLOCKED
```

## Stop Conditions

Stop if capture cannot be made durable, if output overwrite risk exists, if blind-slice keys are contaminated, or if
continuing would require execution before approval.
