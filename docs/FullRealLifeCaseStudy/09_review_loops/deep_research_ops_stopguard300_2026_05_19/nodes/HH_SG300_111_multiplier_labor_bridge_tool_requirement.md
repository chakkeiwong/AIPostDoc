# HH-SG300-111: Multiplier Labor-Bridge Tool Requirement

Date: 2026-05-20
Operation id: `OP-111`
Selected node: `CH-HH-C52-MULTIPLIER-DERIVATION-03`
Primary node: `HH-SG300-C52`
Target chapter: Tool design and household block
Review target: `postdoc_substance`

## Tool Requirement

Requirement id: `TOOL-HH-MULTIPLIER-LABOR-BRIDGE-01`

## Original Failure

The workflow can cite C.1-C.4 and C.52 but cannot mechanically derive the labor-gap coefficient and
RANK/H2M bridge.

## Needed Capability

Owner MCP/skill: `MathDevMCP` plus DSGE linearization skill.

Schema/API need:

```text
primitive_utility
budget_constraint
multiplier_definition
normalization
labor_disutility_term
linearized_labor_gap
steady_share_mapping
aggregation_bridge
unmatched_terms
claim_limit
```

## Acceptance Test

Given BGS C.1-C.4 and C.52/YAML C.52, emit the labor-gap coefficient map or a precise missing
normalization/aggregation certificate.
