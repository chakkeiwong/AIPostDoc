# Foundation Package Template

Purpose: define the required package for canonical foundation-building before thesis, monograph,
scholarly synthesis, model-reconstruction, or research-salvage work integrates local artifacts.

## Objective-Output Contract

Objective:

```text
foundation_layer
```

Concrete output:

A self-contained foundation package that teaches the closest canonical model or scholarly baseline
before project-specific variations are synthesized.

Not concluded by this package:

- thesis-grade completion;
- model correctness for the project-specific variation;
- implementation readiness;
- posterior, MCMC/HMC, likelihood, or production runtime validity.

## Required Files

```text
foundation_execution_plan.md
canonical_source_registry.md
canonical_source_registry_review.md
executable_code_registry.md plus executable_code_registry_review.md, or no-code/no-run certificate plus accepted review
selected_primary_foundation.md
primary_foundation_selection_review.md
source_equation_inventory.md
source_equation_inventory_review.md
source_grounded_notation_contract.md
notation_provenance_review.md
derivation_obligation_ledger.md
derivation_obligation_review.md
gold_standard_foundation_chapter_comparator.md
gold_standard_comparator_review.md
foundation_candidate_registry.md
canonical_foundation_choice.md
literature_and_code_evidence.md
notation_contract.md
foundation_chapters.tex
foundation_chapters.pdf
baseline_model.mod or no_mod_foundation_certificate.md
source_latex_code_alignment_matrix.md
project_extension_map.md
foundation_coverage_gate.md
foundation_readiness_audit.md
final_foundation_report.md
```

Legacy or project-specific names such as `canonical_model_choice.md`,
`baseline_derivations.tex`, `baseline_no_project_variation.mod`,
`written_equation_to_mod_mapping.md`, `bgs_extension_map.md`, and `foundation_review.md` may be
used only as aliases, optional supplemental files, migration notes, or project-specific examples.
They do not satisfy this template by themselves.

## Required Sequence

```text
literature_and_code_survey
-> canonical_source_registry
-> executable_code_registry_or_precise_certificate
-> selected_primary_foundation
-> source_equation_inventory
-> source_grounded_notation_contract
-> derivation_obligation_ledger
-> gold_standard_foundation_chapter_comparator
-> accepted substrate reviews
-> write_self_contained_foundation_latex_chapters with equation metadata
-> scholarly_foundation_chapter_review
-> hostile_fresh_scholarly_review
-> fake_work_detection_review
-> map_project_specific_variations_to_the_foundation
-> only_then_synthesize_local_artifacts
```

## Pre-Prose Evidence Substrate Gate

`foundation_chapters.tex`, monograph chapters, Snapshot prose, and foundation-like Markdown prose
must not be written until the required substrate files and their review artifacts are accepted.
If the substrate is missing, stop with the appropriate not-ready-to-write label instead of writing
generic prose.

Valid block labels:

```text
foundation_chapters_blocked_pending_source_equation_inventory
foundation_chapters_blocked_pending_derivation_ledger
foundation_chapters_blocked_pending_primary_foundation_choice
foundation_chapters_blocked_pending_gold_standard_comparator
```

Every displayed equation in `foundation_chapters.tex` must have a LaTeX label, adjacent
reader-visible citation or source-equation reference, and TeX-visible metadata for
`foundation_equation_id`, `source_id`, `source_equation_id`, `notation_ids`,
`derivation_obligation_id`, `derivation_status`, `code_alignment_id` when relevant, and
`code_alignment_status`.

## Live Approval Authority Gate

This template cannot delegate approval authority to another file. Whichever artifact is used as
the live approval surface for package completion, package readiness, final foundation reporting, or
foundation progress must itself contain the filled rows below. If `final_foundation_report.md` is
the approval surface, that file must contain the rows. If the package template, package report, or
another package approval artifact is cited as the approval surface, that same file must contain the
rows. A link to another checklist, a pointer to `final_foundation_report.md`, or a summary saying
"NC01-NC10 passed" is not enough.

### NC01-NC10 Negative-Control Checklist

| check_id | required check | package_artifact_status | evidence_location | pass_fail |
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

| measure | value | required | pass_fail | evidence |
| --- | ---: | ---: | --- | --- |
| displayed equations counted |  | report |  |  |
| displayed equations with accepted substrate ID resolution |  | 100% |  |  |
| displayed equations with source-and-derivation linkage |  | 100% |  |  |
| displayed equations with visible source references |  | 100% |  |  |
| displayed equations with code alignment or accepted certificate |  | 100% when relevant |  |  |

### Gold-Standard Comparator Scoring

Required when foundation prose is involved.

| dimension | comparator requirement | package evidence | pass_fail |
| --- | --- | --- | --- |
| citation density |  |  |  |
| derivation density |  |  |  |
| notation provenance visibility |  |  |  |
| source-equation traceability |  |  |  |
| code correspondence |  |  |  |
| reader-facing motivation |  |  |  |

### Regression Fixture Rejection Mapping

| fixture_path | NC failures observed | source/derivation linkage verdict | required verdict | actual verdict |
| --- | --- | --- | --- | --- |
| docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex |  | fail | REJECT |  |
| docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex |  | fail | REJECT |  |

Package completion, PDF build, required-file presence, honest labels, or prior review acceptance
cannot certify foundation progress if this live authority gate is unfilled or failed.

## Required Sections In `final_foundation_report.md`

- objective-output contract;
- selected canonical foundation and rationale;
- candidate sources inspected;
- code/model sources inspected or no-code/no-run blocker;
- notation and symbol coverage;
- foundation chapter summary and PDF path;
- source-to-LaTeX-to-code alignment summary;
- project-extension map summary;
- quantitative foundation coverage gate verdict;
- live NC01-NC10 checklist rows;
- 100 percent displayed-equation source-and-derivation linkage verdict;
- accepted substrate ID resolution verdict;
- gold-standard comparator scoring, when foundation prose exists;
- fixture-by-fixture rejection mapping for both mandatory regression fixtures;
- failure labels, if any;
- what this foundation does not certify;
- next action.

## Failure Labels

```text
artifact_disposition_without_foundational_model_spine
canonical_foundation_coverage_failed
literature_survey_without_foundation_authorship
latex_foundation_without_code_alignment
fake_work_with_governance_compliance
latex_foundation_without_scholarly_authorship
foundation_prose_before_evidence_substrate
composite_foundation_without_primary_source
generic_textbook_prose_without_source_grounding
honest_nonclaim_used_as_quality_substitute
```

## Review Target

```text
canonical_foundation_alignment_review
scholarly_foundation_chapter_review
hostile_fresh_scholarly_review
fake_work_detection_review
```

Older review targets are non-authoritative unless the live approval artifact itself contains the
NC01-NC10 rows, accepted substrate ID resolution, 100 percent displayed-equation linkage verdict,
active comparator scoring when relevant, and fixture-by-fixture rejection mapping above.
