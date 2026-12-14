# HH-SG300-035: MathDevMCP Regression Case V2

Date: 2026-05-19
Operation id: `OP-035`
Selected node: `CH-HH-C57-PRIMITIVE-NORMALIZATION-PROOF-03`
Primary node: `HH-SG300-C57`
Target chapter: Tool design and household block
Review target: `postdoc_substance`

## Tool Regression Case

MathDevMCP should handle:

```text
h*g - h/g = h*(g^2-1)/g
```

with `g != 0`.

Observed in this run:

```text
backend_not_encodable
```

The same tool can certify simpler additive sign identities for C.75. Therefore the failure is not a
global inability to use SymPy; it is a parser/assumption/symbol-power regression.

## Acceptance Test

The future tool must either certify the identity or return a missing-assumption certificate naming
`g != 0`. It must not return a backend API diagnostic as if it were a mathematical uncertainty.

## Claim Delta

The postdoc-agent tool-design chapter gains a concrete, reproducible algebra-regression fixture.
