# DATA-SG300-181: Solved-State Manifest Tool Requirement

Date: 2026-05-20
Operation id: `OP-181`
Selected node: `DATA-SOLVED-STATE-MANIFEST-03`
Primary node: `DATA-SG300-TOOLS`
Operation type: `tool_design_harvesting_operation`
Target chapter: Tool design
Review target: `postdoc_substance`

## Original Failure

Observation-matrix readiness remained blocked because no artifact enumerated solved state names,
indices, timing, lag/lead embedding, and regime metadata.

## Attempted Remedy

OP-171 specified the required manifest fields and OP-172 placed them in a readiness ladder.

## Remaining Failure

No implemented MCP/tool emits this manifest from pydsge, Dynare, YAML, or diagnostic branch objects.

## Owner MCP

`DynareMCP` plus future state-space/likelihood MCP.

## Schema Need

```text
state_name
state_index
source_variable
timing_role
lag_embedding_policy
lead_resolution_policy
constraint_regime_metadata
observable_dependencies
claim_limit
```

## Proposed Acceptance Test

Given a solved BGS branch, emit a state manifest sufficient to evaluate `GDP`, `Wage`, and
`GZSpread`; fail closed if leads or OBC regime metadata are unavailable.
