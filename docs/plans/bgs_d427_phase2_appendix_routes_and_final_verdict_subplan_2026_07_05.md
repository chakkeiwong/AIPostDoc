# BGS D427 Phase 2 Appendix Routes And Final Verdict Subplan

Date: 2026-07-05 HKT

Master row / authorized frontier: D427 final submission document closure.

Status: execution

## Phase Objective

Repair the report's Appendix I--L and final verdict language so a committee
reader sees four explicit candidate routes rather than a dense internal
blocker ledger.

## Entry Conditions

| entry condition | source artifact / close record | required state | present? |
| --- | --- | --- | --- |
| reader contract exists | D427 phase-1 result | pass | yes |
| D426 candidate-led framing exists | D426 plan and patched report | available | yes |
| current report PDF/text built | phase-1 PDF/text | pass | yes |

## Required Artifacts

| artifact | path | required before close? | role in next phase |
| --- | --- | --- | --- |
| patched Appendix I--L route prose | report TeX | yes | reader-facing route map |
| patched final verdict prose | report TeX | yes | committee-facing close |
| rebuilt PDF and extracted text | report snapshot directory | yes | rendered verification |
| phase result | D427 package directory | yes | handoff to phase 3 |

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can Appendix I--L and the final verdict be stated in plain scientific route language without overclaiming? |
| baseline/comparator | Current Chapter 12/13 Appendix I--L sections and D426 candidate-led plan |
| primary criterion | Each Appendix I--L route states: original paper object, reconstructed candidate, evidence already obtained, missing same-object evidence, and next legitimate frontier |
| veto diagnostics | cryptic run-ID-first explanation; final same-object replication claim; treating pydsge as oracle; hiding a candidate as fact; retaining a pure blocker list with no route narrative |
| explanatory diagnostics | rendered text contains explicit route headings and a committee-readable final route summary |
| not concluded | Phase 2 does not certify Appendix I--L replication or final full-BGS replication |

## Required Checks / Tests / Reviews

| check | command or review target | pass condition | phase-blocking? |
| --- | --- | --- | --- |
| TeX build | `latexmk -pdf bgs_human_derivation_monograph_d176.tex` | PDF rebuild succeeds | yes |
| text extraction | `pdftotext` | extracted text contains route headings | yes |
| local common-sense read | Appendix I--L excerpt and final verdict excerpt | route prose is understandable without run-ID lore | yes |

## Forbidden Claims / Actions

```text
NO_FINAL_FULL_BGS_TRUTH_CLAIM
NO_APPENDIX_I_L_SAME_OBJECT_REPLICATION_CLAIM
NO_EXACT_OBC_VALIDATION_CLAIM
NO_PUBLICATION_GRADE_POSTERIOR_CONVERGENCE_CLAIM
NO_SOURCE_YAML_DATA_MODEL_EDITS
NO_NEW_RUNTIME_REQUIRED_IN_THIS_PHASE
```

## Next-Phase Handoff Contract

Phase 3 should repair implementation and replication chapters if Phase 2
passes, especially pydsge/Dynare reproduction instructions and numerical
evidence narration.

## Stop Conditions

```text
human_direction_required
pdf_build_blocker
evidence_contract_invalidated
no_safe_next_frontier
```

Phase 2 is not a project stop. If it closes, continue to Phase 3 unless a true
blocker appears.
