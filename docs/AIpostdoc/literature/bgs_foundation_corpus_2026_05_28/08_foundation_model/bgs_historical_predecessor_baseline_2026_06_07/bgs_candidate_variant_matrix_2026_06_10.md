# BGS Candidate Variant Matrix

Date: 2026-06-10

Protocol:

```text
bgs_no_run_candidate_authoring_protocol_2026_06_10.md
```

## Purpose

This matrix names the finite no-run candidate worlds that would be most useful if candidate
authoring is later authorized. It is not a model file and does not choose a singleton BGS model.

## Variant Matrix

| variant_id | candidate name | line-64 branch | line-68 branch | EQ8 branch | purpose | status |
| --- | --- | --- | --- | --- | --- | --- |
| `VAR-BASE-C` | `BGS-NR-CAND-20260610-L64C-L68A-EQ8A-CBLFLAG-OBCGUARD-QEFLAG` | `L64-C_C75_IDENTITY_TIMING_HAZARD` | `L68-A_BANK_HELD_KB_BB` | `EQ8-A_BGS_SOURCE_YAML_FACTOR` | safest branch-preserving planning world; line 64 unresolved placeholder, source-favored line 68/EQ8 | `RECOMMENDED_FIRST_DOSSIER_WORLD_NO_RUN` |
| `VAR-L64A` | `BGS-NR-CAND-20260610-L64A-L68A-EQ8A-CBLFLAG-OBCGUARD-QEFLAG` | `L64-A_CODE_EULER_NEGATIVE_RD_LAG` | `L68-A_BANK_HELD_KB_BB` | `EQ8-A_BGS_SOURCE_YAML_FACTOR` | leading YAML/Euler line-64 hypothesis with source-favored line 68/EQ8 | `LEADING_HYPOTHESIS_WORLD_NO_RUN` |
| `VAR-L64B` | `BGS-NR-CAND-20260610-L64B-L68A-EQ8A-CBLFLAG-OBCGUARD-QEFLAG` | `L64-B_PRINTED_C75_POSITIVE_RD_LAG` | `L68-A_BANK_HELD_KB_BB` | `EQ8-A_BGS_SOURCE_YAML_FACTOR` | printed-positive C.75 stress world | `SOURCE_HAZARD_STRESS_WORLD_NO_RUN` |
| `VAR-YAML` | `BGS-NR-CAND-20260610-L64A-L68B-EQ8A-CBLFLAG-OBCGUARD-QEFLAG` | `L64-A_CODE_EULER_NEGATIVE_RD_LAG` | `L68-B_YAML_TOTAL_K_B` | `EQ8-A_BGS_SOURCE_YAML_FACTOR` | local YAML-comparator world for line 68 while retaining BGS EQ8 factor | `YAML_COMPARATOR_WORLD_NO_RUN` |
| `VAR-SWCODE` | `BGS-NR-CAND-20260610-L64A-L68A-EQ8B-CBLFLAG-OBCGUARD-QEFLAG` | `L64-A_CODE_EULER_NEGATIVE_RD_LAG` | `L68-A_BANK_HELD_KB_BB` | `EQ8-B_SW_PFEIFER_NO_FACTOR` | SW executable-comparator stress world for capital law | `EXECUTABLE_COMPARATOR_WORLD_NO_RUN` |

## Dossier Recommendation

If the next frontier is a no-run candidate dossier, start with exactly three worlds:

```text
VAR-BASE-C
VAR-L64A
VAR-L64B
```

Reason:

These isolate the line-64 uncertainty while holding line 68 and EQ8 at source-favored values. The
YAML and SW-code comparator worlds are retained, but they should not be first unless the dossier
goal is comparator stress testing.

## Required Sidecars For Any Variant

| sidecar | required content |
| --- | --- |
| `row_coverage.md` | every `NRP-*` row included/excluded and why |
| `branch_vector.md` | branch ID meanings and non-selected comparator branches |
| `source_anchor_map.md` | source/card paths for non-baseline rows |
| `non_claims.md` | no singleton/model/runtime/YAML/empirical/thesis/product/implementation/funding claims |
| `review_record.md` | no-run review only |

## Non-Claims

```text
NO_SINGLETON_BGS_MODEL
NO_CORRECTED_BGS_MODEL
NO_EXECUTABLE_BGS_MOD
NO_DYNARE_RUNTIME_VALIDATION
NO_PYDSGE_RUNTIME_VALIDATION
NO_EMPIRICAL_REPLICATION
NO_THESIS_PROGRESS_OR_FINAL_PDF_CLAIM
NO_YAML_EDIT_AUTHORIZED
NO_PRODUCT_CAPABILITY_CLAIM
NO_IMPLEMENTATION_READINESS_CLAIM
NO_FUNDING_PANEL_READINESS_CLAIM
```
