# DYN-SG300-122: Value Trace Schema V1

Date: 2026-05-20
Operation id: `OP-122`
Selected node: `CH-DYN-SOURCE-VALUE-TRACE-EMITTER-IMPLEMENTATION-SUBPLAN-04`
Primary node: `DYN-SG300-TRACE`
Target chapter: Dynare diagnostic portfolio and tool design
Review target: `postdoc_substance`

## Schema

```text
trace_id
object
object_family
source_formula
source_dependencies
dependency_values
source_value
candidate_branch
branch_value
absolute_delta
relative_delta
badge_implication
missing_dependency
claim_limit
```

## Claim Delta

The value-trace requirement now has a concrete row schema suitable for a future MCP test.
