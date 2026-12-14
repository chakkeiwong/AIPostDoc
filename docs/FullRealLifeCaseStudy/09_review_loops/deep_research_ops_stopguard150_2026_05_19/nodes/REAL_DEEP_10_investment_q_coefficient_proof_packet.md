# REAL-DEEP-10 Packet: Investment Q-Coefficient Algebra

Date: 2026-05-19
Operation id: `OP-039`
Primary node: `REAL-DEEP-01`
Selected node: `CH-REAL-INVESTMENT-FOC-COMPLETE-01`
Target chapter: Real side
Target class: `chapter_package`

## Operation Summary

This operation proves the coefficient mapping between the paper C.58 investment equation and the
YAML investment Euler equation for the loading on Tobin's q. It narrows the investment blocker:
YAML's coefficient form matches the rendered paper equation under the existing `betabar*gamma`
mapping, while the full nonlinear-to-linear investment FOC remains blocked.

## Source Witnesses

- Rendered page image:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/source_witnesses/qe_bgs_appendixC_page-055.png`.
- Layout text extraction:
  `/tmp/dynaremcp_qe_bgs_layout.txt:2247-2270`.
- YAML investment Euler:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:23`.
- Prior investment source packet:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/REAL_DEEP_06_investment_primitive_source_packet.md`.

## Algebraic Mapping

Let:

```text
bg = betabar * gamma
phiss = S''
```

The rendered paper C.58 coefficient on `q^k_t` is:

```text
1 / ((1 + bg) * gamma^2 * S'')
```

YAML writes the investment equation as:

```text
i = (1/(1+bg))*(i(-1) + bg*i(+1) + (1/(gamma^2*phiss))*q) + eps_i
```

Therefore the YAML coefficient on `q` is:

```text
(1/(1+bg))*(1/(gamma^2*phiss)).
```

MathDevMCP certified:

```text
(1/(1+bg))*(1/(gamma**2*phiss)) = 1/((1+bg)*gamma**2*phiss)
```

with assumptions:

```text
1 + bg != 0,
gamma != 0,
phiss != 0.
```

Backend: `sympy`.
Status: `equivalent`.

## Claim Status Delta

| Claim | Status |
| --- | --- |
| YAML q-loading matches rendered C.58 coefficient under mapping | `proved_algebraically` |
| `phiss` maps to investment adjustment-cost curvature `S''` | `source_witness_strengthened` |
| full investment FOC from nonlinear capital-producer problem | `blocked` |
| investment shock term in capital accumulation fully derived | `still_blocked` |

## Chapter Readiness Delta

Real-side readiness improves to:

```text
investment_q_coefficient_algebra_proved_full_foc_blocked
```

The real-side chapter can now include a proved coefficient map for C.58 while honestly preserving
the primitive FOC as an open child node.

