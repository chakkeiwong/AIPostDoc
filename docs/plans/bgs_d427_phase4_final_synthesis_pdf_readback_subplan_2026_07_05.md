# BGS D427 Phase 4 Final Synthesis PDF Readback Subplan

Date: 2026-07-05 HKT

Master row / authorized frontier: D427 final submission document closure.

Status: draft

## Phase Objective

Polish the final synthesis chapter, committee submission gate, and final PDF
readback so the report ends with a clear verdict, a clear blocker summary,
and a human-readable nonclaim statement.

## Entry Conditions

| entry condition | source artifact / close record | required state | present? |
| --- | --- | --- | --- |
| D427 phase 3 result | phase 3 package | pass | future |
| current report TeX | report TeX | editable | yes |
| current PDF/text baseline | report snapshot directory | pass | yes |

## Required Artifacts

| artifact | path | required before close? | role in next phase |
| --- | --- | --- | --- |
| patched final synthesis chapter | report TeX | yes | committee-facing closeout |
| patched committee submission gate | report TeX | yes | final claim boundary |
| rebuilt PDF and extracted text | report snapshot directory | yes | rendered verification |
| phase result / close record | D427 package directory | yes | terminal handoff |

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the final chapter say exactly what is concluded, what is blocked, and what would upgrade the evidence, in language a committee member can read without the source paper open? |
| baseline/comparator | current consolidated paper/code/replication issue chapter and committee gate text |
| primary criterion | the final chapter is readable, explicit about nonclaims, and consistent with the chapter-by-chapter evidence already assembled |
| veto diagnostics | final-full-BGS truth claims; exact-OBC claims; publication-grade posterior claims; appendix same-object claims; residual internal shorthand that a committee reader cannot parse |
| explanatory diagnostics | PDF/text extraction confirms the final verdict and blocker summary are visible and readable |
| not concluded | Phase 4 does not certify scientific truth beyond the declared evidence gates |

## Required Checks / Tests / Reviews

| check | command or review target | pass condition | phase-blocking? |
| --- | --- | --- | --- |
| TeX build | `latexmk -pdf bgs_human_derivation_monograph_d176.tex` | PDF rebuild succeeds | yes |
| text extraction | `pdftotext` | final synthesis and committee gate are visible in rendered text | yes |
| local common-sense read | final chapter excerpt | a human can summarize the verdict and the remaining blockers | yes |

## Forbidden Claims / Actions

```text
NO_FINAL_FULL_BGS_TRUTH_CLAIM
NO_EXACT_OBC_VALIDATION_CLAIM
NO_PUBLICATION_GRADE_POSTERIOR_CONVERGENCE_CLAIM
NO_APPENDIX_I_L_SAME_OBJECT_REPLICATION_CLAIM
NO_SOURCE_YAML_DATA_MODEL_EDITS
NO_GOVERNANCE_ARTIFACTS_IN_REPORT_BODY
```

## Stop Conditions

```text
human_direction_required
permission_blocker
pdf_build_blocker
evidence_contract_invalidated
no_safe_next_frontier
```

Phase 4 is the natural D427 close path once the implementation/evidence
chapter repair is stable.
