# Research Artifact Disposition Ledger Template

Snapshot/run:

Date:

Prepared by:

Review target: `artifact_disposition_quantitative_thesis_dominance_review`

Mandatory for: every progress-bearing post-corpus thesis snapshot, Phase 10a
handoff that could support Phase 10 synthesis, partial thesis candidate,
frontier monograph candidate, or thesis-grade candidate.

## Foundation Authority Guard

This ledger cannot certify thesis or foundation progress by itself. If its rows or verdict are used
to bless foundation prose, thesis prose, package completion, coverage, readiness, trajectory,
alignment, final dominance, or convergence, the live approval artifact must contain filled
NC01-NC10 rows, accepted substrate ID resolution for every displayed equation, 100 percent
displayed-equation source-and-derivation linkage, active comparator scoring when foundation prose
is involved, and fixture-by-fixture rejection mapping for both mandatory regression fixtures:

```text
docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex
```

### NC01-NC10 Negative-Control Checklist

Required when this ledger is used as or feeds an approval surface.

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

## Corpus Scope

| Field | Value |
| --- | --- |
| Corpus roots inspected | |
| Relevant artifact denominator | |
| Required N | 200 artifacts, or all relevant artifacts if fewer than 200 |
| Artifacts reviewed | |
| Denominator certificate needed? | yes/no |
| Category-floor certificate needed? | yes/no |

## Allowed Dispositions

```text
integrate_now
reject_not_useful_this_round
defer_blocked
duplicate_or_superseded
disputed_needs_human_decision
```

Batch rejection or batch deferral is invalid. Every row needs an individual
reason.

## Disposition Ledger

| id | artifact_path | artifact_type | chapter_category | main_finding | proposed_disposition | individual_reason | expected_reader_facing_value | target_chapter_section | expected_thesis_body_delta | codex_confidence | claude_verdict | final_disposition |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ART-001 | | | banking/household/real_side/data_obc_likelihood/dynare_mod/tool_design/other | | integrate_now/reject_not_useful_this_round/defer_blocked/duplicate_or_superseded/disputed_needs_human_decision | | | | paragraph/equation/proposition/proof_step/table/claim_status_change/N/A | | pending | |

## Category Floor Summary

| Category | Required integrated count | Proposed integrated count | Final integrated count | Pass/fail | Notes |
| --- | ---: | ---: | ---: | --- | --- |
| banking | 5 | | | | |
| household | 4 | | | | |
| real side | 3 | | | | |
| data/OBC/likelihood | 3 | | | | |
| Dynare/mod | 2 | | | | |
| tool design | 2 | | | | |

## Claude Review Summary

| Field | Value |
| --- | --- |
| Claude review path | |
| Claude verdict | |
| Rows disputed | |
| Human docket required? | |
| Final dominance verdict path | |
