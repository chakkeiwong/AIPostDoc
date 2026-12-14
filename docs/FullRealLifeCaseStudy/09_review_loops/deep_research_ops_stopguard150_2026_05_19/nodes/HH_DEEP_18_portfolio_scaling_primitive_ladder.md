# HH-DEEP-18 Packet: Portfolio Scaling Primitive Ladder

Date: 2026-05-19
Operation id: `OP-113`
Primary node: `HH-DEEP-01`
Selected node: `CH-HH-PORTFOLIO-SCALING-PRIMITIVE-01`
Target chapter: Household block
Target class: `chapter_package`

## Operation Summary

This operation deepens the C.55-C.56 portfolio branch by connecting the C.2 adjustment-cost budget
source to the YAML scaled local equations. It proves one small scale identity and states the
remaining primitive derivation debt.

## Source Witnesses

- Budget constraint with capital/bond adjustment costs:
  `/tmp/dynaremcp_qe_bgs_layout.txt:1708-1714`.
- No-arbitrage conditions C.5-C.6:
  `/tmp/dynaremcp_qe_bgs_layout.txt:1726-1728`.
- Linear C.55-C.56:
  `/tmp/dynaremcp_qe_bgs_layout.txt:2243-2251`.
- YAML portfolio equations:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:33-35`.

## MathDevMCP Scale Identity

MathDevMCP/SymPy certified:

```text
kappa*(KH*(1+kh)-KH) = kappa*KH*kh
```

under:

```text
KH != 0
```

This is a local scale identity showing how a linear deviation around steady household capital
holdings produces a `kappa*KH*kh` term. It does not by itself derive the expected-return side or the
full timing convention.

## Ladder

| Step | Status | Evidence / blocker |
| --- | --- | --- |
| adjustment-cost budget term exists | `admitted_source` | C.2. |
| no-arbitrage route exists | `admitted_source` | C.5-C.6. |
| linear scale term `kappa*KH*kh` | `proved_algebraically` | MathDevMCP identity above. |
| YAML scaled equations | `source_mapped` | YAML lines 34-35. |
| expected return timing `(+1)` versus paper notation | `partially_mapped` | YAML and equation atlas expose lead returns. |
| full portfolio FOC derivation | `blocked` | needs full differentiation of budget adjustment costs and timing convention. |

## Claim Status Delta

| Claim | Status |
| --- | --- |
| `pac*KH`/`pac*BH` are arbitrary scale factors | `rejected` |
| local scale route from adjustment-cost deviations | `proved_for_linear_scale_identity` |
| C.55-C.56 full primitive derivation | `blocked_pending_return_timing_and_adjustment_cost_FOC` |

## Chapter Readiness Delta

Household readiness improves to:

```text
portfolio_scaling_ladder_materialized_with_local_scale_identity
```

This strengthens the portfolio subsection without promoting it to a complete household proof.
