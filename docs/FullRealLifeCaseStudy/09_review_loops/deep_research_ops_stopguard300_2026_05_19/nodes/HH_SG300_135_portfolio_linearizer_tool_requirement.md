# HH-SG300-135: Household Portfolio Linearizer Tool Requirement

Selected node: `CH-HH-PORTFOLIO-FOC-TIMING-02`
Primary node: `HH-SG300-PORTFOLIO`
Operation type: `tool_design_harvesting_operation`
Target chapter: Tool design and household block
Review target: `postdoc_substance`

## Original Failure

The current run can state a local C.55/C.56 skeleton but cannot mechanically derive the conditions
from the exact budget constraint and quadratic portfolio cost.

## Attempted Remedy

OP-131 mapped sources. OP-132 localized timing and return-object debt. OP-133 wrote a primitive
derivation skeleton.

## Result Of Remedy

The failure is no longer "full household block missing." It is a narrower tool gap: differentiating
asset-specific portfolio costs and emitting a timing-aware excess-return FOC.

## Remaining Failure

No implemented tool emits a typed C.55/C.56 coefficient ledger with stock timing, return timing,
deposit-settlement convention, and curvature normalization.

## Owner MCP

`MathDevMCP` plus `DynareMCP`.

## Schema Need

```text
asset_id
source_budget_line
adjustment_cost_object
choice_timing
return_timing
deposit_timing
steady_stock
curvature_parameter
derived_linear_condition
yaml_target
timing_status
claim_limit
```

## Acceptance Test

Given BGS C.2 and C.55/C.56 plus YAML lines 33-35, emit the two portfolio FOC rows or return an
exact missing-differentiation/timing certificate. No result may promote the full household block.
