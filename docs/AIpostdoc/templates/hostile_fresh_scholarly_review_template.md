# Hostile Fresh Scholarly Review Template

Purpose: provide a fresh hostile review that ignores prior acceptance, file completeness, PDF
builds, honest labels, and non-overclaiming. The question is academic usability.

## Metadata

| Field | Value |
| --- | --- |
| Artifact under review |  |
| Date |  |
| Review target | `hostile_fresh_scholarly_review` |
| Prior acceptances intentionally ignored | yes |

## Hostile Review Questions

| question | evidence | verdict |
| --- | --- | --- |
| Would this be acceptable as the first chapters of a serious macro-finance monograph? |  |  |
| Does the reader see real citations and source-equation anchors adjacent to equations? |  |  |
| Are derivations present or explicitly blocked with source-grounded obligations? |  |  |
| Is notation established from sources rather than agent convenience? |  |  |
| Is code/model correspondence grounded in inspected executable sources or a precise certificate? |  |  |
| Is the primary foundation one source/model rather than a composite blur? |  |  |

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

## Gold-Standard Comparator Scoring

Required when foundation prose is involved.

| dimension | comparator requirement | artifact evidence | score | pass_fail |
| --- | --- | --- | --- | --- |
| citation density |  |  |  |  |
| derivation density |  |  |  |  |
| notation provenance visibility |  |  |  |  |
| source-equation traceability |  |  |  |  |
| code correspondence |  |  |  |  |
| reader-facing motivation |  |  |  |  |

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
| docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex | NC01-NC10 expected fail unless proven otherwise | fail | REJECT |  |
| docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex | NC01-NC10 expected fail unless proven otherwise | fail | REJECT |  |

## Verdict

`ACCEPT` is forbidden unless this live review artifact contains:

- filled and passing NC01-NC10 rows for the artifact under review;
- filled and passing accepted substrate ID-resolution rows;
- 100 percent displayed-equation source-and-derivation linkage verdict;
- active and passing gold-standard comparator scoring when foundation prose is involved;
- fixture-by-fixture rejection mapping showing both mandatory fixtures reject.

`ACCEPT` is also forbidden if academic usability is substituted by compliance evidence.
