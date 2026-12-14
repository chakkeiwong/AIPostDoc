# OBC-DEEP-03 Packet: Product-Zero Counterexample And Inequality Need

Date: 2026-05-19
Primary node: `DATA-OBC-DEEP-01`
Child node: `CH-OBC-REGIME-INEQUALITY-01`
Target chapter: OBC and diagnostic implementation semantics
Target class: `chapter_package`

## Operation Summary

This operation gives concrete certified arithmetic for a known OBC danger: product-zero residual
success is not equivalent to lower-bound semantics. It demonstrates that product-zero is satisfied
on the wrong branch unless inequalities are carried with the diagnostic object.

## Source Witnesses

- Trial-2 OBC chapter package:
  `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_policy_obc_c80/chapter_package_candidate.md`.
- Trial-2 OBC proof ledger:
  `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_policy_obc_c80/proof_obligation_ledger.md`.
- OBC fixture reports:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter09-obc-product/branch_report.md`.

## Product-Zero Equation

The arithmetic complementarity fixture uses:

```text
(r-x_bar)(r-rn)=0.
```

This equation is satisfied at both:

```text
r = x_bar
```

and:

```text
r = rn.
```

That is useful for arithmetic diagnostics but insufficient for max-rule semantics.

## MathDevMCP Evidence

MathDevMCP certified:

```text
(xbar-xbar)*(xbar-rn) = 0
```

and:

```text
(rn-xbar)*(rn-rn) = 0.
```

It also certified the same identities under opposite inequality assumptions:

```text
rn > xbar
```

for the `r=xbar` branch, and:

```text
xbar > rn
```

for the `r=rn` branch.

This is exactly the counterexample: product-zero can hold even when the chosen branch contradicts
the max-rule inequality.

## Proposition: Product-Zero Residual Success Cannot Promote OBC Runtime

### Statement

Product-zero residual success cannot promote an OBC diagnostic `.mod` candidate to runtime-ready
status unless the inequality conditions and regime-selection semantics are also admitted.

### Status

`proved_by_counterexample_and_certified_arithmetic`.

## Badge Delta

| Badge | Status |
| --- | --- |
| product_zero_arithmetic | `pass_static` |
| inequality_semantics | `blocked` |
| regime_selection | `blocked` |
| OBC_runtime | `blocked` |
| implementation_ready_mod | `rejected` |

## Tool-Design Requirement

Owner MCPs: `DynareMCP` and `MathDevMCP`.

Capability needed: `complementarity_counterexample_checker`.

Acceptance test:

For a product-zero equation, the tool should generate the two branch assignments and verify whether
each violates any declared inequality. It must refuse OBC promotion when no inequality set is
provided.

## Chapter Readiness Delta

OBC readiness improves from:

```text
typed_contract_admitted_runtime_blocked_with_qe_gap_dependency_explicit
```

to:

```text
typed_contract_admitted_with_product_zero_counterexample_and_inequality_gate
```

The chapter remains runtime-blocked, but the reason is now demonstrated with certified arithmetic.
