# OBC-DEEP-07 Packet: Wrong-Branch Counterexample Certificate

Date: 2026-05-19
Operation id: `OP-082`
Primary node: `DATA-OBC-DEEP-01`
Selected node: `CH-OBC-PRODUCT-ZERO-WRONG-BRANCH-01`
Target chapter: OBC and diagnostic implementation semantics
Target class: `mod_candidate_promotion`

## Operation Summary

This operation gives the OBC chapter an explicit wrong-branch certificate for the product-zero
diagnostic branch. It refines the earlier product-zero warning by tying it to the current
Stopguard150 fixture badge matrix and to the branch reports used for `.mod` candidate ranking.

## Source Witnesses

- Product-zero diagnostic `.mod`:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter09-obc-product/diagnostic_candidate_mod.mod`.
- Product-zero branch report:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter09-obc-product/branch_report.md`.
- Earlier counterexample packet:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/OBC_DEEP_03_product_zero_counterexample_packet.md`.
- Fixture badge matrix:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/OBC_DEEP_06_fixture_badge_matrix.md`.

## Counterexample

The product-zero branch encodes:

```text
comp_gap = (r - x_bar)*(r - rn)
comp_gap = 0
```

If `x_bar > rn`, max-rule semantics require `r = x_bar`. The assignment `r = rn` still satisfies
the product-zero equation because:

```text
(rn - x_bar)*(rn - rn) = 0.
```

If `rn > x_bar`, max-rule semantics require `r = rn`. The assignment `r = x_bar` still satisfies
the product-zero equation because:

```text
(x_bar - x_bar)*(x_bar - rn) = 0.
```

Thus product-zero residual success alone cannot distinguish the economically valid branch from the
wrong branch.

## Proposition

Product-zero residual success is necessary but not sufficient for lower-bound OBC semantics. The
missing object is not another residual smoke test; it is a typed inequality/regime-selection
contract.

## Claim Status Delta

| Claim | Status |
| --- | --- |
| product-zero residual pass proves OBC semantics | `rejected_by_wrong_branch_counterexample` |
| inequality/regime metadata required for promotion | `admitted` |
| product-zero branch remains useful diagnostic candidate | `admitted_with_limit` |
| OBC runtime readiness | `blocked` |

## `.mod` Badge Delta

| Badge | Status | Evidence path |
| --- | --- | --- |
| product_zero_arithmetic | `pass_static` | product branch report and diagnostic `.mod` |
| inequality_semantics | `fail_or_blocked` | wrong-branch counterexample above |
| regime_selection | `blocked` | no runtime or typed inspector output |
| OBC_runtime | `blocked` | no trusted runtime trace |

## Chapter Readiness Delta

OBC readiness improves to:

```text
product_zero_wrong_branch_counterexample_certified
```

This operation gives the chapter a precise reason to reject product-zero promotion rather than a
generic statement that OBC runtime is unavailable.
