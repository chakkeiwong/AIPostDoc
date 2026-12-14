# Literature Foundation Step 0 Review Template

Target class:

```text
ai_postdoc_literature_foundation_step0_plan_review
ai_postdoc_literature_foundation_step0_execution_review
literature_foundation_corpus_gate_review
PI_style_technical_reading_notes_review
canonical_model_study_copy_review
derivation_based_baseline_model_review
equation_derivation_unit_anti_padding_review
```

Top-level verdict:

```text
ACCEPT | REJECT
```

## Required Gate Checks

| check_id | required check | verdict | evidence |
| --- | --- | --- | --- |
| LF00 | source registry is downstream, not first scholarly step |  |  |
| LF01 | durable corpus directory exists or is required before downstream work |  |  |
| LF02 | manifest rows have local source/stable access/hash status |  |  |
| LF03 | bounded citation closure exists with row-level skip/blocker reasons |  |  |
| LF04 | PI-style reading notes inspect technical model content and appendices |  |  |
| LF05 | source registry cannot substitute for reading notes |  |  |
| LF06 | exactly one primary benchmark model is selected before synthesis |  |  |
| LF07 | canonical study-copy reconstructs selected primary notation and equation order before derivation |  |  |
| LF08 | annotated source equations explain timing, assumptions, compressed derivations, and appendix dependencies |  |  |
| LF09 | typo/inconsistency log and code/no-run comparison exist when relevant |  |  |
| LF10 | study-copy is not used as final prose and source prose is not copied verbatim into final exposition |  |  |
| LF11 | baseline model is derivation-based before project extensions |  |  |
| LF12 | 100-200 unit target has anti-padding metadata and necessity checks |  |  |
| LF13 | executable/code alignment or precise no-run certificate is required |  |  |
| LF14 | review acceptance does not certify thesis or product progress |  |  |

## Required Failure Labels

Use every applicable label:

```text
paper_repository_missing
citation_closure_missing
paper_reading_not_technical
literature_control_without_literature_review
equation_count_padding_without_derivation_value
foundation_model_not_derived
source_registry_substituted_for_literature_review
benchmark_model_too_thin_for_downstream_work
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

Acceptance under this template certifies only the named gate. It does not certify final thesis
quality, executable implementation readiness, posterior validity, or reusable AI-PostDoc product
capability.
