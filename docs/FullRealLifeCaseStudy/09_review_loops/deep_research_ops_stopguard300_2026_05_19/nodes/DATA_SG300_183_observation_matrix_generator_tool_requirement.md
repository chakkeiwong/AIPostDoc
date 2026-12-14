# DATA-SG300-183: Observation Matrix Generator Tool Requirement

Date: 2026-05-20
Operation id: `OP-183`
Selected node: `DATA-SOLVED-STATE-MANIFEST-03`
Primary node: `DATA-SG300-TOOLS`
Operation type: `tool_design_harvesting_operation`
Target chapter: Tool design
Review target: `postdoc_substance`

## Original Failure

The research program repeatedly needed an observation matrix but had only a diagnostic observable
list and final CSV contract.

## Attempted Remedy

OP-166 and OP-167 listed observable/helper formulas; OP-171 and OP-174 defined the missing input
contract.

## Remaining Failure

No implemented tool can generate or inspect a BGS observation matrix from a solved-state manifest.

## Owner MCP

Future state-space MCP plus `DynareMCP`.

## Schema Need

```text
observable_name
observable_formula
expanded_formula
state_indices
constant_term
lag_indices
lead_indices_or_expectation_policy
covariance_role
status
claim_limit
```

## Proposed Acceptance Test

Given a solved-state manifest and BGS YAML, emit rows for all eleven observables. The tool must
reject `GZSpread` unless a lead-resolution policy is present.
