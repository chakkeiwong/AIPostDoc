# JPI-BGS PATH-A Line-64 Layout Reinspection Record

Date: 2026-06-08

Bundled unit:

```text
PATH_A_SOURCE_LINE64_LAYOUT_REINSPECTION
```

## Linked Substeps Completed

| substep | artifact/evidence | status |
| --- | --- | --- |
| inspect local PDF and text extracts | `bgs_qe_primary.pdf`; `bgs_qe_primary_pdftotext.txt` | complete |
| compare C.75 with adjacent C.24/C.34/C.37/C.76 rows | `line64_c75_pdf_layout_reinspection_2026_06_08.md` | complete |
| compare source layout with local YAML line 64 and line 66 | `bgs_rnk_exo.yaml` | complete |
| preserve rendered-page evidence | `bgs_c75_page_layout_evidence-057.png` | complete |
| patch live planning surfaces | no-run plan, readiness gate, row table, workplan, README, top-level plan | complete |

## Result

```text
LINE64_CLEAN_CERTIFICATION_FAILED
LINE64_TWO_BRANCH_QUARANTINE_REQUIRED
```

The PDF layout did not resolve line 64 in favor of the YAML row. It confirmed that C.75 visibly
prints a positive lagged deposit-rate term, while local YAML and the household-Euler reconstruction
use a negative lagged term. This is a sharper blocker than the previous "layout hazardous" label.

## Consequence

A future no-run model-file plan must carry:

```text
L64-A_CODE_EULER_NEGATIVE_RD_LAG
L64-B_PRINTED_C75_POSITIVE_RD_LAG
L64-C_C75_IDENTITY_TIMING_HAZARD
```

No future model file should silently choose either branch without a separate author-code,
source-erratum, derivation-review, or runtime-validation plan.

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
```
