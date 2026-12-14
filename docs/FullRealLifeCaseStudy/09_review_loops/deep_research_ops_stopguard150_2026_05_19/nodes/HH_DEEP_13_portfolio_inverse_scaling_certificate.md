# HH-DEEP-13 Packet: Portfolio Inverse-Scaling Certificate

Date: 2026-05-19
Operation id: `OP-063`
Primary node: `HH-DEEP-01`
Selected node: `CH-HH-PORTFOLIO-INVERSE-SCALING-01`
Target chapter: Household block
Target class: `chapter_package`

## Operation Summary

This operation converts the C.55-C.56 portfolio scaling boundary into a sharper local algebraic
certificate. Earlier packets admitted the source of the no-arbitrage conditions and recorded a
tool rewrite gap. This packet proves the inverse forms of the YAML equations, conditional on the
YAML scaled equations themselves.

It does not derive `pac*KH` or `pac*BH` from nonlinear primitives. It certifies the local algebra
needed to state the implied portfolio holdings in candidate-world form.

## Source Witnesses

- Paper no-arbitrage conditions C.5-C.6:
  `/tmp/dynaremcp_qe_bgs_layout.txt:1727-1728`.
- YAML C.55-C.56:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:34-35`.
- Portfolio scaling boundary:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/HH_DEEP_10_portfolio_scaling_and_rewrite_gap.md`.

## Certified Local Inverse Forms

YAML C.55:

```text
pac*KH*kh = (RK/R)*(rk(+1)-rd)
```

implies the local inverse candidate:

```text
kh = RK*(rk(+1)-rd)/(R*pac*KH).
```

MathDevMCP certified:

```text
pac*KH*(RK*(rk-rd)/(R*pac*KH)) == (RK/R)*(rk-rd).
```

YAML C.56:

```text
pac*BH*bh = (RB/R)*(rb(+1)-rd)
```

implies the local inverse candidate:

```text
bh = RB*(rb(+1)-rd)/(R*pac*BH).
```

MathDevMCP certified:

```text
pac*BH*(RB*(rb-rd)/(R*pac*BH)) == (RB/R)*(rb-rd).
```

Backend: `sympy`.
Status for both checks: `equivalent`.

## Boundary

The certificate proves only the inverse algebra of the already-scaled YAML equations. The following
remain blocked:

- deriving `pac*KH` and `pac*BH` from the nonlinear quadratic adjustment costs;
- mapping paper asset levels and trend normalization into YAML steady scales;
- proving the portfolio adjustment parameter equality between paper `kappa` and YAML `pac`;
- deciding whether lead timing should be written as `(+1)` or expectation notation in chapter prose.

## Claim Status Delta

| Claim | Status |
| --- | --- |
| local inverse forms for C.55-C.56 | `proved_algebraically_under_scaled_yaml_equations` |
| exact nonlinear-to-linear scaling of `pac*KH`/`pac*BH` | `blocked_pending_primitive_scaling_derivation` |
| portfolio equations have no usable candidate-world implication | `rejected` |

## Chapter Readiness Delta

Household readiness improves to:

```text
portfolio_inverse_forms_certified_scaled_origin_still_blocked
```

This gives the chapter a usable candidate-world statement for household portfolio holdings without
promoting the full primitive derivation.
