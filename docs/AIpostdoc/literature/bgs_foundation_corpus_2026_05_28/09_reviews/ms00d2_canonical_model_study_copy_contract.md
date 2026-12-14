# MS00D2 Canonical Model Study-Copy Contract

Target class:

```text
canonical_model_study_copy_review
```

Top-level verdict:

```text
PASS
```

Date: 2026-06-03

## Metadata

| field | value |
| --- | --- |
| project_or_lane | BGS AI-PostDoc foundation benchmark |
| corpus_path | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/` |
| primary_foundation_id | `PF-BGS-001` |
| primary_source_id | `SRC-BGS-001` / `GK2013_IJCB_QE123` |
| primary_code_source_id_or_certificate | `NO_DIRECT_GK2013_CODE_LOCAL_BGS_STATIC_ALIGNMENT_ONLY_MS00D2_2026_06_03` |
| selected source/model | Gertler and Karadi (2013), two-asset LSAP model with constrained banks and household arbitrage limits |
| date | 2026-06-03 |
| reviewer | local Codex before Claude review |

## Required Study-Copy Files

| required artifact | path | verdict | evidence |
| --- | --- | --- | --- |
| canonical equation sequence | `08_foundation_model/canonical_study_copy/canonical_equation_sequence.md` | `PASS` | Follows GK2013 eqs. (1)-(25), (29)-(45), then BGS/code boundary. |
| canonical notation map | `08_foundation_model/canonical_study_copy/canonical_notation_map.md` | `PASS` | Borrowed GK2013 notation by default with ambiguity controls. |
| annotated source equations | `08_foundation_model/canonical_study_copy/annotated_source_equations.md` | `PASS` | Covers assumptions, timing, roles, compressed derivations, and reader confusions. |
| typo and inconsistency log | `08_foundation_model/canonical_study_copy/typo_and_inconsistency_log.md` | `PASS` | Logs LSAP share ambiguity, extraction artifacts, net-worth formatting, and direct-code absence. |
| canonical-to-code alignment or certificate | `08_foundation_model/canonical_study_copy/canonical_to_code_alignment.md` | `PASS` | Provides static BGS alignment plus no-direct-GK-code/no-run certificate. |
| learner reconstruction notes | `08_foundation_model/canonical_study_copy/learner_reconstruction_notes.md` | `PASS` | Names how Chapter 1 should become the polished annotated reconstruction. |

## Final Gate Checks

| check_id | check | verdict | evidence |
| --- | --- | --- | --- |
| CSC01 | selected primary benchmark has one canonical equation sequence | `PASS` | `canonical_equation_sequence.md` has one GK2013-controlled sequence. |
| CSC02 | canonical notation is borrowed by default or deviations have row-level reasons | `PASS` | `canonical_notation_map.md`; `BORROWED_CANONICAL_NOTATION` default. |
| CSC03 | copied equations/structures have exact source locations | `PASS` | sequence rows cite GK2013 equation numbers and text-extract lines. |
| CSC04 | annotations explain timing, assumptions, equation roles, and compressed derivations | `PASS` | `annotated_source_equations.md` rows `ANN-GK2013-001` through `ANN-GK2013-018`. |
| CSC05 | relevant appendices are inspected or blocked with reasons | `PASS_WITH_SCOPE_NOTE` | GK2013 source text and accepted PI notes inspected; BGS Appendix C enters only as extension witness. No direct GK appendix code/source is locally present. |
| CSC06 | suspected typos and inconsistencies are logged separately from adopted corrections | `PASS` | `typo_and_inconsistency_log.md`. |
| CSC07 | `.mod`/code structure is compared when relevant, or precise certificate exists | `PASS` | `canonical_to_code_alignment.md` certificate and static BGS rows. |
| CSC08 | study-copy is not final reader-facing prose | `PASS` | Authority boundary in every artifact. |
| CSC09 | final prose may borrow equations/notation/order with attribution but not source prose verbatim | `PASS` | `learner_reconstruction_notes.md` copy policy. |
| CSC10 | derivation-based baseline modeling remains required after this gate | `PASS` | This gate unlocks Chapter 1/MS08 repair and does not replace MS00E/MS07/MS08 review. |

## Local Skeptical Audit

| loophole | local verdict | blocker now present |
| --- | --- | --- |
| Treat paper titles or source registry as study-copy | `BLOCKED` | Artifacts follow equations, notation, and annotations. |
| Treat equation anchors as reading | `BLOCKED` | Annotation rows explain timing, assumptions, roles, and hard points. |
| Use source registry as substitute for learner reconstruction | `BLOCKED` | `learner_reconstruction_notes.md` and canonical sequence specify how to write Chapter 1. |
| Produce equations by padding | `BLOCKED_FOR_THIS_STEP` | MS00D2 claims no new equation count and does not add derivation units. |
| Avoid appendices/source hard parts | `PARTIALLY_BLOCKED_WITH_SCOPE_NOTE` | BGS Appendix C and local source notes are incorporated as extension witness; direct GK code is absent and certified. |
| Skip executable/code alignment | `BLOCKED` | `canonical_to_code_alignment.md` exists and denies executable overclaiming. |
| Claim thesis progress from study-copy | `BLOCKED` | Non-claims deny Chapter 1/Snapshot/thesis progress. |
| Pass because Claude reviews a narrow target | `BLOCKED_LOCALLY` | Review target asks whether artifacts support Chapter 1 annotated reconstruction, not file presence alone. |

## Blocking Labels

No active blocking label is asserted locally:

```text
canonical_model_study_copy_missing: not_observed
reinvented_foundation_without_canonical_reconstruction: not_observed
canonical_notation_not_borrowed_without_reason: not_observed
source_equation_sequence_not_followed_without_reason: not_observed
canonical_equations_copied_without_annotations: not_observed
typo_inconsistency_log_missing: not_observed
canonical_to_code_alignment_missing: not_observed
study_copy_substituted_for_final_exposition: blocked_by_non_claims
final_prose_copies_source_verbatim: blocked_by_copy_policy
```

## MS00D2 Local Verdict

```text
MS00D2_CANONICAL_MODEL_STUDY_COPY_READY_FOR_CLAUDE_REVIEW
```

Acceptance may unlock:

```text
MS08_CHAPTER1_POLISHED_ANNOTATED_GK2013_RECONSTRUCTION
```

It may not certify:

```text
Chapter_1_accepted
thesis_progress
Snapshot_08_authorized
executable_validation_passed
product_capability_acceptance
```
