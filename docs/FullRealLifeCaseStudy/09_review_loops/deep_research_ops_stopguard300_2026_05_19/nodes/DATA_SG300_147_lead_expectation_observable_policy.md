# DATA-SG300-147: Lead/Expectation Observable Policy

Selected node: `DATA-HELPER-EXPANSION-RESOLVER-SUBPLAN-03`
Primary node: `DATA-SG300-OBS`
Operation type: `data_measurement_contract_operation`
Target chapter: Data and measurement
Review target: `node_execution`

## Research Question

What policy is needed for observables that depend on lead variables, especially `GZSpread`?

## Problem

The observable `GZSpread` maps to:

```text
mean_spread + excessreturnkb
excessreturnkb = rk(+1)-rb(+1)
```

This is not a pure contemporaneous observation row unless the solved model provides a policy for
future returns or the observation operator is defined on expected/decision-rule objects.

## Admitted Policy

For documentation, the row may be classified as:

```text
lead_dependency_observable
```

with required downstream gates:

1. solved-state vector;
2. transition/decision rule that maps lead return objects to current state;
3. explicit expectation convention if needed;
4. measurement covariance row;
5. residual/reference likelihood test.

## Rejected Shortcut

The world `YAML_OBSERVABLE_LIST_ALONE_IS_OBSERVATION_MATRIX` is rejected. YAML lists useful
measurement intentions, but lead/helper expansion requires solved-model semantics.

## Claim Delta

Data readiness improves because the exact lead dependency is documented. Likelihood readiness remains
blocked.
