# REAL-SG300-145: Calvo Wage Template Tool Requirement

Selected node: `CH-REAL-WAGE-RESET-FOC-DERIVATION-02`
Primary node: `REAL-SG300-CALVO-WAGE`
Operation type: `tool_design_harvesting_operation`
Target chapter: Tool design, real side, household bridge
Review target: `postdoc_substance`

## Original Failure

The wage Phillips curve can be mapped to a template, but the workflow lacks a tool that distinguishes
template support from primitive proof and tracks the `wh` dependency.

## Attempted Remedy

OP-141 mapped C.68/YAML witnesses. OP-142 decomposed coefficients. OP-143 blocked the shortcut that
wage-template support closes household normalization.

## Remaining Failure

No implemented tool derives wage reset coefficients from a primitive wage-setting problem while
carrying the efficient-wage dependency and claim limits.

## Owner MCP

`MathDevMCP` plus a future DSGE-linearization skill.

## Schema Need

```text
wage_reset_source
indexation_rule
discount_growth_object
wage_calvo_parameter
labor_kimball_curvature
efficient_wage_source
markup_gap
derived_coefficients
yaml_target
dependency_status
claim_limit
```

## Acceptance Test

Given BGS C.68, YAML line 43, and a C.57 efficient-wage candidate, emit the wage Phillips coefficient
ledger with a dependency badge. It must reject primitive proof if C.57 remains unresolved.
