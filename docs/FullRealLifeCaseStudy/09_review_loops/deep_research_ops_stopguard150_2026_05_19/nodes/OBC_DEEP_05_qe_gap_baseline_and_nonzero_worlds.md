# OBC-DEEP-05 Packet: QE Gap Baseline And Nonzero Worlds

Date: 2026-05-19
Operation id: `OP-053`
Primary node: `DATA-OBC-DEEP-01`
Selected node: `CH-OBC-QE-GAP-NONZERO-PHI-01`
Target chapter: OBC and QE policy semantics
Target class: `chapter_package`

## Operation Summary

This operation separates two OBC/QE worlds that were easy to conflate. In the baseline YAML
calibration, `phi_qeb=0` and `phi_qek=0`, so the QE feedback terms that contain the OBC gap `r-rn`
are muted. In nonzero QE feedback hypothesis worlds, the same gap is structurally central and must
not be erased by treating `r=rn` as a global unconstrained equality.

## Source Witnesses

- YAML policy and QE feedback equations:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:139-141`.
- YAML constrained placeholder:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:143-144`.
- YAML calibrated policy/QE coefficients:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:260-262`.
- OBC typed inspector schema:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/OBC_DEEP_04_typed_inspector_acceptance_schema.md`.

## World Split

| World | Status | Implication |
| --- | --- | --- |
| baseline zero-feedback world | `admitted_for_calibrated_yaml_baseline` | `phi_qeb=phi_qek=0` mutes the direct QE feedback coefficient |
| nonzero QE feedback world | `survives_as_policy_hypothesis` | `r-rn` must be preserved as a typed gap object |
| global unconstrained `r=rn` world | `rejected_for_nonzero_feedback_hypotheses` | erases the mechanism being tested |
| OBC runtime-ready world | `blocked` | requires typed inspector or runtime validation |

## Claim Status Delta

| Claim | Status |
| --- | --- |
| baseline calibration proves OBC gap irrelevant in all worlds | `rejected` |
| direct QE feedback is muted in baseline zero-phi calibration | `admitted` |
| nonzero QE feedback branches require OBC gap preservation | `admitted` |
| pydsge/OBC runtime validation | `blocked` |

## Chapter Readiness Delta

OBC/QE readiness improves to:

```text
baseline_zero_phi_and_nonzero_qe_gap_worlds_separated
```

This lets the chapter discuss why a diagnostic `.mod` may be baseline-mute for QE feedback while
still requiring typed gap semantics for policy-counterfactual worlds.

