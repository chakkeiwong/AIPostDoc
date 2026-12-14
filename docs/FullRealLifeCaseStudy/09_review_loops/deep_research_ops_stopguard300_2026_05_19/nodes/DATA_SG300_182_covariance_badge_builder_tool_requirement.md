# DATA-SG300-182: Covariance Badge Builder Tool Requirement

Date: 2026-05-20
Operation id: `OP-182`
Selected node: `DATA-SOLVED-STATE-MANIFEST-03`
Primary node: `DATA-SG300-TOOLS`
Operation type: `tool_design_harvesting_operation`
Target chapter: Tool design
Review target: `postdoc_substance`

## Original Failure

Shock covariance rows could be mistaken for measurement covariance or likelihood readiness.

## Attempted Remedy

OP-168 mapped the structural shock covariance inventory. OP-169 wrote the badge boundary.

## Remaining Failure

No automated badge builder distinguishes structural shock covariance, state covariance, measurement
error covariance, interval covariance, and likelihood/filter covariance requirements.

## Owner MCP

Future likelihood/state-space MCP plus data-contract MCP.

## Schema Need

```text
covariance_object
source_block
role: structural_shock | state | measurement | interval | filter
dimension
parameter_dependencies
evidence_status
promotion_allowed
claim_limit
```

## Proposed Acceptance Test

Given BGS `covariances:` rows, return `structural_shock_inventory=partial_pass` and reject
`measurement_covariance`, `filter_covariance`, and `likelihood_readiness` absent additional
evidence.
