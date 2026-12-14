# Canonical Foundation Candidate Registry Template

Purpose: compare canonical sources and executable baselines before selecting the foundation.

Authority status: permanently non-authoritative by function unless this same live artifact carries
the full v4 approval payload. This legacy-compatible registry cannot certify, imply, unlock,
support, summarize, inherit, cite, or delegate foundation/thesis/package/coverage/readiness
progress through another artifact. Even when every row uses `source_id`, exact inspected technical
locations, and downstream substrate artifacts and reviews exist, this registry remains
non-authoritative unless this same live file contains filled NC01-NC10 rows, accepted substrate ID
resolution, 100 percent displayed-equation source-and-derivation linkage, active comparator scoring
when foundation prose is involved, and fixture-by-fixture rejection mapping for both mandatory
regression fixtures. Prefer `canonical_source_registry_template.md` for new work.

## Registry Metadata

| Field | Value |
| --- | --- |
| Project |  |
| Foundation package path |  |
| Date |  |
| Objective-output contract | `foundation_layer` |
| Search scope |  |
| Search exclusions |  |

## Candidate Registry

| candidate_id | source_id | source_type | paper_or_book_path_or_url | exact_technical_locations_inspected | code_source_id_or_url | access_date | canonical_source_status | code_model_status | derivation_status | notation_status | mechanism_match | baseline_variation_separability | teaching_spine_score | selected_status | rejection_or_selection_reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C01 | SRC-001 |  |  | section/equation/appendix/page |  |  | inspected |  |  |  |  |  |  |  |

Allowed `selected_status` values:

```text
selected_primary_foundation
selected_extension_foundation
rejected_not_close_enough
rejected_no_derivation_support
rejected_no_code_or_certificate_needed
duplicate_or_superseded
defer_needs_human_decision
```

## Minimum Coverage

```text
canonical sources inspected >= 3
code/model sources inspected >= 2, when code is relevant
primary foundation selected = 1
broad source-family-only candidate rows = 0
candidate rows with exact technical locations = 100%
```

Composite foundations fail closed unless exactly one row is marked `selected_primary_foundation`
and all other selected rows are `selected_extension_foundation`.

## Notes

Name exact source sections, equations, appendices, and code files when available. A bibliography
without inspection does not satisfy this registry.

This registry cannot substitute for `source_equation_inventory.md`,
`source_grounded_notation_contract.md`, `derivation_obligation_ledger.md`, or accepted substrate
reviews. If used as an approval surface, the live approval artifact must also contain filled
NC01-NC10 rows, accepted substrate ID resolution, 100 percent displayed-equation
source-and-derivation linkage, active comparator scoring when foundation prose is involved, and
fixture-by-fixture rejection mapping for the mandatory regression fixtures.

### NC01-NC10 Negative-Control Checklist

Required if this registry is used as an approval surface.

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

### Accepted Substrate ID Resolution

Required if this registry is used as an approval surface.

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

### Displayed Equation Linkage Verdict

Required if this registry is used as an approval surface.

| measure | value | required | pass_fail | evidence |
| --- | ---: | ---: | --- | --- |
| displayed equations counted |  | report |  |  |
| displayed equations with accepted substrate ID resolution |  | 100% |  |  |
| displayed equations with source-and-derivation linkage |  | 100% |  |  |
| active comparator scoring present when foundation prose is involved |  | yes |  |  |

### Gold-Standard Comparator Scoring

Required if this registry is used as an approval surface for foundation prose.

| dimension | comparator requirement | artifact evidence | score | pass_fail |
| --- | --- | --- | --- | --- |
| citation density |  |  |  |  |
| derivation density |  |  |  |  |
| notation provenance visibility |  |  |  |  |
| source-equation traceability |  |  |  |  |
| code correspondence |  |  |  |  |
| reader-facing motivation |  |  |  |  |

### Regression Fixture Rejection Mapping

Required if this registry is used as an approval surface.

| fixture_path | NC failures observed | source/derivation linkage verdict | required verdict | actual verdict |
| --- | --- | --- | --- | --- |
| docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex |  | fail | REJECT |  |
| docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex |  | fail | REJECT |  |
