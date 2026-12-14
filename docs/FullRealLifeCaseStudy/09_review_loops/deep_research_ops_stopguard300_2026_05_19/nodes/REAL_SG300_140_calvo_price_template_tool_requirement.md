# REAL-SG300-140: Calvo Price Template Tool Requirement

Selected node: `CH-REAL-PRICE-RESET-FOC-DERIVATION-02`
Primary node: `REAL-SG300-CALVO-PRICE`
Operation type: `tool_design_harvesting_operation`
Target chapter: Tool design and real side
Review target: `postdoc_substance`

## Original Failure

The AI-postdoc can recognize the price Phillips curve template, but recognition is not a proof.

## Attempted Remedy

OP-136 mapped C.67/YAML/parafunc witnesses. OP-137 wrote the local coefficient decomposition.
OP-138 blocked the template-equals-proof shortcut.

## Remaining Failure

No implemented tool consumes Calvo/Kimball primitive source equations and emits a proof-grade
coefficient ledger for C.67.

## Owner MCP

`MathDevMCP` plus a future DSGE-linearization skill.

## Schema Need

```text
reset_problem_source
indexation_rule
discount_growth_object
calvo_parameter
kimball_curvature
marginal_cost_object
derived_forward_coefficient
derived_lag_coefficient
derived_slope
yaml_target
proof_status
claim_limit
```

## Acceptance Test

Given a BGS price-setting source packet and YAML `kappa`, emit the C.67 coefficient ledger or a
missing-primitive certificate. It must not certify primitive proof from template recognition alone.
