# Canonical Model Study-Copy Template

Target class:

```text
canonical_model_study_copy_review
```

Authority status: learner substrate only. This artifact may unlock derivation-based baseline
modeling when accepted, but it does not certify foundation readiness, thesis progress, executable
readiness, final exposition quality, or AI-PostDoc product capability.

Top-level verdict:

```text
PASS | BLOCK
```

## Metadata

| field | value |
| --- | --- |
| project_or_lane |  |
| corpus_path |  |
| primary_foundation_id |  |
| primary_source_id |  |
| primary_code_source_id_or_certificate |  |
| selected source/model |  |
| date |  |
| reviewer |  |

## Required Study-Copy Files

| required artifact | path | verdict | evidence |
| --- | --- | --- | --- |
| canonical equation sequence | `canonical_equation_sequence.md` |  |  |
| canonical notation map | `canonical_notation_map.md` |  |  |
| annotated source equations | `annotated_source_equations.md` |  |  |
| typo and inconsistency log | `typo_and_inconsistency_log.md` |  |  |
| canonical-to-code alignment or certificate | `canonical_to_code_alignment.md` or `precise_no_code_no_run_certificate.md` |  |  |
| learner reconstruction notes | `learner_reconstruction_notes.md` |  |  |

## Canonical Equation Sequence Rows

| sequence_id | source_id | source_location | source_equation_label_or_number | canonical_order | copied_equation_or_structure | kept_notation_verdict | deviation_reason_if_any | downstream_role |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Valid `kept_notation_verdict` values:

```text
BORROWED_CANONICAL_NOTATION
BORROWED_WITH_EXPLICIT_BRIDGE
DEVIATED_WITH_ROW_LEVEL_REASON
BLOCK_DEVIATED_WITHOUT_REASON
```

## Annotated Source Equation Rows

| annotation_id | sequence_id | primitives_or_assumptions | timing_note | state_control_or_shock_roles | compressed_derivation_expansion | appendix_dependency | reader_confusion_addressed | sufficient_for_derivation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Valid `sufficient_for_derivation` values:

```text
READY_FOR_BASELINE_DERIVATION
BLOCK_NEEDS_MORE_ANNOTATION
BLOCK_SOURCE_LOCATION_UNCLEAR
BLOCK_APPENDIX_NOT_INSPECTED
```

## Typo And Inconsistency Rows

| issue_id | source_id | source_location | suspected_issue | code_or_text_witness | correction_hypothesis | adopted_downstream | uncertainty_note |
| --- | --- | --- | --- | --- | --- | --- | --- |

## Code / No-Run Comparison Rows

| code_alignment_id | sequence_id | code_source_id_or_certificate | code_file_or_block | match_status | mismatch_or_no_code_reason | downstream_action |
| --- | --- | --- | --- | --- | --- | --- |

Valid `match_status` values:

```text
MATCHES_CANONICAL_SEQUENCE
MATCHES_WITH_NOTATION_TRANSLATION
MISMATCH_LOGGED
NO_CODE_RELEVANT_WITH_CERTIFICATE
BLOCK_CODE_COMPARISON_MISSING
```

## Final Gate Checks

| check_id | check | verdict | evidence |
| --- | --- | --- | --- |
| CSC01 | selected primary benchmark has one canonical equation sequence |  |  |
| CSC02 | canonical notation is borrowed by default or deviations have row-level reasons |  |  |
| CSC03 | copied equations/structures have exact source locations |  |  |
| CSC04 | annotations explain timing, assumptions, equation roles, and compressed derivations |  |  |
| CSC05 | relevant appendices are inspected or blocked with reasons |  |  |
| CSC06 | suspected typos and inconsistencies are logged separately from adopted corrections |  |  |
| CSC07 | `.mod`/code structure is compared when relevant, or precise certificate exists |  |  |
| CSC08 | study-copy is not final reader-facing prose |  |  |
| CSC09 | final prose may borrow equations/notation/order with attribution but not source prose verbatim |  |  |
| CSC10 | derivation-based baseline modeling remains required after this gate |  |  |

## Blocking Labels

Use every applicable label:

```text
canonical_model_study_copy_missing
reinvented_foundation_without_canonical_reconstruction
canonical_notation_not_borrowed_without_reason
source_equation_sequence_not_followed_without_reason
canonical_equations_copied_without_annotations
typo_inconsistency_log_missing
canonical_to_code_alignment_missing
study_copy_substituted_for_final_exposition
final_prose_copies_source_verbatim
```

## Non-Claims

Passing this template certifies only that the selected canonical benchmark has been reconstructed
as learner substrate for the next derivation step. It does not certify final foundation quality,
thesis progress, executable runtime validity, posterior validity, or reusable AI-PostDoc product
capability.
