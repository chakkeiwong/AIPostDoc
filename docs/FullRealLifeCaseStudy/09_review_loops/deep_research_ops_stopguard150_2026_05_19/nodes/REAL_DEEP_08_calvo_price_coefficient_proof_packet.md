# REAL-DEEP-08 Packet: Price Calvo Coefficient Algebra

Date: 2026-05-19
Operation id: `OP-037`
Primary node: `REAL-DEEP-01`
Selected node: `CH-REAL-CALVO-COEFFICIENT-DERIVATION-01`
Target chapter: Real side
Target class: `chapter_package`

## Operation Summary

This operation proves the algebraic mapping between the paper C.67 price Phillips-curve coefficient
and the YAML `kappa` representation. It does not derive the Calvo first-order conditions from the
nonlinear price-setting problem. It narrows the remaining blocker from "coefficient mismatch" to
"primitive Calvo/Kimball derivation still required."

## Source Witnesses

- Rendered page image:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/source_witnesses/qe_bgs_appendixC_page-055.png`.
- Layout text extraction:
  `/tmp/dynaremcp_qe_bgs_layout.txt:2292-2302`.
- YAML price equation and `kappa`:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:41,184`.
- Prior source mapping:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/REAL_DEEP_07_calvo_primary_source_mapping_packet.md`.

## Algebraic Mapping

Let:

```text
bg = betabar * gamma
```

The paper C.67 coefficient on marginal cost is:

```text
((1 - zeta_p)*(1 - bg*zeta_p))
/ ((1 + bg*i_p)*zeta_p*((Phi - 1)*epsilon_p + 1)).
```

YAML encodes:

```text
kappa = ((1-zeta_p)*(1-bg*zeta_p)/zeta_p)/((lamb_p-1)*epsilon+1)
Pi = (1/(1+bg*i_p))*(bg*Pi(+1) + i_p*Pi(-1) + kappa*mc) + eps_p
```

Under the mapping:

```text
lamb_p = Phi_p = Phi,
epsilon = epsilon_p,
bg = betabar*gamma,
```

the YAML coefficient on `mc` is:

```text
(1/(1+bg*i_p))*kappa.
```

MathDevMCP certified:

```text
((1-zeta_p)*(1-bg*zeta_p))/(zeta_p*((lamb_p-1)*epsilon+1)*(1+bg*i_p))
=
(1/(1+bg*i_p))*(((1-zeta_p)*(1-bg*zeta_p)/zeta_p)/((lamb_p-1)*epsilon+1))
```

with assumptions:

```text
zeta_p != 0,
(lamb_p-1)*epsilon + 1 != 0,
1 + bg*i_p != 0.
```

Backend: `sympy`.
Status: `equivalent`.

## Claim Status Delta

| Claim | Status |
| --- | --- |
| YAML price `kappa` algebra matches paper C.67 coefficient under mapping | `proved_algebraically` |
| BGS price equation is recognizable as indexed NKPC with Kimball denominator | `strengthened` |
| full Calvo/Kimball primitive derivation | `blocked` |
| thesis-grade real-side chapter from coefficient algebra alone | `rejected` |

## Chapter Readiness Delta

Real-side readiness improves from:

```text
calvo_primary_source_mapped_coefficient_derivation_blocked
```

to:

```text
price_calvo_coefficient_algebra_proved_primitive_derivation_blocked
```

The next safe child is the corresponding wage coefficient proof and then a primitive-derivation
boundary statement for what remains.

