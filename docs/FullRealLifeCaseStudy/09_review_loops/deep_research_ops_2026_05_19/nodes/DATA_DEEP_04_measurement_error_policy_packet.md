# DATA-DEEP-04 Packet: Measurement-Error Policy Witness

Date: 2026-05-19
Primary node: `DATA-OBC-DEEP-01`
Child node: `CH-DATA-MEASUREMENT-COV-01`
Target chapter: Data, measurement, and likelihood diagnostics
Target class: `chapter_package`

## Operation Summary

This operation upgrades the data chapter by converting the previously missing measurement-covariance
policy into a precise paper-sourced policy witness. It does not compute a production covariance
matrix, and it does not admit likelihood readiness.

## Source Witnesses

- Measurement-error statement:
  `docs/AIpostdoc/run_records/phase10a_postdoc_round_03/qe_bgs_pdftotext.txt:780-783`.
- Measurement equations and data construction:
  `docs/AIpostdoc/run_records/phase10a_postdoc_round_03/qe_bgs_pdftotext.txt:2126-2154`.
- YAML observables:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:146-157`.
- Final CSV:
  `docs/FullRealLifeCaseStudy/00_sources/BGS_est_data.csv`.

## Policy Admitted

The paper states a measurement-error policy for nonlinear filtering:

| Observable class | Policy witness | Status |
| --- | --- | --- |
| non-FFR observables | measurement-error variance is a small fraction of each series variance | `policy_witness_admitted` |
| Federal funds rate | same rule divided again by 100 | `policy_witness_admitted` |

This converts the earlier blocker from:

```text
no measurement covariance policy found
```

to:

```text
measurement-error policy found but numeric covariance matrix not materialized
```

## Remaining Likelihood Blockers

The policy witness still does not provide:

- the solved transition system;
- the ordered solved state vector;
- the observation matrix;
- actual sample variances computed over the exact estimation panel;
- missingness/drop-row policy;
- a reference likelihood/filter target.

Therefore likelihood readiness remains blocked.

## Hypothesis-World Consequences

| World | Decision |
| --- | --- |
| `DATA-MEASUREMENT-ERROR-POLICY-ABSENT` | rejected. |
| `DATA-MEASUREMENT-ERROR-POLICY-PAPER-SOURCED` | admitted. |
| `DATA-MEASUREMENT-COVARIANCE-NUMERIC-MATERIALIZED` | blocked pending panel variance computation and state-space contract. |
| `DATA-LIKELIHOOD-READY` | rejected for current evidence. |

## Tool-Design Requirement

`measurement_contract_builder` must now support a policy-to-matrix step:

```text
input: ordered observable panel, FFR identifier, variance_fraction, FFR_extra_scale
output: diagonal measurement covariance candidate, sample window, missingness policy, claim limit
```

Acceptance test: the tool should admit a paper-sourced measurement-error policy while still
rejecting likelihood readiness if the solved state-space and observation matrix are absent.

## Chapter Readiness Delta

Data readiness improves to:

```text
measurement_error_policy_admitted_numeric_covariance_blocked
```

This is thesis-useful because it changes a missing-policy blocker into an executable covariance
materialization task.
