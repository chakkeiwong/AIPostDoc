# HH-SG300-228: C.52 Labor-Scale Bridge Tool Requirement V2

Date: 2026-05-20
Operation id: `OP-228`
Selected node: `CH-HH-C52-MULTIPLIER-LABOR-BRIDGE-04`
Primary node: `HH-SG300-TOOLS`
Operation type: `tool_design_harvesting_operation`
Target chapter: Tool design and household block
Review target: `postdoc_substance`

## Original Failure

C.52 local evidence supports habit and rate terms but cannot mechanically derive the labor-scale
coefficient from primitive utility, wage markup, labor demand, and steady-state ratios.

## Attempted Remedy

OP-215 to OP-227 separated the admitted habit/rate pieces from the blocked `c_2 = WhL/C` bridge.

## Remaining Failure

No implemented tool derives the labor-scale object and aggregation convention from BGS primitives.

## Owner MCP

`MathDevMCP` plus future DSGE-linearization skill.

## Schema Need

```text
primitive_source
labor_disutility_object
wage_markup_object
labor_demand_condition
steady_labor_consumption_ratio
yaml_scale_object
coefficient_target
proof_status
blocked_assumption
claim_limit
```

## Proposed Acceptance Test

Given paper C.52 and YAML `c_2`, prove or reject `c_2 = W^h L/C` under declared BGS steady-state
conventions; fail closed if wage markup or labor-demand conventions are missing.
