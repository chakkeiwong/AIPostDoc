# REAL-SG300-040: Rational-Expression Parser Tool Delta

Date: 2026-05-19
Operation id: `OP-040`
Selected node: `REAL-C58-FOC-DERIVE-01`
Primary node: `REAL-SG300-C58`
Target chapter: Tool design and real side
Review target: `postdoc_substance`

## Requirement

Requirement id: `TOOL-MATHDEV-RATIONAL-EXPRESSION-PARSER-01`

Original failure:

MathDevMCP returned backend encoding diagnostics for simple rational-expression identities with
powers and products, including the C.58 q-loading normalization.

Needed capability:

- parse powers and products in rational expressions robustly;
- separate denominator side conditions from expression syntax;
- emit certifying simplification or precise missing-assumption certificate.

Motivating artifact:

`nodes/REAL_SG300_038_c58_q_loading_inrun_mathdev_boundary.md`.

Acceptance test:

Given:

```text
(1/(1+bg))*(1/(gamma^2*phiss)) = 1/((1+bg)*gamma^2*phiss)
```

return certified equality under nonzero denominator assumptions.

## Claim Delta

The real-side proof gap is split into economic primitive debt and proof-tool parsing debt.
