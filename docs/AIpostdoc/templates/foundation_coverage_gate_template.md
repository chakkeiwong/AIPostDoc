# Foundation Coverage Gate Template

Purpose: record the quantitative foundation verdict before any progress-bearing thesis snapshot or
local artifact synthesis.

## Gate Metadata

| Field | Value |
| --- | --- |
| Project |  |
| Foundation package path |  |
| Date |  |
| Reviewer target | `canonical_foundation_alignment_review` |
| Human PI override path | `N/A` |

## Authority Warning

This gate is an approval surface. It is non-authoritative unless this live file contains filled
NC01-NC10 rows, accepted substrate ID resolution for every displayed equation, a 100 percent
displayed-equation source-and-derivation linkage verdict, active gold-standard comparator scoring
when foundation prose is involved, and fixture-by-fixture rejection mapping for both mandatory
regression fixtures. Links to external checklists or summaries saying "passed" do not satisfy this
gate.

## Required Package Files

| required_file | path | present | notes |
| --- | --- | --- | --- |
| canonical_source_registry.md |  |  |  |
| canonical_source_registry_review.md |  |  |  |
| executable_code_registry.md or no-code/no-run certificate |  |  |  |
| executable_code_registry_review.md or certificate review |  |  |  |
| selected_primary_foundation.md |  |  |  |
| primary_foundation_selection_review.md |  |  |  |
| source_equation_inventory.md |  |  |  |
| source_equation_inventory_review.md |  |  |  |
| source_grounded_notation_contract.md |  |  |  |
| notation_provenance_review.md |  |  |  |
| derivation_obligation_ledger.md |  |  |  |
| derivation_obligation_review.md |  |  |  |
| gold_standard_foundation_chapter_comparator.md |  |  |  |
| gold_standard_comparator_review.md |  |  |  |
| foundation_candidate_registry.md |  |  |  |
| canonical_foundation_choice.md |  |  |  |
| literature_and_code_evidence.md |  |  |  |
| notation_contract.md |  |  |  |
| foundation_chapters.tex |  |  |  |
| foundation_chapters.pdf |  |  |  |
| baseline_model.mod or no_mod_foundation_certificate.md |  |  |  |
| source_latex_code_alignment_matrix.md |  |  |  |
| project_extension_map.md |  |  |  |
| foundation_coverage_gate.md |  |  |  |
| foundation_readiness_audit.md |  |  |  |
| final_foundation_report.md |  |  |  |

## Quantitative Floors

| floor | measured_value | pass_fail | evidence_path |
| --- | --- | --- | --- |
| canonical sources inspected >= 3 |  |  |  |
| code/model sources inspected >= 2, when code is relevant |  |  |  |
| primary foundation selected = 1 |  |  |  |
| canonical equations/claims explained in LaTeX >= 80% |  |  |  |
| canonical equations/claims mapped to code >= 70%, or valid no-code/no-run certificate |  |  |  |
| notation symbols mapped to sources >= 90% |  |  |  |
| required model/concept blocks covered = 100% |  |  |  |
| project-specific active claims mapped to foundation >= 80% |  |  |  |

## Substrate ID Resolution

This is the accepted substrate ID resolution table for the live coverage gate.

| id_class | required_source_artifact | count | accepted_review_artifact | pass_fail |
| --- | --- | ---: | --- | --- |
| source_id | canonical_source_registry.md |  | canonical_source_registry_review.md |  |
| code_source_id | executable_code_registry.md or accepted certificate |  | executable_code_registry_review.md or certificate review |  |
| code_block_id | executable_code_registry.md or accepted certificate |  | executable_code_registry_review.md or certificate review |  |
| primary_foundation_id | selected_primary_foundation.md |  | primary_foundation_selection_review.md |  |
| source_equation_id | source_equation_inventory.md |  | source_equation_inventory_review.md |  |
| notation_id | source_grounded_notation_contract.md |  | notation_provenance_review.md |  |
| derivation_obligation_id | derivation_obligation_ledger.md |  | derivation_obligation_review.md |  |
| foundation_equation_id | foundation_chapters.tex/source_latex_code_alignment_matrix.md |  | scholarly_foundation_chapter_review.md |  |
| code_alignment_id | source_latex_code_alignment_matrix.md or accepted certificate |  | fake_work_detection_review.md |  |

## Accepted Substrate ID Resolution

Alias of the table above. The coverage gate is non-authoritative if any row is unfilled or fails.

## Displayed Equation Linkage Verdict

| measure | value | required | pass_fail | evidence |
| --- | ---: | ---: | --- | --- |
| displayed equations counted |  | report |  |  |
| displayed equations with LaTeX labels |  | 100% |  |  |
| displayed equations with visible source references |  | 100% |  |  |
| displayed equations with accepted substrate ID resolution |  | 100% |  |  |
| displayed equations with source-and-derivation linkage |  | 100% |  |  |
| displayed equations with code alignment or accepted certificate |  | 100% when relevant |  |  |

## NC01-NC10 Negative-Control Checklist

| check_id | required check | artifact_under_review_status | evidence_location | pass_fail |
| --- | --- | --- | --- | --- |
| NC01 | every displayed equation has a LaTeX `\label` |  |  |  |
| NC02 | every nontrivial displayed equation has adjacent visible citation/source reference |  |  |  |
| NC03 | every displayed equation exposes `foundation_equation_id` |  |  |  |
| NC04 | every displayed equation exposes resolving `source_id` |  |  |  |
| NC05 | every displayed equation resolves to `source_equation_id` |  |  |  |
| NC06 | every nontrivial symbol resolves to `notation_id` |  |  |  |
| NC07 | every displayed equation resolves to `derivation_obligation_id` |  |  |  |
| NC08 | every code-relevant equation resolves to `code_alignment_id` or accepted certificate |  |  |  |
| NC09 | accepted substrate review artifacts are present |  |  |  |
| NC10 | no generic textbook paraphrase without source grounding |  |  |  |

## Gold-Standard Comparator Scoring

Required when foundation prose is involved.

| dimension | comparator requirement | artifact evidence | pass_fail |
| --- | --- | --- | --- |
| citation density |  |  |  |
| derivation density |  |  |  |
| notation provenance visibility |  |  |  |
| source-equation traceability |  |  |  |
| code correspondence |  |  |  |
| reader-facing motivation |  |  |  |

## Regression Fixture Rejection Mapping

| fixture_path | NC failures observed | source/derivation linkage verdict | required verdict | actual verdict |
| --- | --- | --- | --- | --- |
| docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex |  | fail | REJECT |  |
| docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex |  | fail | REJECT |  |

## Veto Diagnostics

| diagnostic | status | evidence |
| --- | --- | --- |
| foundation prose started before accepted substrate |  |  |
| source rows are broad source families rather than inspected locations |  |  |
| composite foundation lacks exactly one primary source/model |  |  |
| equations lack source IDs, derivation statuses, notation IDs, or code alignment statuses |  |  |
| fewer than 100% of displayed equations have source-and-derivation linkage |  |  |
| simplified equations lack source-equation transformation rows |  |  |
| missing accepted gold-standard comparator review |  |  |
| missing scholarly, hostile, or fake-work review with ID resolution |  |  |
| mandatory regression fixture could pass |  |  |
| literature survey used without foundation chapters |  |  |
| LaTeX foundation lacks code/model alignment when relevant |  |  |
| code/model files lack source-to-LaTeX alignment |  |  |
| no-code/no-run certificate lacks precise blocker |  |  |
| local artifact synthesis started before foundation package |  |  |
| page/artifact/review proxy used as foundation substitute |  |  |
| future thesis snapshot bypasses the foundation gate |  |  |
| Snapshot 07 or another artifact pass starts before the BGS foundation package |  |  |
| agent waits for PI request when missing foundation is visible from context |  |  |
| split foundation package contract lets legacy names pass without generic package |  |  |

## Verdict

Final label:

```text
pending
```

Allowed labels:

```text
canonical_foundation_alignment_pass
canonical_foundation_coverage_failed
literature_survey_without_foundation_authorship
latex_foundation_without_code_alignment
artifact_disposition_without_foundational_model_spine
split_contract_foundation_package_failed
fake_work_with_governance_compliance
latex_foundation_without_scholarly_authorship
foundation_prose_before_evidence_substrate
composite_foundation_without_primary_source
generic_textbook_prose_without_source_grounding
honest_nonclaim_used_as_quality_substitute
```

Next action:

```text
pending
```
