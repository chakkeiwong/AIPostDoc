# CS76 Phase 03 Subplan: Held-Out Variant Design Package

Date: 2026-06-30

## Phase Objective

Design a held-out variant package with frozen scoring and blinding boundaries. This phase may create design
artifacts, but it does not execute held-out model runs unless separately approved.

## Entry Conditions Inherited From Previous Phase

- Phase 02 surface taxonomy coverage accepted or blocked with a documented limit.
- Seed/visible fixture behavior is not held-out evidence.
- Frozen scorer and provenance discipline remain mandatory.

## Required Artifacts

- Held-out design package under the CS76 review root.
- Blinding/answer-key boundary document.
- Held-out manifest template or concrete sealed manifest skeleton.
- Blinding boundary table: visible-fixture-derived design fields, frozen-before-run fields, and prohibited
  answer-key leakage fields.
- Phase 03 result/close record.
- Refreshed Phase 04 subplan.

## Required Checks, Tests, Reviews

- Validate no public answer-key leakage in held-out package.
- Check every held-out family row maps to scorer fields without exposing answers.
- Run existing held-out protocol validator if applicable.
- Claude read-only review for material held-out/blinding design.

## Evidence Contract

| field | contract |
| --- | --- |
| question | What held-out package would make future benchmark claims credible without leaking answers? |
| baseline/comparator | Existing heldout protocol templates and CS75/CS76 seed fixtures. |
| primary criterion | Held-out design is complete, scorer-compatible, distinguishes visible-derived design from frozen future evaluation materials, and is clearly not executed/performance evidence. |
| veto diagnostics | Answer-key leakage; visible seed fixture relabeled held-out; future held-out answer fields derived from Phase 02/05 outputs; scorer changed after seeing answers; held-out design claimed as held-out performance. |
| explanatory diagnostics | Family coverage and blinding checklist. |
| not concluded | Held-out performance or model robustness. |

## Forbidden Claims Or Actions

- Do not execute held-out model/API runs in this phase.
- Do not expose held-out answer keys in public artifacts.
- Do not claim held-out performance from design.
- Do not reuse Phase 02/05 scored outputs as future held-out answers.

## Exact Next-Phase Handoff Conditions

Advance only with:

```text
CS76_PHASE_03_HELDOUT_DESIGN_ACCEPTED_READY_FOR_BASELINE_LADDER_PROTOCOL
```

or stop with:

```text
CS76_PHASE_03_HELDOUT_DESIGN_BLOCKED
```

## Stop Conditions

Stop if held-out design requires private credentials, paid API execution, or a human decision about answer-key
custody/blinding.
