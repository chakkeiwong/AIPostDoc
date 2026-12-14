# DATA-SG300-180: pydsge Data API Contract Tool Requirement

Date: 2026-05-20
Operation id: `OP-180`
Selected node: `DATA-SOLVED-STATE-MANIFEST-03`
Primary node: `DATA-SG300-TOOLS`
Operation type: `tool_design_harvesting_operation`
Target chapter: Tool design
Review target: `postdoc_substance`

## Original Failure

Prior data artifacts could blur `get_data`/`load_data` with observation-function and likelihood
readiness.

## Attempted Remedy

OP-163 to OP-174 separated pydsge data-loading, name indexing, `obs`/`o_func`, solved-state
manifest, covariance, and likelihood gates.

## Remaining Failure

No tool emits a machine-checkable pydsge API contract for a YAML/data pair.

## Owner MCP

Future data-contract MCP plus `DynareMCP`.

## Schema Need

```text
api_object
source_witness
input_contract
output_contract
certifies
does_not_certify
required_next_gate
claim_limit
```

## Proposed Acceptance Test

Given the BGS YAML, final CSV, and pydsge docs, emit separate rows for `get_data`, `load_data`,
`oix`, `obs`, and `o_func`; reject likelihood readiness unless solved-state and covariance gates are
present.
