# DATA-DEEP-13 Packet: Measurement Covariance Claim Limit

Date: 2026-05-19
Operation id: `OP-060`
Primary node: `DATA-OBC-DEEP-01`
Selected node: `CH-DATA-MEASUREMENT-COV-CLAIM-LIMIT-01`
Target chapter: Data and measurement
Target class: `chapter_package`

## Operation Summary

This operation limits the diagnostic measurement-covariance candidate. The prior packet materialized
diagonal entries using the paper policy and final CSV sample variances. This packet records what
that candidate can and cannot support.

## Source Witnesses

- Measurement policy packet:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/DATA_DEEP_04_measurement_error_policy_packet.md`.
- Diagnostic covariance packet:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/DATA_DEEP_06_measurement_covariance_candidate_packet.md`.
- Sample-window packet:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/DATA_DEEP_09_sample_window_completeness_packet.md`.

## Claim Limit

The covariance candidate supports:

```text
diagnostic diagonal scale implied by the paper's measurement-error policy and the local final CSV.
```

It does not support:

```text
production likelihood covariance,
raw-source parity,
state-space readiness,
posterior replication,
or exact estimation-environment parity.
```

## Required Promotion Badges

| Badge | Current status |
| --- | --- |
| paper measurement policy | `pass` |
| local final CSV sample variance | `diagnostic_pass` |
| raw-source/vintage parity | `blocked` |
| solved observation matrix | `blocked` |
| state-space transition | `blocked` |
| likelihood reference target | `blocked` |

## Claim Status Delta

| Claim | Status |
| --- | --- |
| diagnostic covariance candidate | `admitted_with_limits` |
| production covariance | `rejected_current_evidence` |
| likelihood readiness | `rejected_current_evidence` |

## Chapter Readiness Delta

Data readiness improves to:

```text
measurement_covariance_candidate_admitted_with_promotion_badges_blocked
```

