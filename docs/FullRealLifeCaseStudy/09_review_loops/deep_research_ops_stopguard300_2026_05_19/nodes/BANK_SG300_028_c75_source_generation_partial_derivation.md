# BANK-SG300-028: C.75 Source-Generation Partial Derivation

Date: 2026-05-19
Operation id: `OP-028`
Selected node: `CH-BANK-C75-SOURCE-GENERATION-PROOF-03`
Primary node: `BANK-SG300-C75`
Target chapter: Banking mechanism
Review target: `chapter_package`

## Research Question

What part of the C.75 source-generation argument can be stated without overclaiming?

## Partial Derivation

The paper states the identity:

```text
Lambda_t / Lambda_{t-1} * R^d_t = 1.
```

For log deviations, if:

```text
x_t = log(Lambda_t / Lambda_{t-1})
rd_t = log(R^d_t)
```

then:

```text
x_t + rd_t = 0
x_t = -rd_t.
```

If the C.75 local `Omega` expression uses this same SDF ratio component, then the deposit-return
contribution is:

```text
-OM*rd(-1)
```

which matches YAML.

## Missing Step

The missing step is proving that the rendered C.75 local variable uses exactly that ratio and the
same `rd` sign convention, rather than an inverse ratio or sign-reversed deposit-return object.

## Claim Delta

The source-generation proof is partially derived but not complete. YAML-minus remains dominant
local world, not final corrected equation.
