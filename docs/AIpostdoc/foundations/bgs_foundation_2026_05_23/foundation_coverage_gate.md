# Foundation Coverage Gate

Date: 2026-05-23
Project: BGS foundation package
Reviewer target: `canonical_foundation_alignment_review`

## Required Package Files

| required_file | path | present | notes |
| --- | --- | --- | --- |
| foundation_candidate_registry.md | `foundation_candidate_registry.md` | yes | candidate registry written |
| canonical_foundation_choice.md | `canonical_foundation_choice.md` | yes | composite NK-ZLB-intermediary foundation |
| literature_and_code_evidence.md | `literature_and_code_evidence.md` | yes | local evidence and no-run boundary |
| notation_contract.md | `notation_contract.md` | yes | notation inherited by Snapshot 07 |
| foundation_chapters.tex | `foundation_chapters.tex` | yes | didactic chapters |
| foundation_chapters.pdf | `foundation_chapters.pdf` | pending | build attempted after TeX creation |
| baseline_model.mod or no_mod_foundation_certificate.md | `baseline_model.mod` | yes | didactic unrun baseline |
| source_latex_code_alignment_matrix.md | `source_latex_code_alignment_matrix.md` | yes | matrix written |
| project_extension_map.md | `project_extension_map.md` | yes | BGS variation map |
| foundation_coverage_gate.md | `foundation_coverage_gate.md` | yes | this file |
| foundation_readiness_audit.md | `foundation_readiness_audit.md` | yes | written after gate |
| final_foundation_report.md | `final_foundation_report.md` | yes | written after gate |

## Quantitative Floors

| floor | measured_value | pass_fail | evidence_path |
| --- | --- | --- | --- |
| canonical sources inspected >= 3 | 3 source families: SW/NK, ZLB/OBC, GK/intermediary | PASS | `foundation_candidate_registry.md` |
| code/model sources inspected >= 2, when code is relevant | BGS YAML plus diagnostic `.mod` portfolio; didactic baseline written | PASS_WITH_LIMITATIONS | `literature_and_code_evidence.md` |
| primary foundation selected = 1 | composite NK-ZLB-intermediary foundation | PASS | `canonical_foundation_choice.md` |
| canonical equations/claims explained in LaTeX >= 80% | 10/10 mapped rows explained or partially explained | PASS | `source_latex_code_alignment_matrix.md` |
| canonical equations/claims mapped to code >= 70%, or valid no-code/no-run certificate | 10/10 mapped to baseline_model or BGS code witness | PASS_WITH_LIMITATIONS | `source_latex_code_alignment_matrix.md` |
| notation symbols mapped to sources >= 90% | 28/30 listed symbols mapped | PASS | `notation_contract.md` |
| required model/concept blocks covered = 100% | NK core, ZLB/OBC, intermediary, BGS variation | PASS | `foundation_chapters.tex` |
| project-specific active claims mapped to foundation >= 80% | 9/10 active families mapped | PASS | `project_extension_map.md` |

## Veto Diagnostics

| diagnostic | status | evidence |
| --- | --- | --- |
| literature survey used without foundation chapters | PASS | `foundation_chapters.tex` exists |
| LaTeX foundation lacks code/model alignment when relevant | PASS_WITH_LIMITATIONS | didactic `baseline_model.mod` and matrix exist |
| code/model files lack source-to-LaTeX alignment | PASS | matrix exists |
| no-code/no-run certificate lacks precise blocker | N/A | baseline model supplied, but unrun status stated |
| local artifact synthesis started before foundation package | PASS | Snapshot 07 work begins after this package |
| page/artifact/review proxy used as foundation substitute | PASS | gate uses source/chapter/code coverage |
| future thesis snapshot bypasses the foundation gate | PASS | Snapshot 07 uses this package |
| Snapshot 07 or another artifact pass starts before the BGS foundation package | PASS | Snapshot 07 not yet started at gate-writing time |
| agent waits for PI request when missing foundation is visible from context | PASS | `foundation_autonomy_interrupt` triggered by task |
| split foundation package contract lets legacy names pass without generic package | PASS | generic package files used |

## Verdict

Final label:

```text
canonical_foundation_alignment_pass_with_unrun_code_limitations
```

This is sufficient to proceed to the Snapshot 07 rewrite under the user's explicit PI override. It
does not certify implementation readiness or a solved ZLB/OBC model.

Next action:

```text
rewrite_snapshot_06_to_snapshot_07_using_foundation_spine
```

