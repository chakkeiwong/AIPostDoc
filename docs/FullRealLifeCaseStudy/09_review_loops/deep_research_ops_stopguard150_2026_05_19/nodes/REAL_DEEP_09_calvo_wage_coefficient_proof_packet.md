# REAL-DEEP-09 Packet: Wage Calvo Coefficient Algebra

Date: 2026-05-19
Operation id: `OP-038`
Primary node: `REAL-DEEP-01`
Selected node: `CH-REAL-CALVO-COEFFICIENT-DERIVATION-01`
Target chapter: Real side
Target class: `chapter_package`

## Operation Summary

This operation proves the algebraic mapping between the paper C.68 wage Phillips-curve loading on
`w^h_t - w_t` and the YAML `kappa_w` representation. As with the price coefficient, this is a
coefficient-level proof, not a full wage-Calvo primitive derivation.

## Source Witnesses

- Rendered page image:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/source_witnesses/qe_bgs_appendixC_page-056.png`.
- Layout text extraction:
  `/tmp/dynaremcp_qe_bgs_layout.txt:2310-2317`.
- YAML wage equation and `kappa_w`:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:43,185`.
- Prior source mapping:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/REAL_DEEP_07_calvo_primary_source_mapping_packet.md`.

## Algebraic Mapping

Let:

```text
bg = betabar * gamma
```

The paper C.68 coefficient on `(w^h_t - w_t)` is:

```text
((1 - zeta_w)*(1 - bg*zeta_w))
/ ((1 + bg)*zeta_w*((lambda_w - 1)*epsilon_w + 1)).
```

YAML encodes:

```text
kappa_w = (1-zeta_w)*(1-bg*zeta_w)/((1+bg)*zeta_w)
          * (1/((lamb_w-1)*epsilon+1))
```

MathDevMCP certified:

```text
((1-zeta_w)*(1-bg*zeta_w))/(((1+bg)*zeta_w)*((lamb_w-1)*epsilon+1))
=
(1-zeta_w)*(1-bg*zeta_w)/((1+bg)*zeta_w)*(1/((lamb_w-1)*epsilon+1))
```

with assumptions:

```text
zeta_w != 0,
(lamb_w-1)*epsilon + 1 != 0,
1 + bg != 0.
```

Backend: `sympy`.
Status: `equivalent`.

## Claim Status Delta

| Claim | Status |
| --- | --- |
| YAML `kappa_w` algebra matches paper C.68 wage loading under mapping | `proved_algebraically` |
| paper/YAML wage markup driver `(wh-w)` is aligned | `strengthened` |
| full wage-Calvo primitive derivation | `blocked` |
| exact labor-service aggregator derivation | `blocked` |

## Chapter Readiness Delta

Real-side readiness improves to:

```text
price_and_wage_calvo_coefficient_algebra_proved_primitive_derivations_blocked
```

This materially improves the real-side chapter because the coefficient-form mismatch is no longer
the main blocker; the remaining blocker is explicitly primitive and proof-theoretic.

