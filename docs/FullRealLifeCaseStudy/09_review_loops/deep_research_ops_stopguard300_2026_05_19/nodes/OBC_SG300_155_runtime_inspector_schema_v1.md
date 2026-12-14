# OBC-SG300-155: Runtime Inspector Schema V1

Selected node: `CH-OBC-RUNTIME-SEMANTICS-03`
Primary node: `OBC-SG300-C80`
Operation type: `tool_design_harvesting_operation`
Target chapter: Tool design and OBC/runtime
Review target: `postdoc_substance`

## Original Failure

The run can distinguish max, product-zero, and placeholder worlds, but it lacks an implemented
inspector that carries OBC metadata from source to runtime/badge claims.

## Attempted Remedy

OP-152 mapped paper/YAML/pydsge witnesses. OP-153 re-certified the product-zero counterexample.
OP-154 ranked diagnostic branches.

## Remaining Failure

No implemented inspector can emit OBC semantics and runtime badge rows from the current model files.

## Owner MCP

`DynareMCP` plus future OBC-inspector MCP.

## Schema Need

```text
constraint_id
source_file
source_line
constrained_variable
shadow_variable
lower_bound_symbol
lower_bound_formula
constraint_equation
semantics_class: max_rule | placeholder | product_zero | complementarity
inequality_metadata_present
runtime_backend
runtime_validated
diagnostic_branch
badge_delta
claim_limit
```

## Acceptance Test

Given BGS YAML and iteration-9 OBC branches, emit rows for placeholder, literal max, and product-zero
branches. The tool must reject:

- product-zero alone as full OBC semantics;
- placeholder `r=rn` as ordinary unconstrained policy;
- runtime readiness without backend/runtime evidence.
