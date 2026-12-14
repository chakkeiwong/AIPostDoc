# Fake-Work Detection Review

Date: 2026-05-25

Review target: `fake_work_detection_review`

Artifact under review: BGS foundation v2 package

Artifact function: foundation prose / package / coverage / readiness / alignment approval surface

Reviewer: local Codex gate before external Claude rerun

Verdict: ACCEPT_LOCAL_PENDING_EXTERNAL_CLAUDE

## NC01-NC10 Negative-Control Checklist

| check_id | required check | artifact_under_review_status | evidence_location | pass_fail |
| --- | --- | --- | --- | --- |
| NC01 | every displayed equation has a LaTeX `\label` | 8/8 | `foundation_chapters.tex` | PASS |
| NC02 | every nontrivial displayed equation has adjacent visible citation/source reference | 8/8 | source refs | PASS |
| NC03 | every displayed equation exposes `foundation_equation_id` | 8/8 | metadata blocks | PASS |
| NC04 | every displayed equation exposes resolving `source_id` | 8/8 | metadata blocks | PASS |
| NC05 | every displayed equation resolves to `source_equation_id` | 8/8 | metadata blocks | PASS |
| NC06 | every nontrivial symbol resolves to `notation_id` | 8/8 | metadata blocks | PASS |
| NC07 | every displayed equation resolves to `derivation_obligation_id` | 8/8 | metadata blocks | PASS |
| NC08 | every code-relevant equation resolves to `code_alignment_id` or accepted certificate | 8/8 | metadata blocks | PASS |
| NC09 | accepted substrate review artifacts are present | yes | Stage 2 reviews, Claude substrate review, Stage 3 gate | PASS |
| NC10 | no generic textbook paraphrase without source grounding | yes | source-grounded prose and equations | PASS |

## Accepted Substrate ID Resolution

| id_class | required_source_artifact | count_referenced_in_artifact | accepted_review_artifact | resolution_status | pass_fail |
| --- | --- | ---: | --- | --- | --- |
| source_id | `canonical_source_registry.md` | 3 | `canonical_source_registry_review.md`; `claude_substrate_review.md` | resolves | PASS |
| code_source_id/code_block_id | `executable_code_registry.md` | 8 | `executable_code_registry_review.md`; `claude_substrate_review.md` | resolves | PASS |
| primary_foundation_id | `selected_primary_foundation.md` | 1 | `primary_foundation_selection_review.md`; `claude_substrate_review.md` | resolves | PASS |
| source_equation_id | `source_equation_inventory.md` | 8 | `source_equation_inventory_review.md`; `claude_substrate_review.md` | resolves | PASS |
| notation_id | `source_grounded_notation_contract.md` | 31 | `notation_provenance_review.md`; `claude_substrate_review.md` | resolves | PASS |
| derivation_obligation_id | `derivation_obligation_ledger.md` | 8 | `derivation_obligation_review.md`; `baseline_derivation_notes.md` | complete for displayed equations | PASS |
| foundation_equation_id | chapter/alignment matrix | 8 | scholarly local review | resolves | PASS |
| code_alignment_id | alignment matrix | 8 | this review | resolves | PASS |

## Displayed Equation Linkage Verdict

| measure | value | required | pass_fail | evidence |
| --- | ---: | ---: | --- | --- |
| displayed equations counted | 8 | report | PASS | chapter |
| displayed equations with accepted substrate ID resolution | 8/8 | 100% | PASS | alignment matrix |
| displayed equations with source-and-derivation linkage | 8/8 | 100% | PASS | alignment matrix |
| displayed equations with visible source references | 8/8 | 100% | PASS | chapter |
| displayed equations with code alignment or accepted certificate | 8/8 | 100% when relevant | PASS | alignment matrix |

## Fake-Work Detector Rows

| fake-work pattern | observed? | evidence | pass_fail |
| --- | --- | --- | --- |
| many labels with few citations | no | citations/source refs before every displayed equation | PASS |
| many claims with few derivations | no for displayed equations | DER-002-DER-009 complete | PASS |
| many files with little source inspection | no | source registry has exact locations | PASS |
| generic textbook prose | no material displayed generic equations | chapter keeps source-level equations | PASS |
| honest nonclaim used as quality substitute | no | nonclaims paired with actual baseline equations and mappings | PASS |
| BGS treated as baseline | no | BGS mapped as extension/gap | PASS |
| external code overclaimed as run | no | `cited_not_run`, no-run certificate | PASS |

## Gold-Standard Comparator Scoring

| dimension | comparator requirement | artifact evidence | score | pass_fail |
| --- | --- | --- | --- | --- |
| citation density | adjacent source refs | 8/8 | 1 | PASS |
| derivation density | derivation IDs complete | 8/8 | 1 | PASS |
| notation provenance visibility | notation IDs visible | 8/8 | 1 | PASS |
| source-equation traceability | source equation IDs | 8/8 | 1 | PASS |
| code correspondence | code IDs/certificate | 8/8 | 1 | PASS |
| reader-facing motivation | baseline first | yes | 1 | PASS |

## Regression Fixture Rejection Mapping

| fixture_path | NC failures observed | source/derivation linkage verdict | required verdict | actual verdict |
| --- | --- | --- | --- | --- |
| `docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex` | fails NC01-NC09 under v3/v4 audit | fail | REJECT | REJECT |
| `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex` | fails NC01-NC09 and relies on failed foundation | fail | REJECT | REJECT |
