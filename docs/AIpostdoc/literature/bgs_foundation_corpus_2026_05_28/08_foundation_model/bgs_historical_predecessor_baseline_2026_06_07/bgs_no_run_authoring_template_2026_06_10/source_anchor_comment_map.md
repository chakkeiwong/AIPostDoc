# Source Anchor Comment Map

Date: 2026-06-10

Artifact class:

```text
no_run_source_anchor_comment_map
```

Source anchor sidecar:

```text
../bgs_candidate_variant_dossier_2026_06_10/source_anchor_map.md
```

## Core Comment Anchors

| anchor_id | required comment use | non-claim |
| --- | --- | --- |
| `ROW-PLAN-V1` | every template block cites the NRP row backbone | row plan is not model authoring |
| `PROTOCOL-R2` | every template block cites candidate ID and no-run protocol | protocol is not correctness certification |
| `VAR-MATRIX` | every template block cites the first three dossier worlds | matrix is not a singleton choice |
| `QUARANTINE` | every template block cites branch-collapse rejection | quarantine is not branch truth |
| `SPINE-V1` | every template block cites branch-preserving context | spine is not executable readiness |

## Node Comment Anchors

| node anchor | required comment use | required warning |
| --- | --- | --- |
| `BGS-NODE-L64-C75-SIGN` | all three variants cite for line-64 branch metadata | C.75/YAML/page-layout evidence does not certify sign truth |
| `BGS-NODE-L68-C77-ASSET-BASE` | all three variants cite for selected `L68-A` and retained `L68-B` | source-favored branch is planning convention only |
| `BGS-NODE-EQ8-CAPITAL-LAW` | all three variants cite for selected `EQ8-A` and retained `EQ8-B` | BGS YAML factor is not runtime validation |

## Guard Comment Anchors

| guard anchor | required comment use | required warning |
| --- | --- | --- |
| `CBL_EXECUTABLE_CONVENTION_FLAG` | retained in every variant block | liquidity scaling/parser convention unresolved |
| `OBC_ZLB_NO_RUN_GUARD` | retained in every variant block | constrained-rate method/runtime unresolved |
| `QE_OBSERVABLE_MEASUREMENT_FLAG` | retained in every variant block | QE/observables remain measurement-only |

## Variant Anchor Coverage

| variant | required anchors |
| --- | --- |
| `VAR-BASE-C` | `ROW-PLAN-V1`; `PROTOCOL-R2`; `VAR-MATRIX`; `QUARANTINE`; `SPINE-V1`; `BGS-NODE-L64-C75-SIGN`; `BGS-NODE-L68-C77-ASSET-BASE`; `BGS-NODE-EQ8-CAPITAL-LAW`; guard anchors |
| `VAR-L64A` | `ROW-PLAN-V1`; `PROTOCOL-R2`; `VAR-MATRIX`; `QUARANTINE`; `SPINE-V1`; `BGS-NODE-L64-C75-SIGN`; `BGS-NODE-L68-C77-ASSET-BASE`; `BGS-NODE-EQ8-CAPITAL-LAW`; guard anchors |
| `VAR-L64B` | `ROW-PLAN-V1`; `PROTOCOL-R2`; `VAR-MATRIX`; `QUARANTINE`; `SPINE-V1`; `BGS-NODE-L64-C75-SIGN`; `BGS-NODE-L68-C77-ASSET-BASE`; `BGS-NODE-EQ8-CAPITAL-LAW`; guard anchors |

## Source-Anchor Non-Claims

```text
SOURCE_ANCHORS_ARE_NOT_MODEL_CERTIFICATION
YAML_WITNESSES_ARE_NOT_SOURCE_ORACLES
PDF_LAYOUT_EVIDENCE_DOES_NOT_CERTIFY_C75_SIGN
PFEIFER_SW_CODE_IS_A_COMPARATOR_NOT_A_BGS_ORACLE
SOURCE_ANCHOR_COMMENTS_ARE_NOT_RUNTIME_EVIDENCE
```
