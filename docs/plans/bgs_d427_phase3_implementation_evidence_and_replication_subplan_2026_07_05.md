# BGS D427 Phase 3 Implementation Evidence And Replication Subplan

Date: 2026-07-05 HKT

Master row / authorized frontier: D427 final submission document closure.

Status: execution

## Phase Objective

Rewrite the pydsge-bug chapter, the Dynare/YAML/MOD implementation guide,
and the numerical evidence / replication chapter so a fresh student can
follow the code path, the bug path, and the evidence path without reading the
internal run logs first.

## Entry Conditions

| entry condition | source artifact / close record | required state | present? |
| --- | --- | --- | --- |
| D427 phase 1 reader contract | `d427_phase1_reader_contract_result.md` | pass | yes |
| D427 phase 2 appendix routes | `bgs_d427_phase2_appendix_routes_and_final_verdict_subplan_2026_07_05.md` | drafted / available | yes |
| current report TeX | `docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/bgs_human_derivation_monograph_d176.tex` | editable | yes |
| current PDF/text baseline | same snapshot directory | pass | yes |

## Required Artifacts

| artifact | path | required before close? | role in next phase |
| --- | --- | --- | --- |
| patched implementation chapter(s) | report TeX | yes | human-readable code/path explanation |
| patched numerical evidence / replication chapter | report TeX | yes | committee-facing evidence narration |
| rebuilt PDF and extracted text | report snapshot directory | yes | rendered verification |
| phase result | D427 package directory | yes | handoff to phase 4 |

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the implementation and evidence chapters be rewritten so the reader sees the mathematical meaning of the code, the code meaning of the bugs, and the limits of the current evidence? |
| baseline/comparator | current pydsge bugs, Dynare implementation, numerical evidence, and replication chapters |
| primary criterion | each chapter contains a reader map, named blockers, code/equation linkage, and explicit nonclaims in human language |
| veto diagnostics | internal run IDs as the main explanation; code-path narration without mathematical meaning; claiming full replication, exact OBC validation, or publication-grade convergence; prose that still requires the paper open for basic reading |
| explanatory diagnostics | extracted text shows the chapter rewrites, and a fresh-student common-sense read can summarize each chapter's role |
| not concluded | Phase 3 does not certify final committee submission or final full-BGS truth |

## Required Checks / Tests / Reviews

| check | command or review target | pass condition | phase-blocking? |
| --- | --- | --- | --- |
| TeX build | `latexmk -pdf bgs_human_derivation_monograph_d176.tex` | PDF rebuild succeeds | yes |
| text extraction | `pdftotext` | extracted text shows the rewritten chapter headings and reader maps | yes |
| local common-sense read | implementation and evidence excerpts | the text is understandable without the source paper open | yes |

## Forbidden Claims / Actions

```text
NO_FINAL_FULL_BGS_TRUTH_CLAIM
NO_EXACT_OBC_VALIDATION_CLAIM
NO_PUBLICATION_GRADE_POSTERIOR_CONVERGENCE_CLAIM
NO_APPENDIX_I_L_SAME_OBJECT_REPLICATION_CLAIM
NO_SOURCE_YAML_DATA_MODEL_EDITS
NO_GOVERNANCE_ARTIFACTS_IN_REPORT_BODY
```

## Next-Phase Handoff Contract

If Phase 3 passes, Phase 4 should tighten the final synthesis chapter, the
committee submission gate, and the PDF/text readback until the report reads
like a committee-facing closeout document rather than a working notebook.

## Stop Conditions

```text
human_direction_required
permission_blocker
pdf_build_blocker
evidence_contract_invalidated
no_safe_next_frontier
```

Phase 3 is not a project stop. If it closes successfully, continue to Phase 4
unless a true blocker appears.
