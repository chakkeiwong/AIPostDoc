# V32 Phase Result

Date: 2026-07-09

Plan:

```text
docs/plans/bgs_process_history_v32_deep_rewrite_subplan_2026_07_09.md
```

## Result

```text
V32_LONGFORM_RECOVERY_DOCUMENT_PRODUCED_WITH_FINAL_MEMOIR_GAPS
```

This phase produced a real rendered document rather than stopping at a plan or
control artifact. V32 uses the longform V29 source as the body baseline, adds
the post-V29 target-class correction, adds a new V29--V32 recovery chapter,
and rebuilds the PDF.

## Artifacts Produced

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v32.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v32.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v32_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v32_anti_regression_gate_result.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v32_rendered_readback_review.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v32_phase_result.md
```

## Command Checks

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error bgs_replication_bumpy_ride_monograph_v32.tex
pdftotext bgs_replication_bumpy_ride_monograph_v32.pdf bgs_replication_bumpy_ride_monograph_v32_pdf_text.txt
pdfinfo bgs_replication_bumpy_ride_monograph_v32.pdf
wc -w bgs_replication_bumpy_ride_monograph_v29_pdf_text.txt bgs_replication_bumpy_ride_monograph_v31_pdf_text.txt bgs_replication_bumpy_ride_monograph_v32_pdf_text.txt bgs_replication_bumpy_ride_monograph_v32.tex
rg -n "V29|V30|V31|V32|D447|pydsge|Dynare|Appendix I|OBC|invalid stop|anti-shrink|anti-ledger" bgs_replication_bumpy_ride_monograph_v32_pdf_text.txt
```

Observed:

```text
V32 PDF pages: 94
V32 extracted PDF-text words: 26186
V29 extracted PDF-text words: 24155
V31 extracted PDF-text words: 10310
```

## Objective Delta

V32 closes the immediate "no substantial document" and "V31 shrank the book"
failures. It explicitly documents:

- V29 was useful but failed the final target class;
- V30/V31 repaired the control scaffold but regressed in longform substance;
- the correct recovery is to merge the strongest body with the strongest gate;
- the future tool needs anti-shrink, anti-ledger, latest-version-bias, and
  final-response validators.

## Remaining Gaps

```text
final_memoir_acceptance: not achieved
100_200_page_standard: not achieved
full_37k_corpus_absorption: not claimed
V32_chapter_traceability_refresh: completed in v33 evidence-substrate repair
V32_design_traceability_refresh: completed in v33 evidence-substrate repair
seed_dossier_expansion_to_1_3_pages: partial; deep-dossier merge map and dossier merge sections completed in v33 evidence-substrate repair
layout_polish_for_long_code_strings: pending
implemented_validator_examples: pending
```

## Invalid-Stop Status

Stopping is legitimate only as a V32 phase close and user readout. It is not
overall goal completion if the endpoint remains final 100--200 page memoir.
Safe next nodes remain and are listed above.

## Nonclaims

No product readiness, universal paper replication, final BGS truth, committee
acceptance, runtime execution, public retrieval, or final memoir acceptance is
claimed.
