# V28 Objective-Delta Audit

Date: 2026-07-08

Baseline:

```text
V27 after Phase 66 failure-regression audit
```

Current artifact:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v28.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v28.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v28_pdf_text.txt
```

## Verdict

```text
PASS_READER_FACING_LONGFORM_DELTA_WITH_FINAL_MEMOIR_LIMIT
```

V28 is not a metadata-only rebuild and not a shrink-to-safety repair. It adds
body prose to named V27 reader gaps while preserving the Phase 66
anti-regression boundary.

## Size Delta

```text
V27 PDF: 74 pages, 17,423 words
V28 PDF: 83 pages, 21,700 words
Delta: +9 pages, +4,277 words
```

Size is explanatory evidence only. The pass rests on the chapter-level reader
delta below.

## Reader-Facing Body Delta

| Zone | V28 addition | Reader gap narrowed |
| --- | --- | --- |
| Prologue | Added "What changed after V27" and V28 boundary. | Explains why Phase 66 did not finish the longform memoir. |
| Scientific object | Added DSGE/QE structural background and an object-mismatch parable. | Helps readers understand why BGS was not a simple run-the-code target. |
| Executable witnesses | Added pydsge/Dynare witness roles, four-layer bridge, and matching claim classes. | Explains what the same-surface bridge meant and did not mean. |
| OBC boundary | Added lower-bound inequality explanation, claim ladder, and toy model. | Makes accepted approximation versus exact validation understandable. |
| Appendix I--L | Added four lane-specific sections for I, J, K, and L. | Replaces cryptic appendix labels with scientific targets and best-reconstruction boundaries. |
| D447 verdict | Added restricted-positive-claim explanation. | Shows why a bounded verdict is scientific progress, not just caution. |
| Stop-control bridge | Added meeting-time/prompt-limit explanation and invalid-stop packet logic. | Connects agent behavior to controller requirements in ordinary prose. |

## Anti-Regression Check

```text
too_small_document_regression: not triggered; V28 expands named reader gaps
artifact_list_regression: not triggered; additions are explanatory prose, not path tables
pdf_build_as_progress: not triggered; body delta and readback are recorded
final_completion_overclaim: not triggered; V28 remains a checkpoint
```

## Rendered Evidence

The PDF text contains the new reader-facing anchors:

```text
What changed after V27
A small parable of object mismatch
What matching would have meant, and what it did mean
A toy lower-bound picture
Appendix I as an endogenous-QE reconstruction
Appendix J as a sample-window object
Appendix K as posterior-geometry evidence
Appendix L as a borrower-household extension
Why a restricted positive claim is still progress
Why the prompt alone was not enough
```

## Limits

V28 is still not the final 100--200 page memoir. It also does not implement
the future validators described in the report. It is a substantive
reader-facing expansion checkpoint.
