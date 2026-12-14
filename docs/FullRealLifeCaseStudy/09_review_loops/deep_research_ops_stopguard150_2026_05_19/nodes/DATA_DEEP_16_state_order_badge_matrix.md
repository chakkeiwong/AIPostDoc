# DATA-DEEP-16 Packet: State-Order Badge Matrix

Date: 2026-05-19
Operation id: `OP-098`
Primary node: `DATA-OBC-DEEP-01`
Selected node: `CH-DATA-STATE-ORDER-BADGE-MATRIX-01`
Target chapter: Data and measurement
Target class: `chapter_package`

## Operation Summary

This operation converts the state-order no-likelihood certificate into a badge matrix. It records
which parts of the observation contract pass diagnostically and which parts still block likelihood
or production observation-matrix promotion.

## Evidence Reviewed

- Observation-map candidate:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/DATA_DEEP_07_observation_map_candidate_packet.md`.
- State-order no-likelihood certificate:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/DATA_DEEP_08_state_order_no_likelihood_certificate.md`.
- Helper expansion contract:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/DATA_DEEP_15_helper_expansion_contract.md`.
- Dynare portfolio badge integration:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/DYN_DEEP_17_obc_data_badge_integration.md`.

## Badge Matrix

| Badge | Current status | Evidence | Claim limit |
| --- | --- | --- | --- |
| final CSV local witness | `pass_diagnostic` | sample-window and column-role packets | local final panel only |
| YAML observable map | `pass_static` | observation-map candidate | symbolic row contract |
| auxiliary-column exclusion | `pass_static` | column role matrix | default vector protected |
| intercept separation | `pass_static` | observation intercept policy | constants not state columns |
| helper expansion | `specified_not_executed` | helper expansion contract | row requirements only |
| solved state order | `blocked` | no solved transition manifest | no observation matrix |
| lead/expectation resolution | `blocked` | GZ spread uses forward returns | no Kalman row |
| raw-source parity | `blocked` | raw-source manifest gap | no production data parity |
| measurement covariance | `diagnostic_only` | covariance claim-limit packet | no production likelihood covariance |
| likelihood readiness | `rejected_current_evidence` | upstream badges fail/block | no filter claim |

## Claim Status Delta

| Claim | Status |
| --- | --- |
| data_contract badge is simply pass/fail | `rejected` |
| data_contract badge has multiple sub-badges | `admitted` |
| likelihood readiness can be inferred from observation-map and covariance | `rejected` |
| next production blocker | `solved_state_order_and_helper_expansion` |

## Chapter Readiness Delta

Data readiness improves to:

```text
state_order_badge_matrix_materialized_likelihood_rejected
```

The data chapter now has a compact promotion matrix comparable to the Dynare `.mod` badge matrix.
