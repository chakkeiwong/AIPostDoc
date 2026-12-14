# Source-LaTeX-Code Alignment Matrix Template

Purpose: prove that the foundation chapters and baseline executable artifact align with the
canonical sources.

Authority status: permanently non-authoritative by function unless this same live matrix carries
the full v4 approval payload. This matrix is downstream of the accepted source equation inventory,
notation contract, derivation ledger, and code registry, and it cannot certify, imply, unlock,
support, summarize, inherit, cite, or delegate foundation/thesis/package/coverage/readiness
progress through another artifact. It cannot substitute for substrate artifacts or become
support-bearing through external review presence. To be approval-capable, this same live matrix
must contain filled NC01-NC10 rows, accepted substrate ID resolution, 100 percent
displayed-equation source-and-derivation linkage, active comparator scoring when foundation prose
is involved, and fixture-by-fixture rejection mapping for both mandatory regression fixtures.

## Alignment Metadata

| Field | Value |
| --- | --- |
| Project |  |
| Foundation package path |  |
| Canonical foundation choice |  |
| `foundation_chapters.tex` path |  |
| `foundation_chapters.pdf` path |  |
| `baseline_model.mod` path or certificate path |  |
| Date |  |

## Alignment Matrix

| item_id | foundation_equation_id | tex_label | source_id | source_equation_id | canonical_claim_or_equation | notation_ids | derivation_obligation_id | foundation_chapter_location | latex_explanation_status | code_alignment_id_or_certificate | code_or_mod_location | code_mapping_status | project_extension_or_gap | reviewer_notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A001 | FEQ-001 |  |  |  |  |  |  |  |  |  |  |  |  |  |

Allowed `latex_explanation_status` values:

```text
explained
partially_explained
not_explained
not_applicable_with_reason
```

Allowed `code_mapping_status` values:

```text
mapped_to_baseline_code
mapped_to_external_code
not_in_code_with_reason
covered_by_no_code_no_run_certificate
not_applicable_with_reason
missing
```

## Required Coverage Floors

```text
canonical equations/claims explained in LaTeX >= 80%
canonical equations/claims mapped to code >= 70%, or valid no-code/no-run certificate
notation symbols mapped to sources >= 90%
project-specific active claims mapped to foundation >= 80%
displayed equations with source_equation_id = 100%
displayed equations with derivation_obligation_id = 100%
displayed equations with code_alignment_id or accepted certificate = 100% when relevant
```

## NC01-NC10 Negative-Control Checklist

Required if this matrix is used as an approval surface.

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

## Accepted Substrate ID Resolution

Required if this matrix is used as an approval surface.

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

Required if this matrix is used as an approval surface.

| measure | value | required | pass_fail | evidence |
| --- | ---: | ---: | --- | --- |
| displayed equations counted |  | report |  |  |
| displayed equations with accepted substrate ID resolution |  | 100% |  |  |
| displayed equations with source-and-derivation linkage |  | 100% |  |  |
| displayed equations with visible source references |  | 100% |  |  |
| displayed equations with code alignment or accepted certificate |  | 100% when relevant |  |  |

## Gold-Standard Comparator Scoring

Required if this matrix is used as an approval surface for foundation prose.

| dimension | comparator requirement | artifact evidence | score | pass_fail |
| --- | --- | --- | --- | --- |
| citation density |  |  |  |  |
| derivation density |  |  |  |  |
| notation provenance visibility |  |  |  |  |
| source-equation traceability |  |  |  |  |
| code correspondence |  |  |  |  |
| reader-facing motivation |  |  |  |  |

## Regression Fixture Rejection Mapping

Required if this matrix is used as an approval surface.

| fixture_path | NC failures observed | source/derivation linkage verdict | required verdict | actual verdict |
| --- | --- | --- | --- | --- |
| docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex |  | fail | REJECT |  |
| docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex |  | fail | REJECT |  |

## Fail-Closed Conditions

- Code/model artifacts without source-to-LaTeX alignment fail.
- LaTeX chapters without code/model alignment fail when code is relevant.
- A no-code/no-run certificate must name search paths, blockers, and next unblocker.
- Broad claims without `source_equation_id`, `notation_id`, `derivation_obligation_id`, and
  `code_alignment_id` or accepted certificate fail.
- A matrix that links to an external checklist instead of filling NC01-NC10 rows in the live
  approval artifact is non-authoritative.
