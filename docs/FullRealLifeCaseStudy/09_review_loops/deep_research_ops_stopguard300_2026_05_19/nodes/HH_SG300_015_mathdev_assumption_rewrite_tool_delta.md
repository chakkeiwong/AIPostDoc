# HH-SG300-015: MathDevMCP Assumption-Rewrite Tool Delta

Date: 2026-05-19
Operation id: `OP-015`
Selected node: `CH-HH-C57-SOURCE-TEX-WITNESS-02`
Primary node: `HH-SG300-C57`
Target chapter: Tool design and household block
Review target: `postdoc_substance`

## Research Question

What tool-design requirement follows from the C.57 proof attempts in this run?

## Observed Behavior

MathDevMCP certified simple C.52/YAML coefficient simplifications, including:

```text
(h/g)/(1+h/g) = h/(g+h)
(1-h/g)/(sig_c*(1+h/g)) = (g-h)/(sig_c*(g+h))
```

However, a full coefficient-gap proof with nonzero assumptions returned an assumption-encoding
diagnostic rather than a certificate in this run. Stopguard150 had already isolated related
symbol/assumption encoding problems.

## Tool Requirement Delta

Requirement id: `TOOL-MATHDEV-ASSUMPTION-REWRITE-02`

Needed capability:

- distinguish algebraic simplification from assumption parser failure;
- support equality assumptions such as `k1=(gamma-1+delta)/gamma`;
- alpha-rename reserved symbols while preserving display names;
- emit a missing-assumption certificate instead of backend API errors.

Acceptance test:

Given C.57 coefficient-gap and capital-law identities with nonzero denominators and equality
assumptions, return either a proof or a precise missing-assumption certificate. Do not return a
backend API arity exception as a mathematical result.

## Claim Delta

The C.57 mathematical uncertainty is not inflated by backend encoding issues. The tool gap is
harvested as an executable requirement.
