# REAL-DEEP-12 Packet: Capital Share Identity Refinement

Date: 2026-05-19
Operation id: `OP-049`
Primary node: `REAL-DEEP-01`
Selected node: `CH-REAL-CAPITAL-ACCUMULATION-01`
Target chapter: Real side
Target class: `chapter_package`

## Operation Summary

This operation refines the capital accumulation packet by adding two certified identities for the
YAML `k_1` object. The identities clarify the survival and replacement-share interpretation of the
capital law without claiming the full investment-shock coefficient derivation.

## Source Witnesses

- YAML `k_1` definition:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:174`.
- YAML capital accumulation:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:45`.
- Prior capital accumulation packet:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/REAL_DEEP_05_capital_accumulation_packet.md`.

## Certified Identities

YAML defines:

```text
k_1 = 1 - (1-delta)/gamma.
```

MathDevMCP certified:

```text
1 - (1-delta)/gamma = (gamma - 1 + delta)/gamma
```

and:

```text
1 - (1 - (1-delta)/gamma) = (1-delta)/gamma.
```

Both checks used assumption:

```text
gamma != 0.
```

## Interpretation

The capital law:

```text
k = (1-k_1)k(-1) + k_1 i + ...
```

therefore has lagged-capital coefficient:

```text
(1-delta)/gamma,
```

and investment-share coefficient:

```text
(gamma - 1 + delta)/gamma.
```

These identities are consistent with trend-normalized capital accumulation.

## Claim Status Delta

| Claim | Status |
| --- | --- |
| lagged capital survival coefficient | `certified` |
| investment share coefficient | `certified` |
| trend-normalized interpretation of first two capital-law terms | `strengthened` |
| investment-shock coefficient derivation | `blocked` |

## Chapter Readiness Delta

Real-side readiness improves to:

```text
capital_survival_and_investment_share_identities_certified_shock_coefficient_blocked
```

This gives the real-side chapter a cleaner capital-accumulation subclaim.

