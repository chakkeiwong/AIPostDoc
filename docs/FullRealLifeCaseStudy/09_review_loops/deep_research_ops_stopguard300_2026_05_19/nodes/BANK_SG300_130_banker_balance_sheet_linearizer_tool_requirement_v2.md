# BANK-SG300-130: Banker Balance-Sheet Linearizer Tool Requirement V2

Selected node: `CH-BANK-C71-REWRITE-PROOF-02`
Primary node: `BANK-SG300-C71-C76`
Operation type: `tool_design_harvesting_operation`
Target chapter: Tool design and banking mechanism
Review target: `postdoc_substance`

## Original Failure

The run can certify local C.71/C.76 algebra fragments, but cannot mechanically emit the full
banking coefficient ledger from primitive balance-sheet and incentive-constraint equations.

## Attempted Remedy

OP-126 refreshed the local algebra with MathDevMCP certificates. OP-127 and OP-128 separated local
proofs from global timing, CBL scaling, and `.mod` badge promotion.

## Result Of Remedy

The desired tool object is now clearer: a banker balance-sheet linearizer should consume primitive
equations, steady-state objects, and normalization declarations, then emit coefficient rows with
status badges.

## Remaining Failure

No implemented tool can derive C.71/C.76 from C.27-C.33 and the balance sheet while preserving
absolute-deviation variables, output normalization, lag timing, and adjacent C.75/C.77 dependencies.

## Owner MCP

`MathDevMCP` plus `DynareMCP`.

## Schema Need

```text
primitive_equation_id
source_lines
variable_kind: log_deviation | level_deviation | coefficient_deviation
steady_state_object
normalization
timing
derived_term
yaml_target_term
proof_status
blocked_dependency
claim_limit
```

## Acceptance Test

Given BGS C.27-C.33, C.71, C.76, and YAML lines 56/66, emit coefficient rows that reproduce the
OP-126 algebra certificates and return explicit blocked dependencies for CBL scale, C.75, and C.77.
