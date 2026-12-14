# BANK-SG300-056: SDF Indexer Tool Requirement

Date: 2026-05-19
Operation id: `OP-056`
Selected node: `CH-BANK-C75-OMEGA-RATIO-TRACE-04`
Primary node: `BANK-SG300-C75`
Target chapter: Tool design and banking mechanism
Review target: `postdoc_substance`

## Tool Requirement

Requirement id: `TOOL-BANK-SDF-INDEXER-01`

## Original Failure

C.75 sign adjudication repeatedly depended on manual reasoning about `Lambda_t/Lambda_{t-1}`,
`Omega_t`, `R^d_t`, and lagged deposit settlement. The current toolchain can list equations but
does not emit a typed settlement/sign trace for SDF objects.

## Attempted Remedy

The run created a manual source packet and conditional derivation for the C.75 sign fork.

## Result Of Remedy

The YAML-minus world is stronger, and timing-only rescue is pruned as a sufficient explanation.

## Remaining Failure

There is still no machine artifact that traces SDF definitions, timing, sign conventions, and
settlement identities across C.23, C.74, C.75, C.76, YAML, and diagnostic `.mod` files.

## Needed Capability

Owner MCP/skill: `DynareMCP` plus `MathDevMCP`.

Schema/API need:

```text
sdf_object
source_equation
definition_type
settlement_period
return_object
loglinear_identity
sign_implication
model_equation_instances
conflicting_witnesses
claim_limit
```

## Acceptance Test

Given BGS C.23/C.74/C.75/C.76 source text, YAML C.75, and iter07-b C.75, emit a trace showing
whether `omeg = -rd(-1) + ...` follows conditionally from the SDF identity, or return a precise
missing-definition certificate.
