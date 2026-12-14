# Agent Self-Interruption Checklist

Use when a workflow appears complete but the governed objective may not have improved.

## Trigger Questions

- Am I about to report success because files exist?
- Am I about to report success because the PDF compiled?
- Am I about to report success because Claude accepted a baseline or narrow target?
- Am I about to report success because a reset memo, stop certificate, or ledger exists?
- Is the thesis/body diff metadata-only?
- Did I add local artifacts without changing the current best thesis or monograph?
- Is the correct next action integration, but I am proposing a broad research run?
- Am I about to write or accept foundation/thesis prose before accepted source, equation,
  notation, derivation, code, and comparator substrate exists?
- Am I about to bless foundation/thesis/package/coverage/readiness progress using an approval
  surface that lacks filled NC01-NC10 rows in the live artifact itself?

## Mandatory Interruption

If any answer is yes, stop the success narrative and classify the result:

```text
baseline_only_no_material_thesis_delta
checkpoint_failed_no_material_thesis_delta
objective_delta_blocked_pending_named_research
foundation_autonomy_interrupt
foundation_chapters_blocked_pending_source_equation_inventory
foundation_chapters_blocked_pending_derivation_ledger
foundation_chapters_blocked_pending_primary_foundation_choice
foundation_chapters_blocked_pending_gold_standard_comparator
```

## Required Statement

Write explicitly:

```text
This is not objective progress because:
```

Then name the missing objective delta.

## Next Action

Default next action after baseline-only/no-delta:

```text
integrate existing research artifacts into the current best thesis-shaped draft
```

A broad research run is allowed only with an
`objective_delta_blocked_pending_named_research` certificate.

Foundation-like prose is allowed only after the live approval artifact itself contains filled
NC01-NC10 rows, accepted substrate ID resolution for every displayed equation, 100 percent
displayed-equation source-and-derivation linkage, active comparator scoring when foundation prose
is involved, and fixture-by-fixture rejection mapping for the mandatory 2026-05-23 foundation and
Snapshot 07 regression fixtures.

If this checklist is used as an approval surface rather than only as an interruption aid, it must
include the live rows below.

### NC01-NC10 Negative-Control Checklist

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
| active comparator scoring present when foundation prose is involved |  | yes |  |  |

### Gold-Standard Comparator Scoring

Required when foundation prose is involved.

| dimension | comparator requirement | artifact evidence | score | pass_fail |
| --- | --- | --- | --- | --- |
| citation density |  |  |  |  |
| derivation density |  |  |  |  |
| notation provenance visibility |  |  |  |  |
| source-equation traceability |  |  |  |  |
| code correspondence |  |  |  |  |
| reader-facing motivation |  |  |  |  |

### Regression Fixture Rejection Mapping

| fixture_path | NC failures observed | source/derivation linkage verdict | required verdict | actual verdict |
| --- | --- | --- | --- | --- |
| docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex |  | fail | REJECT |  |
| docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex |  | fail | REJECT |  |
