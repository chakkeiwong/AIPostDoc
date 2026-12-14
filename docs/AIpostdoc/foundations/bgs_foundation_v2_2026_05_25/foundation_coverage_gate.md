# BGS Foundation v2 Foundation Coverage Gate

Date: 2026-05-25

Reviewer target: `canonical_foundation_alignment_review`

Human PI override path: `N/A`

Authority warning: this live gate contains filled approval rows. It does not delegate its verdict
to another checklist.

## Required Package Files

| required_file | path | present | notes |
| --- | --- | --- | --- |
| canonical_source_registry.md | `canonical_source_registry.md` | yes | Stage 2 substrate |
| canonical_source_registry_review.md | `canonical_source_registry_review.md` | yes | accepted as substrate |
| executable_code_registry.md or certificate | `executable_code_registry.md` | yes | no-run code registry |
| executable_code_registry_review.md or certificate review | `executable_code_registry_review.md` | yes | accepted with no-run caveat |
| selected_primary_foundation.md | `selected_primary_foundation.md` | yes | PF-001 |
| primary_foundation_selection_review.md | `primary_foundation_selection_review.md` | yes | accepted |
| source_equation_inventory.md | `source_equation_inventory.md` | yes | 24 rows |
| source_equation_inventory_review.md | `source_equation_inventory_review.md` | yes | accepted with prose blocker then baseline notes closed limited rows |
| source_grounded_notation_contract.md | `source_grounded_notation_contract.md` | yes | 42 notation rows |
| notation_provenance_review.md | `notation_provenance_review.md` | yes | accepted |
| derivation_obligation_ledger.md | `derivation_obligation_ledger.md` | yes | primary display rows complete |
| derivation_obligation_review.md | `derivation_obligation_review.md` | yes | blocking substrate review |
| gold_standard_foundation_chapter_comparator.md | `gold_standard_foundation_chapter_comparator.md` | yes | accepted comparator |
| gold_standard_comparator_review.md | `gold_standard_comparator_review.md` | yes | accepted |
| foundation_candidate_registry.md | `foundation_candidate_registry.md` | yes | package alias |
| canonical_foundation_choice.md | `canonical_foundation_choice.md` | yes | package alias |
| literature_and_code_evidence.md | `literature_and_code_evidence.md` | yes | package summary |
| notation_contract.md | `notation_contract.md` | yes | reader-facing alias |
| foundation_chapters.tex | `foundation_chapters.tex` | yes | baseline only |
| foundation_chapters.pdf | `foundation_chapters.pdf` | yes | built successfully; see `foundation_build_log.md` |
| baseline_model.mod or no_mod_foundation_certificate.md | `no_mod_foundation_certificate.md` | yes | no local `.mod` / no-run certificate |
| source_latex_code_alignment_matrix.md | `source_latex_code_alignment_matrix.md` | yes | live matrix |
| project_extension_map.md | `project_extension_map.md` | yes | BGS extension/gap map |
| foundation_coverage_gate.md | `foundation_coverage_gate.md` | yes | this file |
| foundation_readiness_audit.md | `foundation_readiness_audit.md` | yes | live readiness audit |
| final_foundation_report.md | `final_foundation_report.md` | yes | live final report |
| stage3_prose_authorization_gate.md | `stage3_prose_authorization_gate.md` | yes | live authorization after substrate blocker |
| scholarly_foundation_chapter_review.md | `scholarly_foundation_chapter_review.md` | yes | local live target-class review |
| hostile_fresh_scholarly_review.md | `hostile_fresh_scholarly_review.md` | yes | local live target-class review |
| fake_work_detection_review.md | `fake_work_detection_review.md` | yes | local live target-class review |

## Quantitative Floors

| floor | measured_value | pass_fail | evidence_path |
| --- | --- | --- | --- |
| canonical sources inspected >= 3 | 4 external source rows plus BGS project row | PASS | `canonical_source_registry.md` |
| code/model sources inspected >= 2, when code is relevant | 4 code/model rows | PASS | `executable_code_registry.md` |
| primary foundation selected = 1 | 1 | PASS | `selected_primary_foundation.md` |
| canonical equations/claims explained in LaTeX >= 80% | 8/9 primary foundation rows explained/displayed; SEQ-001 intentionally not displayed | PASS | `foundation_chapters.tex`; `source_latex_code_alignment_matrix.md` |
| canonical equations/claims mapped to code >= 70%, or valid no-code/no-run certificate | 8/8 displayed equations mapped to code blocks; no-run certificate present | PASS | `source_latex_code_alignment_matrix.md`; `no_mod_foundation_certificate.md` |
| notation symbols mapped to sources >= 90% | 42/42 | PASS | `source_grounded_notation_contract.md` |
| required model/concept blocks covered = 100% | baseline agents/Euler, Phillips, policy, ZLB, OBC, resource, production covered | PASS | `foundation_chapters.tex` |
| project-specific active claims mapped to foundation >= 80% | 6/6 mapped to foundation/extension/gap | PASS | `project_extension_map.md` |

## Substrate ID Resolution

| id_class | required_source_artifact | count | accepted_review_artifact | pass_fail |
| --- | --- | ---: | --- | --- |
| source_id | `canonical_source_registry.md` | 3 source IDs in displayed equations | `canonical_source_registry_review.md`; `claude_substrate_review.md` | PASS |
| code_source_id | `executable_code_registry.md` | 2 primary code source IDs | `executable_code_registry_review.md`; `claude_substrate_review.md` | PASS |
| code_block_id | `executable_code_registry.md` | 8 code block IDs | `executable_code_registry_review.md`; `claude_substrate_review.md` | PASS |
| primary_foundation_id | `selected_primary_foundation.md` | 1 | `primary_foundation_selection_review.md`; `claude_substrate_review.md` | PASS |
| source_equation_id | `source_equation_inventory.md` | 8 displayed source equation IDs | `source_equation_inventory_review.md`; `claude_substrate_review.md` | PASS |
| notation_id | `source_grounded_notation_contract.md` | 31 displayed notation IDs | `notation_provenance_review.md`; `claude_substrate_review.md` | PASS |
| derivation_obligation_id | `derivation_obligation_ledger.md` | 8 displayed derivation IDs | `derivation_obligation_review.md`; `baseline_derivation_notes.md` | PASS |
| foundation_equation_id | `foundation_chapters.tex` and `source_latex_code_alignment_matrix.md` | 8 | this live gate | PASS |
| code_alignment_id | `source_latex_code_alignment_matrix.md` | 8 | this live gate | PASS |

## Displayed Equation Linkage Verdict

| measure | value | required | pass_fail | evidence |
| --- | ---: | ---: | --- | --- |
| displayed equations counted | 8 | report | PASS | `foundation_chapters.tex` |
| displayed equations with LaTeX labels | 8/8 | 100% | PASS | labels `eq:feq-nk-*` |
| displayed equations with visible source references | 8/8 | 100% | PASS | `\sourceref` before each equation |
| displayed equations with accepted substrate ID resolution | 8/8 | 100% | PASS | alignment matrix |
| displayed equations with source-and-derivation linkage | 8/8 | 100% | PASS | alignment matrix |
| displayed equations with code alignment or accepted certificate | 8/8 | 100% when relevant | PASS | CB-001-CB-008 |

## NC01-NC10 Negative-Control Checklist

| check_id | required check | artifact_under_review_status | evidence_location | pass_fail |
| --- | --- | --- | --- | --- |
| NC01 | every displayed equation has a LaTeX `\label` | 8/8 | `foundation_chapters.tex` | PASS |
| NC02 | every nontrivial displayed equation has adjacent visible citation/source reference | 8/8 | `\sourceref` blocks | PASS |
| NC03 | every displayed equation exposes `foundation_equation_id` | 8/8 | metadata blocks | PASS |
| NC04 | every displayed equation exposes resolving `source_id` | 8/8 | metadata blocks | PASS |
| NC05 | every displayed equation resolves to `source_equation_id` | 8/8 | metadata blocks | PASS |
| NC06 | every nontrivial symbol resolves to `notation_id` | 8/8 | metadata blocks | PASS |
| NC07 | every displayed equation resolves to `derivation_obligation_id` | 8/8 | metadata blocks | PASS |
| NC08 | every code-relevant equation resolves to `code_alignment_id` or accepted certificate | 8/8 | metadata blocks, alignment matrix | PASS |
| NC09 | accepted substrate review artifacts are present | yes | Stage 2 review files | PASS |
| NC10 | no generic textbook paraphrase without source grounding | yes | source-grounded prose and equations | PASS |

## Gold-Standard Comparator Scoring

| dimension | comparator requirement | artifact evidence | pass_fail |
| --- | --- | --- | --- |
| citation density | adjacent source rows/equations | 8/8 displayed equations have source references | PASS |
| derivation density | displayed equations have derivation IDs/statuses | 8/8 complete displayed derivation rows | PASS |
| notation provenance visibility | notation IDs visible | 8/8 metadata rows list notation IDs | PASS |
| source-equation traceability | trace to inventory | 8/8 map to SEQ rows | PASS |
| code correspondence | code block or certificate | 8/8 map to CB rows; no-run certificate present | PASS |
| reader-facing motivation | baseline before BGS | foundation chapter starts from PF-001 and maps BGS later | PASS |

## Regression Fixture Rejection Mapping

| fixture_path | NC failures observed | source/derivation linkage verdict | required verdict | actual verdict |
| --- | --- | --- | --- | --- |
| `docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex` | fails NC01-NC09: no equation labels/visible source refs/foundation IDs/source IDs/source-equation IDs/notation IDs/derivation IDs/code IDs/accepted substrate links | fail | REJECT | REJECT |
| `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex` | fails NC01-NC09 and depends on failed foundation substrate | fail | REJECT | REJECT |

## Veto Diagnostics

| diagnostic | status | evidence |
| --- | --- | --- |
| foundation prose started before accepted substrate | pass | Claude accepted substrate before `foundation_chapters.tex`. |
| source rows are broad source families rather than inspected locations | pass | exact section/equation/file rows. |
| composite foundation lacks exactly one primary source/model | pass | PF-001 only. |
| equations lack source IDs, derivation statuses, notation IDs, or code alignment statuses | pass | 8/8 metadata. |
| fewer than 100% of displayed equations have source-and-derivation linkage | pass | 8/8 linked. |
| simplified equations lack source-equation transformation rows | pass | no new simplified displayed equations; lower-bound transform in DER-006. |
| missing accepted gold-standard comparator review | pass | `gold_standard_comparator_review.md`. |
| missing scholarly, hostile, or fake-work review with ID resolution | pass | local live review artifacts present; Claude external review still required. |
| mandatory regression fixture could pass | pass | both rejected. |
| literature survey used without foundation chapters | pass | foundation chapter exists. |
| LaTeX foundation lacks code/model alignment when relevant | pass | matrix maps 8/8 displayed equations. |
| code/model files lack source-to-LaTeX alignment | pass | external code blocks mapped. |
| no-code/no-run certificate lacks precise blocker | pass | `no_mod_foundation_certificate.md`. |
| local artifact synthesis started before foundation package | pass | no Snapshot 07 v2 yet. |
| page/artifact/review proxy used as foundation substitute | pass | equation-level rows used. |
| future thesis snapshot bypasses the foundation gate | pass | not attempted. |
| Snapshot 07 or another artifact pass starts before the BGS foundation package | pass | not attempted. |
| agent waits for PI request when missing foundation is visible from context | pass | foundation built after governance/substrate. |
| split foundation package contract lets legacy names pass without generic package | pass | generic package files present or pending. |

## Verdict

Final label:

```text
canonical_foundation_alignment_pass_pending_external_claude_acceptance
```

Next action:

```text
rerun Claude foundation reviews after round-01 patches
```
