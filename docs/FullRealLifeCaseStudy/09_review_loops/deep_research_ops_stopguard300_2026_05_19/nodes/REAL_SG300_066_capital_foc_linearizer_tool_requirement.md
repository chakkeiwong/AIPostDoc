# REAL-SG300-066: Capital FOC Linearizer Tool Requirement

Date: 2026-05-19
Operation id: `OP-066`
Selected node: `REAL-C58-FOC-DERIVE-02`
Primary node: `REAL-SG300-C58`
Target chapter: Tool design and real side
Review target: `postdoc_substance`

## Tool Requirement

Requirement id: `TOOL-CAPITAL-FOC-LINEARIZER-01`

## Original Failure

The AI-postdoc can cite C.11 and C.58 but still cannot automatically derive the loglinear investment
FOC with discount, growth, q-loading, and shock placement.

## Attempted Remedy

The run wrote a source-completion packet and a manual FOC-shape skeleton.

## Result Of Remedy

The local C.58 candidate is more credible, but full primitive derivation remains blocked.

## Remaining Failure

No tool converts the nonlinear capital-producer FOC into a typed first-order coefficient ledger with
side conditions and shock placement.

## Needed Capability

Owner MCP/skill: `MathDevMCP` plus future DSGE linearization skill.

Schema/API need:

```text
primitive_foc
steady_state_conditions
normalization
discount_object
growth_object
shock_object
linear_terms
coefficient_map
side_conditions
unmatched_terms
claim_limit
```

## Acceptance Test

Given BGS C.11 FOC, `S(1)=0`, `S'(1)=0`, and `S''>0`, emit the C.58 coefficient map or a precise
certificate explaining which discount/growth/shock definition is missing.
