# REAL-SG300-138: Price Phillips Claim Boundary

Selected node: `CH-REAL-PRICE-RESET-FOC-DERIVATION-02`
Primary node: `REAL-SG300-CALVO-PRICE`
Operation type: `hypothesis_world_pruning_operation`
Target chapter: Real side
Review target: `node_execution`

## Research Question

Which price Phillips claims are admissible after OP-136 and OP-137?

## Admitted Claims

- C.67 and YAML line 41 share the same dynamic template under the `betabar*gamma` convention.
- The local marginal-cost slope is represented by YAML `kappa`.
- The source paragraph states the marginal-cost term and Kimball curvature interpretation.

## Blocked Claims

- full primitive reset-price derivation;
- final proof that the rendered beta notation and YAML `betabar*gamma` are identical in every
  surrounding equation;
- production-ready linearization tool output;
- corrected full real-side model.

## Rejected Shortcut

The world `STANDARD_CALVO_TEMPLATE_IS_FULL_PROOF` is rejected. A template match supports a
documented candidate and a chapter section, but not a primitive proof unless the reset-price
objective, indexation rule, Kimball demand, and aggregation are all derived.

## Next Child

The next child is a Calvo/Kimball reset-price proof template with explicit source equations and
coefficient side conditions.
