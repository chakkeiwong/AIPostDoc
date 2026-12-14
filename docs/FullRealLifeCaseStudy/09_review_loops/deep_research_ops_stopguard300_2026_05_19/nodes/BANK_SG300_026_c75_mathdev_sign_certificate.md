# BANK-SG300-026: C.75 MathDevMCP Sign Difference Certificate

Date: 2026-05-19
Operation id: `OP-026`
Selected node: `CH-BANK-C75-SOURCE-GENERATION-PROOF-03`
Primary node: `BANK-SG300-C75`
Target chapter: Banking mechanism
Review target: `chapter_package`

## Research Question

Can the local algebraic difference between the rendered-plus and YAML-minus C.75 worlds be
certified inside this Stopguard300 run?

## MathDevMCP Results

MathDevMCP certified:

```text
OM*(-rd) + OM*rd = 0
```

and:

```text
OM*rd - (-OM*rd) = 2*OM*rd.
```

These checks certify the local sign arithmetic. They do not decide the source convention.

## Claim Delta

The C.75 candidate can now cite an in-run MathDevMCP certificate for the plus/minus difference while
still forbidding final typo claims.
