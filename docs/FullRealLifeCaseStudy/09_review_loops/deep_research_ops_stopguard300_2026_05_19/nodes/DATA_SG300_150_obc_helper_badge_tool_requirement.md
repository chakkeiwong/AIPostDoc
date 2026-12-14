# DATA-SG300-150: OBC Helper Badge Tool Requirement

Selected node: `DATA-HELPER-EXPANSION-RESOLVER-SUBPLAN-03`
Primary node: `DATA-OBC-SG300`
Operation type: `tool_design_harvesting_operation`
Target chapter: Tool design, data, and OBC/runtime
Review target: `postdoc_substance`

## Original Failure

The workflow has diagnostic data/OBC documentation, but no tool that combines helper expansion,
lead-dependency classification, and OBC runtime badge requirements.

## Attempted Remedy

OP-146 wrote concrete helper rows. OP-147 specified lead-observable policy. OP-148 wrote OBC badge
requirements. OP-149 committed a diagnostic candidate contract.

## Remaining Failure

No implemented tool can emit a production observation-matrix readiness result or OBC runtime badge
from the current artifacts.

## Owner MCP

`DynareMCP` plus future data-contract and OBC-inspector MCP capabilities.

## Schema Need

```text
observable_name
observable_formula
helper_expansion
state_dependency: current | lag | lead | intercept
solved_state_requirement
constraint_block_semantics
runtime_inspector_status
badge_delta
claim_limit
```

## Acceptance Test

Given BGS YAML observables and constraint block, emit helper-expansion rows for growth/spread
observables, classify lead dependencies, and reject likelihood/OBC-runtime readiness unless solved
state and runtime inspector evidence are present.
