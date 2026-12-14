# DATA-DEEP-15 Packet: Helper Expansion Contract

Date: 2026-05-19
Operation id: `OP-097`
Primary node: `DATA-OBC-DEEP-01`
Selected node: `CH-DATA-HELPER-EXPANSION-CONTRACT-01`
Target chapter: Data and measurement
Target class: `chapter_package`

## Operation Summary

This operation materializes the helper expansion contract needed before the observation-map
candidate can become an observation matrix. It separates direct state rows from helper rows that
require lag, lead, or derived-variable resolution.

## Source Witnesses

- YAML observables:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:146-157`.
- YAML helper definitions:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:111-120,135-136`.
- Observation-map candidate:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/DATA_DEEP_07_observation_map_candidate_packet.md`.

## Helper Expansion Table

| Observable | Measurement expression | Helper expansion needed | State-order implication |
| --- | --- | --- | --- |
| `GDP` | `trend + dy` | `dy = y - y(-1)` | requires current and lagged `y` or solved growth helper |
| `Cons` | `trend + dc` | `dc = c - c(-1)` | requires current and lagged `c` or solved growth helper |
| `Inv` | `trend + di` | `di = i - i(-1)` | requires current and lagged `i` or solved growth helper |
| `Lab` | `mean_l + l` | direct | requires `l` state/helper role |
| `Infl` | `mean_Pi + Pi` | direct | requires `Pi` role and inflation convention |
| `Wage` | `trend + dw` | `dw = w - w(-1)` | requires current and lagged `w` or solved growth helper |
| `FFR` | nominal steady object plus `r` | nonlinear steady constant plus policy-rate deviation | requires constant policy and `r` role |
| `CB_Bonds_10Y` | `eps_qe_b_GDP` | direct QE helper | requires OBC/QE regime policy |
| `CBL` | `cbl` | direct | requires CBL scale convention |
| `CB_Loans` | `eps_qe_k_GDP` | direct QE helper | requires OBC/QE regime policy |
| `GZSpread` | `mean_spread + excessreturnkb` | `excessreturnkb = rk(+1)-rb(+1)` | requires lead/expectation resolution or solved expected-return helper |

## Claim Status Delta

| Claim | Status |
| --- | --- |
| observation rows can be loaded directly on current endogenous variables | `rejected` |
| growth-rate rows require lag/helper expansion | `admitted` |
| GZ spread row requires lead/expectation policy | `admitted` |
| production observation matrix | `blocked_pending_helper_expansion_and_state_order` |

## Tool-Design Requirement Delta

`observation_matrix_contract_builder` must emit:

```text
helper_expression,
current_state_dependencies,
lag_state_dependencies,
lead_or_expectation_dependencies,
helper_pre_solved_status,
claim_limit
```

## Chapter Readiness Delta

Data readiness improves to:

```text
helper_expansion_contract_materialized_state_order_still_blocked
```

This changes the state-order blocker from a generic missing runtime object into row-specific
expansion requirements.
