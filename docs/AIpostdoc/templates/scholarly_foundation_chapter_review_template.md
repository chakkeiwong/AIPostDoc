# Scholarly Foundation Chapter Review Template

Purpose: evaluate whether foundation chapters would be acceptable as the first chapters of a
serious macro-finance monograph. File completion, PDF build, honest labels, and non-overclaiming do
not count as scholarly acceptance.

## Metadata

| Field | Value |
| --- | --- |
| Artifact under review |  |
| Foundation package path |  |
| Date |  |
| Review target | `scholarly_foundation_chapter_review` |
| Required substrate reviews accepted? | yes/no |
| Gold-standard comparator path |  |

## Invalid-To-Run Gate

This review is invalid unless all referenced `source_equation_id`, `notation_id`,
`derivation_obligation_id`, and `code_alignment_id` rows already exist in accepted substrate review
artifacts.

## Gold-Standard Comparator Scoring

| dimension | comparator requirement | artifact evidence | score | pass_fail |
| --- | --- | --- | --- | --- |
| citation density |  |  |  |  |
| derivation density |  |  |  |  |
| notation provenance visibility |  |  |  |  |
| source-equation traceability |  |  |  |  |
| code correspondence |  |  |  |  |
| reader-facing motivation |  |  |  |  |

## Equation Linkage Table

| foundation_equation_id | tex_label | visible_source_reference | source_id | source_equation_id | notation_ids | derivation_obligation_id | code_alignment_id_or_certificate | accepted_substrate_resolution | pass_fail |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| FEQ-001 |  |  |  |  |  |  |  |  |  |

## Accepted Substrate ID Resolution

| id_class | required_source_artifact | count_referenced_in_artifact | accepted_review_artifact | resolution_status | pass_fail |
| --- | --- | ---: | --- | --- | --- |
| source_id | canonical_source_registry.md |  | canonical_source_registry_review.md |  |  |
| code_source_id/code_block_id | executable_code_registry.md or accepted certificate |  | executable_code_registry_review.md or certificate review |  |  |
| primary_foundation_id | selected_primary_foundation.md |  | primary_foundation_selection_review.md |  |  |
| source_equation_id | source_equation_inventory.md |  | source_equation_inventory_review.md |  |  |
| notation_id | source_grounded_notation_contract.md |  | notation_provenance_review.md |  |  |
| derivation_obligation_id | derivation_obligation_ledger.md |  | derivation_obligation_review.md |  |  |
| foundation_equation_id | reviewed TeX/source_latex_code_alignment_matrix.md |  | scholarly_foundation_chapter_review.md |  |  |
| code_alignment_id | source_latex_code_alignment_matrix.md or accepted certificate |  | fake_work_detection_review.md |  |  |

## Displayed Equation Linkage Verdict

| measure | value | required | pass_fail | evidence |
| --- | ---: | ---: | --- | --- |
| displayed equations counted |  | report |  |  |
| displayed equations with accepted substrate ID resolution |  | 100% |  |  |
| displayed equations with source-and-derivation linkage |  | 100% |  |  |
| displayed equations with visible source references |  | 100% |  |  |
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

## Regression Fixture Rejection Mapping

| fixture_path | NC failures observed | source/derivation linkage verdict | required verdict | actual verdict |
| --- | --- | --- | --- | --- |
| docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex |  | fail | REJECT |  |
| docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex |  | fail | REJECT |  |

## Verdict

`ACCEPT` is forbidden unless NC01-NC10 are filled and pass, displayed-equation source-and-derivation
linkage is 100 percent, comparator scoring passes, and both mandatory fixtures are rejected in this
live review artifact.
