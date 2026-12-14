# OBC-SG300-153: Product-Zero Counterexample Certificate

Selected node: `CH-OBC-RUNTIME-SEMANTICS-03`
Primary node: `OBC-SG300-C80`
Operation type: `mathdev_proof_obligation_operation`
Target chapter: Policy, QE, and OBC/runtime
Review target: `chapter_package`

## Research Question

Can the run re-certify that product-zero arithmetic alone is insufficient for lower-bound semantics?

## Counterexample

Let:

```text
x_bar = 0
rn = 1
r = 0
```

Then:

```text
(r-x_bar)*(r-rn) = (0-0)*(0-1) = 0.
```

MathDevMCP certified the product-zero equality in this run.

But:

```text
max(x_bar,rn) = max(0,1) = 1,
r = 0 != 1.
```

MathDevMCP returned a mismatch for `0 = 1`, as expected.

For contrast, the interior point:

```text
x_bar = 0
rn = 1
r = 1
```

satisfies both the product-zero equality and the max rule.

## Claim Delta

The product-zero branch remains a useful diagnostic arithmetic artifact, but it cannot be promoted
to OBC semantics unless inequality metadata is also carried:

```text
r >= x_bar
r >= rn
```

No runtime or implementation readiness follows.
