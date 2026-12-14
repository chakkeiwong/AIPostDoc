# Quantitative Substance Delta Gate Template

Snapshot/run:

Date:

Current thesis path:

Current PDF path:

Previous snapshot path:

Best prior thesis candidate path:

Disposition ledger path:

Fulfillment audit path:

Final dominance verdict path:

Mandatory for: every progress-bearing post-corpus thesis snapshot, Phase 10a
handoff that could support Phase 10 synthesis, partial thesis candidate,
frontier monograph candidate, or thesis-grade candidate.

## Foundation Authority Precondition

This quantitative gate cannot certify thesis progress for a snapshot that contains or relies on
foundation prose unless the live gate contains filled NC01-NC10 rows, accepted substrate ID
resolution for every displayed equation, 100 percent displayed-equation source-and-derivation
linkage, active comparator scoring when foundation prose is involved, and fixture-by-fixture
rejection mapping for both mandatory regression fixtures.

### NC01-NC10 Negative-Control Checklist

| check_id | required check | current_artifact_status | evidence_location | pass_fail |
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

### Displayed Equation Linkage Verdict

| measure | value | required | pass_fail | evidence |
| --- | ---: | ---: | --- | --- |
| displayed equations with accepted substrate ID resolution |  | 100% |  |  |
| displayed equations with source-and-derivation linkage |  | 100% |  |  |
| active comparator scoring present when foundation prose is involved |  | yes |  |  |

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

## Required Floors

```text
reviewed artifacts >= 200, or all relevant artifacts if fewer than 200
integrated artifacts >= 20
visible thesis-body deltas >= 20
new math/proof/table units >= 10
new or materially strengthened propositions/negative results >= 5
```

Category floors:

```text
banking >= 5
household >= 4
real side >= 3
data/OBC/likelihood >= 3
Dynare/mod >= 2
tool design >= 2
```

## Quantitative Comparison

| Measure | Best prior thesis | Previous snapshot | Current snapshot | Current - best prior | Current - previous | Pass/fail note |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| PDF pages | | | | | | |
| TeX lines | | | | | | |
| Chapters | | | | | | |
| Sections | | | | | | |
| Displayed equation units | | | | | | |
| Formal proposition/lemma/negative-result units | | | | | | |
| Proof/derivation units | | | | | | |
| Tables | | | | | | |
| New mathematical corrections | | | | | | |
| New derivations/proofs | | | | | | |
| New or materially strengthened propositions/negative results | | | | | | |

## Disposition And Fulfillment Metrics

| Metric | Required | Actual | Pass/fail |
| --- | ---: | ---: | --- |
| relevant artifact denominator | report | | |
| artifacts reviewed | 200 or all relevant if fewer | | |
| artifacts integrated into thesis body | 20 | | |
| visible thesis-body deltas | 20 | | |
| new math/proof/table units | 10 | | |
| new or strengthened propositions/negative results | 5 | | |
| banking integrations | 5 | | |
| household integrations | 4 | | |
| real-side integrations | 3 | | |
| data/OBC/likelihood integrations | 3 | | |
| Dynare/mod integrations | 2 | | |
| tool-design integrations | 2 | | |

## Fail-Closed Labels

Use this label if the quantitative floor fails and no human PI override exists:

```text
failed_substantive_thesis_dominance_or_only_marginal_reauthorship
```

Use this label if the research corpus exists but is not integrated into thesis
chapters:

```text
synthesis_failure_research_corpus_not_integrated
```

## Final Dominance Verdict

| Field | Value |
| --- | --- |
| Quantitative gate verdict | pass/fail |
| Claude qualitative verdict | |
| Claude qualitative verdict overrides quantitative failure? | no |
| Human PI override path, if any | |
| Final dominance verdict path | |
| Final dominance label | |
| Next required action | |
