# REAL-SG300-247: Real-Side Primitive Proof Tool Requirement V2

Date: 2026-05-20
Operation id: `OP-247`
Selected node: `CH-REAL-CHAPTER-INTEGRATION-04`
Primary node: `REAL-SG300-TOOLS`
Operation type: `tool_design_harvesting_operation`
Target chapter: Tool design and real side
Review target: `postdoc_substance`

## Original Failure

The program can document real-side coefficient targets but cannot mechanically derive primitive
investment, price, and wage reset equations.

## Attempted Remedy

OP-235 to OP-246 assembled witnesses, MathDev slope certificates, blockers, candidate wrapper, and
claim boundaries.

## Remaining Failure

No implemented primitive proof tool generates C.58/C.59/C.67/C.68 from adjustment-cost and
Calvo/Kimball objectives.

## Owner MCP

`MathDevMCP` plus future DSGE-linearization/reset-proof skill.

## Schema Need

```text
component_id
primitive_objective_or_foc
steady_state_assumptions
indexation_rule
kimball_or_adjustment_cost_parameters
linearized_target
coefficient_map
proof_status
blocked_dependency
claim_limit
```

## Proposed Acceptance Test

Given BGS C.67/C.68 targets and primitive reset objectives, emit the coefficient maps or a missing
primitive certificate; reject template-only proof.
