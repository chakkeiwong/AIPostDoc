# DATA-DEEP-17 Packet: Covariance Promotion Gate Integration

Date: 2026-05-19
Operation id: `OP-099`
Primary node: `DATA-OBC-DEEP-01`
Selected node: `CH-DATA-COVARIANCE-PROMOTION-GATE-INTEGRATION-01`
Target chapter: Data and measurement
Target class: `chapter_package`

## Operation Summary

This operation integrates the diagnostic covariance candidate with the state-order and raw-parity
badges. It prevents the numeric diagonal covariance table from being used as a proxy for likelihood
readiness.

## Evidence Reviewed

- Measurement-error policy witness:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/DATA_DEEP_04_measurement_error_policy_packet.md`.
- Diagnostic measurement covariance candidate:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/DATA_DEEP_06_measurement_covariance_candidate_packet.md`.
- Measurement covariance claim limit:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/DATA_DEEP_13_measurement_covariance_claim_limit_packet.md`.
- State-order badge matrix:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/DATA_DEEP_16_state_order_badge_matrix.md`.

## Promotion Gate

| Gate | Current status | Why it matters |
| --- | --- | --- |
| paper measurement-error policy | `pass` | source policy exists |
| local final CSV variance | `diagnostic_pass` | numeric scale exists for local panel |
| observable row identity | `pass_static` | covariance entries can be labeled |
| auxiliary-column exclusion | `pass_static` | covariance dimension protected at eleven rows |
| raw-source/vintage parity | `blocked` | local panel may not reproduce production inputs |
| solved observation matrix | `blocked` | covariance cannot be attached to a production measurement equation |
| state transition | `blocked` | no filter covariance interaction |
| reference likelihood target | `blocked` | no validation target |

## Claim Status Delta

| Claim | Status |
| --- | --- |
| diagnostic covariance candidate is useful chapter evidence | `admitted` |
| diagnostic covariance candidate is production covariance | `rejected` |
| covariance badge can pass independently of state-order badge | `rejected_for_likelihood_promotion` |
| next covariance promotion artifact | `state_order_plus_raw_parity_plus_reference_likelihood` |

## Tool-Design Requirement Delta

`covariance_promotion_gate` must consume the state-order badge matrix and raw-source manifest status
before returning anything stronger than `diagnostic_covariance`.

## Chapter Readiness Delta

Data readiness improves to:

```text
covariance_promotion_gate_integrated_with_state_order_and_raw_parity
```

The measurement chapter can now show the numeric covariance candidate while refusing a likelihood
claim.
