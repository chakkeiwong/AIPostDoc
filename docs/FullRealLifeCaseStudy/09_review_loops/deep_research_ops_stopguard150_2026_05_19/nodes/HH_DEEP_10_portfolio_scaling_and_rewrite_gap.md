# HH-DEEP-10 Packet: Portfolio Scaling Boundary And Rewrite Gap

Date: 2026-05-19
Operation id: `OP-047`
Primary node: `HH-DEEP-01`
Selected node: `CH-HH-PORTFOLIO-SCALING-01`
Target chapter: Household block
Target class: `chapter_package`

## Operation Summary

This operation narrows the C.55-C.56 portfolio no-arbitrage blocker. The paper primitive source
supports quadratic adjustment costs and no-arbitrage equations; YAML supplies scaled linear
conditions. The remaining obstacle is the exact loglinear scaling from nonlinear costs and steady
state asset levels into `pac*KH` and `pac*BH`.

The operation also records a MathDevMCP rewrite gap: equality assumptions representing an already
known scaled equation were not applied as rewrites.

## Source Witnesses

- Paper C.5-C.6 no-arbitrage conditions:
  `/tmp/dynaremcp_qe_bgs_layout.txt:1727-1728`.
- YAML C.55-C.56 counterparts:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:34-35`.
- Prior portfolio/budget boundary packet:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/HH_DEEP_05_budget_source_witness_packet.md`.

## Scaling Boundary

YAML encodes:

```text
pac*KH*kh = (RK/R)*(rk(+1)-rd)
pac*BH*bh = (RB/R)*(rb(+1)-rd)
```

The paper source supports:

```text
E_t R^k_{t+1} = R^d_t [1 + kappa(K_{h,t}-K_h)]
E_t R^b_{t+1} = R^d_t [1 + kappa(B_{h,t}-B_h)].
```

The missing step is the full normalization:

```text
nonlinear excess return and portfolio cost
-> log-deviation returns
-> steady asset scale KH or BH
-> YAML `pac` naming convention
```

## MathDevMCP Diagnostic

Attempted check:

```text
kh = (RK/(R*pac*KH))*(rk-rd)
```

under the equation assumption:

```text
pac*KH*kh = (RK/R)*(rk-rd)
```

with nonzero denominators. MathDevMCP did not apply the equation assumption as a rewrite and
returned an unverified residual:

```text
(KH*R*kh*pac + RK*(rd - rk))/(KH*R*pac)
```

This is not a refutation of the portfolio scaling. It is a tool limitation for equation-assumption
rewriting.

## Claim Status Delta

| Claim | Status |
| --- | --- |
| paper source supports C.55-C.56 no-arbitrage origins | `admitted` |
| YAML scaled portfolio equations are plausible local candidates | `strengthened` |
| exact `pac*KH` / `pac*BH` scaling proof | `blocked_pending_loglinear_scaling_derivation` |
| MathDevMCP equation-assumption rewrite support | `needed` |

## Chapter Readiness Delta

Household readiness improves to:

```text
portfolio_no_arbitrage_source_admitted_scaling_boundary_explicit
```

The chapter can now explain why the portfolio equations are not arbitrary, while preserving the
precise scaling proof as a child node.

