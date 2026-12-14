# DATA-DEEP-07 Packet: Observation Map Candidate

Date: 2026-05-19
Operation id: `OP-041`
Primary node: `DATA-OBC-DEEP-01`
Selected node: `CH-DATA-OBSERVATION-MATRIX-01`
Target chapter: Data and measurement
Target class: `chapter_package`

## Operation Summary

This operation materializes an observation-map candidate from the YAML observable block, the final
CSV header, the MATLAB transformation contract, and the diagnostic measurement-covariance packet.
It does not create a production observation matrix because the solved state vector and state order
are still absent. It does create the row-level contract that an observation-matrix builder must
consume.

## Source Witnesses

- YAML observables:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:146-157`.
- YAML growth-rate helper definitions:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:117-120`.
- Final CSV header:
  `docs/FullRealLifeCaseStudy/00_sources/BGS_est_data.csv`.
- MATLAB transformation contract:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/DATA_DEEP_02_transformation_contract_packet.md`.
- Diagnostic covariance candidate:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/DATA_DEEP_06_measurement_covariance_candidate_packet.md`.

## Observation-Map Candidate

| Observable | CSV column | YAML measurement expression | Required model objects | Transform class | Measurement variance status |
| --- | --- | --- | --- | --- | --- |
| `GDP` | `GDP` | `trend + dy` | `trend`, `dy`, `y`, `y(-1)` | per-capita real GDP log growth | diagnostic variance materialized |
| `Cons` | `Cons` | `trend + dc` | `trend`, `dc`, `c`, `c(-1)` | per-capita real consumption log growth | diagnostic variance materialized |
| `Inv` | `Inv` | `trend + di` | `trend`, `di`, `i`, `i(-1)` | per-capita real investment log growth | diagnostic variance materialized |
| `Lab` | `Lab` | `mean_l + l` | `mean_l`, `l` | demeaned log quarterly labor hours | diagnostic variance materialized |
| `Infl` | `Infl` | `mean_Pi + Pi` | `mean_Pi`, `Pi` | GDP-deflator inflation | diagnostic variance materialized |
| `Wage` | `Wage` | `trend + dw` | `trend`, `dw`, `w`, `w(-1)` | real wage log growth | diagnostic variance materialized |
| `FFR` | `FFR` | `(PI/(beta*gamma^(-sig_c))-1)*100 + r` | `PI`, `beta`, `gamma`, `sig_c`, `r` | quarterly federal funds rate | diagnostic variance materialized with FFR extra scale |
| `CB_Bonds_10Y` | `CB_Bonds_10Y` | `eps_qe_b_GDP` | `eps_qe_b_GDP`, `eps_qe_b` | 10-year equivalent Treasury holdings over GDP | diagnostic variance materialized |
| `CBL` | `CBL` | `cbl` | `cbl` | liquidity injections over GDP | diagnostic variance materialized |
| `CB_Loans` | `CB_Loans` | `eps_qe_k_GDP` | `eps_qe_k_GDP`, `eps_qe_k` | capital-security purchases over GDP | diagnostic variance materialized |
| `GZSpread` | `GZSpread` | `mean_spread + excessreturnkb` | `mean_spread`, `excessreturnkb`, `rk(+1)`, `rb(+1)` | quarterly GZ spread | diagnostic variance materialized |

## Why This Is Not A Production Observation Matrix

A production observation matrix requires an ordered solved-state vector and a convention for
constants, leads/lags, shocks, and derived helper variables. This operation has only a symbolic
row-level map. For example, `GDP` loads on `dy`, but `dy` itself is a helper object defined by
`y-y(-1)`; `GZSpread` loads on a forward-looking excess-return helper. Without a solved state
ordering, the row cannot be converted into numeric matrix columns.

## Claim Status Delta

| Claim | Status |
| --- | --- |
| paper/YAML/final-CSV observable names have row-level map | `materialized_candidate` |
| diagnostic measurement variance can be attached by observable | `materialized_candidate` |
| production observation matrix | `blocked_by_solved_state_order_absence` |
| likelihood/filter readiness | `rejected_current_evidence` |

## Chapter Readiness Delta

Data readiness improves from:

```text
diagnostic_measurement_covariance_candidate_materialized_likelihood_blocked
```

to:

```text
observation_map_candidate_materialized_state_order_blocked
```

This is thesis-useful because it shows exactly what the measurement chapter can claim before a
state-space runtime exists.

