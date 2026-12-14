# BGS D427 Phase 1 Reader Contract And Chapter Spine Subplan

Date: 2026-07-05 HKT

Master row / authorized frontier: D427 final submission document closure.

Status: execution

## Phase Objective

Repair the opening reader contract of the BGS committee report so a committee
reader understands the purpose, evidence ladder, current verdict, and chapter
spine before entering the technical derivations.

## Entry Conditions

| entry condition | source artifact / close record | required state | present? |
| --- | --- | --- | --- |
| D427 durable objective exists | `docs/plans/bgs_d427_final_submission_document_closure_plan_2026_07_05.md` | active document-closure block | yes |
| current report TeX exists | `docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/bgs_human_derivation_monograph_d176.tex` | editable report source | yes |
| current PDF exists | same directory, `bgs_human_derivation_monograph_d176.pdf` | prior compiled baseline | yes |

## Required Artifacts

| artifact | path | required before close? | role in next phase |
| --- | --- | --- | --- |
| phase subplan | this file | yes | records evidence contract |
| patched TeX introduction | report TeX | yes | gives the reader contract for all later chapters |
| rebuilt PDF | report PDF | yes | confirms reader-facing build |
| extracted PDF text | `bgs_human_derivation_monograph_d176_pdf_text.txt` | yes | verifies rendered wording |
| phase result | D427 phase-1 package directory | yes | handoff to phase 2 |

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the current report opening tell a committee reader what is being reconstructed, what evidence exists, what remains non-claim, and how to read the chapters? |
| baseline/comparator | Current Chapter 1 and D427 durable plan |
| primary criterion | Chapter 1 gains a committee-facing executive summary, claim ladder, chapter map, and nonclaim contract in human-readable prose |
| veto diagnostics | cryptic internal run IDs as primary explanation; project-governance prose in the report body; final full-BGS truth claim; exact-OBC claim; publication-grade posterior claim |
| explanatory diagnostics | rendered text contains the new reader contract; chapter spine matches the current report structure |
| not concluded | Phase 1 does not certify final submission readiness; it only repairs the opening reader contract |

## Required Checks / Tests / Reviews

| check | command or review target | pass condition | phase-blocking? |
| --- | --- | --- | --- |
| TeX build | `latexmk -pdf bgs_human_derivation_monograph_d176.tex` | PDF rebuild succeeds | yes |
| text extraction | `pdftotext` or equivalent | extracted text contains new reader-contract headings | yes |
| local common-sense read | inspect extracted Chapter 1 text | reader contract is understandable without original paper open | yes |

## Forbidden Claims / Actions

```text
NO_FINAL_FULL_BGS_TRUTH_CLAIM
NO_EXACT_OBC_VALIDATION_CLAIM
NO_STRUCTURAL_QE_CBL_EFFECT_SIZE_VALIDATION_CLAIM
NO_PUBLICATION_GRADE_POSTERIOR_CONVERGENCE_CLAIM
NO_APPENDIX_I_L_SAME_OBJECT_REPLICATION_CLAIM
NO_SOURCE_YAML_DATA_MODEL_EDITS
NO_GOVERNANCE_ARTIFACTS_IN_REPORT_BODY
```

## Next-Phase Handoff Contract

Phase 2 should repair the most cryptic downstream sections after Chapter 1:
the BGS delta / Appendix I-L route material and the final synthesis chapter.

| next-phase entry condition | produced by this phase? | artifact path | verifier/check |
| --- | --- | --- | --- |
| reader contract patched and rendered | yes | report PDF/text | text contains executive summary and claim ladder |
| chapter spine known | yes | phase result | chapter map included |
| remaining confusing sections named | yes | phase result | handoff list present |

## Stop Conditions

```text
human_direction_required
permission_blocker
pdf_build_blocker
evidence_contract_invalidated
no_safe_next_frontier
```

Phase 1 is not a project stop. If it closes successfully, continue to the
next D427 subplan unless a true blocker appears.
