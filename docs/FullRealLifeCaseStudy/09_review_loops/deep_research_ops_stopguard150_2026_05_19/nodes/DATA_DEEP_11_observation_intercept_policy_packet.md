# DATA-DEEP-11 Packet: Observation Intercept Policy

Date: 2026-05-19
Operation id: `OP-058`
Primary node: `DATA-OBC-DEEP-01`
Selected node: `CH-DATA-OBSERVATION-INTERCEPT-01`
Target chapter: Data and measurement
Target class: `chapter_package`

## Operation Summary

This operation separates observation loadings from intercept/constant terms in the YAML observable
block. The observation-map candidate cannot become a matrix until constants such as `trend`,
`mean_l`, `mean_Pi`, and `mean_spread` are handled separately from state loadings.

## Source Witnesses

- YAML observable block:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:146-157`.
- YAML parameter block:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:235-241`.
- Observation-map candidate:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/DATA_DEEP_07_observation_map_candidate_packet.md`.

## Intercept Policy

| Observable | Constant/intercept object | State/helper object |
| --- | --- | --- |
| `GDP` | `trend` | `dy` |
| `Cons` | `trend` | `dc` |
| `Inv` | `trend` | `di` |
| `Lab` | `mean_l` | `l` |
| `Infl` | `mean_Pi` | `Pi` |
| `Wage` | `trend` | `dw` |
| `FFR` | `(PI/(beta*gamma^(-sig_c))-1)*100` | `r` |
| `CB_Bonds_10Y` | `0` | `eps_qe_b_GDP` |
| `CBL` | `0` | `cbl` |
| `CB_Loans` | `0` | `eps_qe_k_GDP` |
| `GZSpread` | `mean_spread` | `excessreturnkb` |

## Claim Status Delta

| Claim | Status |
| --- | --- |
| observation rows are pure state loadings | `rejected` |
| intercept policy required before observation matrix promotion | `admitted` |
| production observation matrix | `blocked_by_intercept_and_state_order_contract` |

## Tool-Design Requirement

Owner MCP: `DynareMCP` plus state-space/likelihood MCP.

Capability needed: observation contract builder must emit separate `constant_terms` and
`state_or_helper_loadings` fields. It must not fold constants into the state vector silently.

## Chapter Readiness Delta

Data readiness improves to:

```text
observation_intercept_policy_explicit_matrix_promotion_blocked
```

