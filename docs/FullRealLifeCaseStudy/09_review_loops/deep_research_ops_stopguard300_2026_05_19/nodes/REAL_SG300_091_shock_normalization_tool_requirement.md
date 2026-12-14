# REAL-SG300-091: Shock Normalization Tool Requirement

Date: 2026-05-19
Operation id: `OP-091`
Selected node: `REAL-C58-C59-JOINT-SHOCK-PLACEMENT-03`
Primary node: `REAL-SG300-C58`
Target chapter: Tool design and real side
Review target: `postdoc_substance`

## Tool Requirement

Requirement id: `TOOL-SHOCK-NORMALIZATION-TRACE-01`

## Original Failure

Investment-efficiency shocks appear in both C.58 and C.59, but the current toolchain cannot trace
how a primitive `v_i,t` shock maps into multiple linearized equations.

## Attempted Remedy

The run wrote a C.58-C.59 source map and shock coefficient algebra.

## Result Of Remedy

The target coefficient is explicit, but primitive shock normalization remains blocked.

## Needed Capability

Owner MCP/skill: `MathDevMCP` plus DSGE linearization skill.

Schema/API need:

```text
primitive_shock
shock_process
equation_targets
normalization
linearized_loadings
cross_equation_consistency
coefficient_targets
unmatched_terms
claim_limit
```

## Acceptance Test

Given BGS C.11, C.58, C.59, and YAML `eps_i` process, emit the joint shock-loading map or a precise
missing-normalization certificate.
