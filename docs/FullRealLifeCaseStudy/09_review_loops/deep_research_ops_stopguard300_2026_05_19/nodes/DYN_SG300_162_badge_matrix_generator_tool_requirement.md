# DYN-SG300-162: Badge Matrix Generator Tool Requirement

Selected node: `CH-DYN-COMPONENT-PRESENCE-CENSUS-03`
Primary node: `DYN-SG300-ITER07B`
Operation type: `tool_design_harvesting_operation`
Target chapter: Tool design and Dynare diagnostic portfolio
Review target: `postdoc_substance`

## Original Failure

The run manually combines branch reports, timing JSON, residual JSON, candidate components, and
claim limits into badge matrices. This is error-prone and previously led to overpromotion risk.

## Attempted Remedy

OP-157 through OP-161 created a manual component presence census, timing census, residual limit,
candidate update, and badge matrix.

## Remaining Failure

No implemented tool emits component-level badge matrices from branch artifacts and candidate records.

## Owner MCP

`DynareMCP`.

## Schema Need

```text
branch_id
component_id
component_presence
source_evidence_path
parse_status
count_status
timing_status
residual_status
steady_state_status
determinacy_status
obc_runtime_status
data_contract_status
likelihood_status
promotion_verdict
claim_limit
```

## Acceptance Test

Given iter07-b branch artifacts and Stopguard300 candidate records, emit the OP-161 badge matrix and
reject implementation-ready `.mod` status because steady-state, determinacy, OBC runtime,
data-contract, and likelihood gates remain blocked.
