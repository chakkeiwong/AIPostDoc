# Disposition Fulfillment Audit Template

Snapshot/run:

Date:

Thesis TeX path:

Compiled PDF path:

Disposition ledger path:

Mandatory for: every progress-bearing post-corpus thesis snapshot, Phase 10a
handoff that could support Phase 10 synthesis, partial thesis candidate,
frontier monograph candidate, or thesis-grade candidate with `integrate_now`
rows.

## Foundation Authority Guard

Authority status: permanently non-authoritative by function unless this same live audit carries the
full v4 approval payload. This audit cannot certify, imply, unlock, support, summarize, inherit,
cite, or delegate foundation/thesis/package/coverage/readiness progress through another artifact.
Downstream artifacts may not inherit or summarize authority from this audit unless this audit
itself is filled as an approval-capable artifact and the downstream live artifact also carries the
required v4 payload. To be approval-capable, this same live audit must contain filled NC01-NC10
rows, accepted substrate ID resolution for every displayed equation, 100 percent displayed-equation
source-and-derivation linkage, active comparator scoring when foundation prose is involved, and
fixture-by-fixture rejection mapping for:

```text
docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex
```

### NC01-NC10 Negative-Control Checklist

Required when this audit is used as or feeds an approval surface.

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

## Fulfillment Rule

Every `integrate_now` artifact must produce an actual reader-facing thesis-body
delta. Valid body delta types:

```text
paragraph
displayed_equation
proposition_or_lemma_or_negative_result
proof_or_derivation_step
table
claim_status_change
```

Appendix-only and audit-only changes do not satisfy fulfillment unless the
reader-facing thesis body also changes.

Do not atomize one paragraph/table into many tiny deltas to inflate counts.

## Fulfillment Rows

| disposition_id | artifact_path | final_disposition | thesis_tex_location | pdf_location_if_available | body_delta_type | body_delta_summary | claim_status_change | reader_facing_value | fulfilled_yes_no | claude_fulfillment_verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ART-001 | | integrate_now | chapter/section/line | page/section | paragraph/displayed_equation/proposition_or_lemma_or_negative_result/proof_or_derivation_step/table/claim_status_change | | | | yes/no | pending |

## Fulfillment Summary

| Metric | Required | Actual | Pass/fail |
| --- | ---: | ---: | --- |
| integrated artifacts fulfilled | 20 | | |
| visible thesis-body deltas | 20 | | |
| unfulfilled integrate_now rows | 0 | | |
| disputed fulfillment rows | 0 or human docket | | |
