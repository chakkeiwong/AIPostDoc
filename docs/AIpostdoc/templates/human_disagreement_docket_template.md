# Human Disagreement Docket Template

Snapshot/run:

Date:

Codex artifact:

Claude review artifact:

## Purpose

Use this docket when Codex and Claude disagree about artifact disposition,
integration fulfillment, quantitative gate status, final dominance, or whether
a category/denominator certificate is valid.

Disputed items cannot silently disappear. If no human decision is available,
the default action is fail-closed.

Mandatory when: Codex and Claude disagree on any progress-bearing post-corpus
snapshot or synthesis candidate.

## Foundation Authority Guard

Human disagreement handling cannot silently override the anti-fake-work foundation gate. If a human
docket is used to support foundation/thesis/package/coverage/readiness progress, the live approval
artifact must contain filled NC01-NC10 rows, accepted substrate ID resolution for every displayed
equation, 100 percent displayed-equation source-and-derivation linkage, active comparator scoring
when foundation prose is involved, and fixture-by-fixture rejection mapping for the 2026-05-23
foundation and Snapshot 07 regression fixtures. Missing rows fail closed unless the PI explicitly
overrides the foundation gate in writing.

### NC01-NC10 Negative-Control Checklist

Required when this docket is used as or feeds an approval surface.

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

## Disagreement Rows

| id | artifact_or_claim | codex_position | claude_position | disputed_issue | evidence_for_codex | evidence_for_claude | consequence_for_thesis_quality | recommended_human_decision | default_fail_closed_action | human_decision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DISPUTE-001 | | | | | | | | | fail gate / defer item / relabel snapshot | pending |

## Docket Summary

| Field | Value |
| --- | --- |
| Number of disputes | |
| Human decision received? | yes/no |
| Gate can pass without human override? | yes/no |
| Final action | |
