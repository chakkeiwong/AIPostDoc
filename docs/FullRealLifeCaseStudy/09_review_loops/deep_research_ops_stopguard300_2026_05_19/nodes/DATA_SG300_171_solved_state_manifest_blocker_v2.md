# DATA-SG300-171: Solved-State Manifest Blocker V2

Date: 2026-05-20
Operation id: `OP-171`
Selected node: `DATA-SOLVED-STATE-MANIFEST-03`
Primary node: `DATA-SG300-OBS`
Operation type: `data_measurement_contract_operation`
Target chapter: Data, measurement, and likelihood boundary
Review target: `chapter_package`

## Research Question

What exact solved-state manifest is needed before observation-matrix readiness?

## Required Manifest Fields

| Field | Why needed |
| --- | --- |
| `state_name` | map YAML variables/helpers to state coordinates |
| `state_index` | define observation matrix columns |
| `timing_role` | distinguish current, lag, lead, shock, helper, auxiliary |
| `source_equation` | cite originating YAML/paper equation |
| `steady_value_or_normalization` | evaluate constants and level/growth transformations |
| `lead_resolution_policy` | resolve `rk(+1)`, `rb(+1)`, and policy equations with forward terms |
| `lag_embedding_policy` | resolve growth helpers such as `dy=y-y(-1)` |
| `constraint_regime_metadata` | resolve OBC policy state under `r=rn` lower-bound semantics |

## Current Status

No safe-scope artifact provides this manifest for the BGS solved model. Existing branch reports and
diagnostic `.mod` files support parse/count/timing smoke tests but not production state-space
mapping.

## Claim Delta

The blocker is now a named missing artifact, not an indefinite complaint. A future tool can be
accepted if it emits the manifest fields above and fails closed when source/runtime evidence is
absent.
