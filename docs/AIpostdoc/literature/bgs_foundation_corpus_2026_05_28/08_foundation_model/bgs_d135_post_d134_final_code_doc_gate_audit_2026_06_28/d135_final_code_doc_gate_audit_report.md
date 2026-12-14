# D135 Final Code/Doc Gate Audit Report

Date: 2026-06-28

## Verdict

```text
D135_FINAL_CODE_DOC_GATE_PASS_WITH_LIMITED_B16_ENDPOINT
```

## Gate Summary

| gate | status |
| --- | --- |
| limited B16 code/runtime gate | `True` |
| limited B16 document gate | `True` |
| limited endpoint pass | `True` |
| D132 verdict | `D132_B16_LONG_REPLICATES_SUPPORT_REPORT_CANDIDATE_WITH_LIMITS` |
| D134 verdict | `D134_REFRESHED_FINAL_B16_REPORT_VALIDATED_WITH_LIMITS` |

## Artifact Validation

| gate    | role                                | exists | claim                             |
| ------- | ----------------------------------- | ------ | --------------------------------- |
| code    | leading restricted Dynare candidate | True   | fallback Dynare model file        |
| code    | restricted pydsge YAML              | True   | restricted pydsge surface         |
| code    | B16 pydsge YAML                     | True   | B16 input surface used by D132    |
| code    | B16 data CSV                        | True   | B16 data input                    |
| code    | B16 mode MAT                        | True   | B16 setup mode input              |
| runtime | D132 result JSON                    | True   | B16 two-replicate gate            |
| runtime | D132 B16 HDF seed 13221             | True   | first long replicate backend      |
| runtime | D132 B16 HDF seed 13222             | True   | second long replicate backend     |
| runtime | D125 restricted comparator          | True   | fallback restricted comparator    |
| blocker | D131 CBL node table                 | True   | active CBL blocker evidence       |
| blocker | D131 full54 row disposition         | True   | full-surface blocker evidence     |
| doc     | D134 Markdown report                | True   | reader-facing final report source |
| doc     | D134 TeX report                     | True   | compiled report source            |
| doc     | D134 PDF report                     | True   | reader-facing final PDF           |
| doc     | D134 PDF text                       | True   | readability/text extraction       |
| doc     | D134 validation JSON                | True   | document validation               |

## Remaining Stronger-Claim Blockers

The limited endpoint passing does not remove these blockers:

```text
active_lamb_cbl_repair
full_section5_full54_truth
posterior_convergence_or_moments
shock_extraction
counterfactual_readiness
qe_cbl_headline_replication
unique_bgs_truth
```

## Nonclaims

```text
No active lamb_cbl repair.
No full Section 5 BGS truth.
No full 54-parameter BGS truth.
No posterior convergence.
No posterior moment or economic interpretation claim.
No shock extraction.
No counterfactual readiness.
No QE/CBL headline replication.
No unique BGS truth.
No source YAML/data/model edit.
```
