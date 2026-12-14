# HH-SG300-061: Normalization Context Tracer Tool Requirement

Date: 2026-05-19
Operation id: `OP-061`
Selected node: `CH-HH-C57-PRIMITIVE-NORMALIZATION-PROOF-04`
Primary node: `HH-SG300-C57`
Target chapter: Tool design and household block
Review target: `postdoc_substance`

## Tool Requirement

Requirement id: `TOOL-NORMALIZATION-CONTEXT-TRACER-01`

## Original Failure

The AI-postdoc workflow repeatedly had to reason manually about whether a habit term should become
`h/gamma` or `h*gamma` after balanced-growth normalization.

## Attempted Remedy

The run wrote a manual normalization derivation from `C_t - h C_{t-1}` to
`c_t - (h/gamma)c_{t-1}` under current-trend scaling.

## Result Of Remedy

The YAML C.57 candidate is stronger, but the rendered C.57 world is not terminally pruned because
the toolchain lacks a variable-normalization context map.

## Needed Capability

Owner MCP/skill: `MathDevMCP` plus `DynareMCP`.

Schema/API need:

```text
primitive_variable
normalized_variable
trend_object
current_or_lagged_trend
growth_ratio
transformed_equation
source_witness
conflicting_rendered_witness
side_conditions
claim_limit
```

## Acceptance Test

Given primitive habit `C_t - h C_{t-1}`, trend law `A_t/A_{t-1}=gamma`, and normalized variable
`c_t=C_t/A_t`, emit the transformed term `c_t-(h/gamma)c_{t-1}` and reject equivalence to
`c_t-h*gamma*c_{t-1}` except under explicit special restrictions.
