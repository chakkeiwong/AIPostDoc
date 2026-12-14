# BGS Foundation v2 Readiness Audit

Date: 2026-05-25

Authority status: live approval surface. This file contains filled authority rows and does not
delegate its verdict.

Verdict: READY_FOR_CLAUDE_FOUNDATION_REVIEWS

## Package Readiness

| component | status | evidence |
| --- | --- | --- |
| accepted source substrate | pass | `canonical_source_registry.md`, `claude_substrate_review.md` |
| accepted code substrate | pass with no-run caveat | `executable_code_registry.md`, `no_mod_foundation_certificate.md` |
| one primary foundation | pass | PF-001 in `selected_primary_foundation.md` |
| equation inventory | pass | `source_equation_inventory.md` |
| notation contract | pass | `source_grounded_notation_contract.md` |
| derivation ledger | limited pass | displayed FEQ-NK-002 through FEQ-NK-009 complete; extension derivations pending/blocked |
| foundation chapters | pass source-level | `foundation_chapters.tex` |
| foundation PDF | pass | `foundation_chapters.pdf`; `foundation_build_log.md` |
| source-LaTeX-code matrix | pass | `source_latex_code_alignment_matrix.md` |
| project extension map | pass | `project_extension_map.md` |
| coverage gate | pass pending external reviews | `foundation_coverage_gate.md` |

## NC01-NC10 Negative-Control Checklist

| check_id | required check | artifact_under_review_status | evidence_location | pass_fail |
| --- | --- | --- | --- | --- |
| NC01 | every displayed equation has a LaTeX `\label` | 8/8 | `foundation_chapters.tex` | PASS |
| NC02 | every nontrivial displayed equation has adjacent visible citation/source reference | 8/8 | `\sourceref` blocks | PASS |
| NC03 | every displayed equation exposes `foundation_equation_id` | 8/8 | metadata blocks | PASS |
| NC04 | every displayed equation exposes resolving `source_id` | 8/8 | metadata blocks | PASS |
| NC05 | every displayed equation resolves to `source_equation_id` | 8/8 | metadata blocks | PASS |
| NC06 | every nontrivial symbol resolves to `notation_id` | 8/8 | metadata blocks and alignment matrix | PASS |
| NC07 | every displayed equation resolves to `derivation_obligation_id` | 8/8 | metadata blocks | PASS |
| NC08 | every code-relevant equation resolves to `code_alignment_id` or accepted certificate | 8/8 | CB-001-CB-008 | PASS |
| NC09 | accepted substrate review artifacts are present | yes | Stage 2 review artifacts and Claude review | PASS |
| NC10 | no generic textbook paraphrase without source grounding | yes | source refs before displayed equations | PASS |

## Accepted Substrate ID Resolution

| id_class | required_source_artifact | count_referenced_in_artifact | accepted_review_artifact | resolution_status | pass_fail |
| --- | --- | ---: | --- | --- | --- |
| source_id | `canonical_source_registry.md` | 3 | `canonical_source_registry_review.md`; `claude_substrate_review.md` | resolves | PASS |
| code_source_id/code_block_id | `executable_code_registry.md` | 8 CB rows | `executable_code_registry_review.md`; `claude_substrate_review.md` | resolves | PASS |
| primary_foundation_id | `selected_primary_foundation.md` | 1 | `primary_foundation_selection_review.md`; `claude_substrate_review.md` | resolves | PASS |
| source_equation_id | `source_equation_inventory.md` | 8 | `source_equation_inventory_review.md`; `claude_substrate_review.md` | resolves | PASS |
| notation_id | `source_grounded_notation_contract.md` | 31 | `notation_provenance_review.md`; `claude_substrate_review.md` | resolves | PASS |
| derivation_obligation_id | `derivation_obligation_ledger.md` | 8 | `derivation_obligation_review.md`; `baseline_derivation_notes.md` | resolves complete for displayed equations | PASS |
| foundation_equation_id | `foundation_chapters.tex` / alignment matrix | 8 | this audit | resolves | PASS |
| code_alignment_id | alignment matrix | 8 | this audit | resolves | PASS |

## Displayed Equation Linkage Verdict

| measure | value | required | pass_fail | evidence |
| --- | ---: | ---: | --- | --- |
| displayed equations counted | 8 | report | PASS | `foundation_chapters.tex` |
| displayed equations with accepted substrate ID resolution | 8/8 | 100% | PASS | alignment matrix |
| displayed equations with source-and-derivation linkage | 8/8 | 100% | PASS | alignment matrix |
| displayed equations with visible source references | 8/8 | 100% | PASS | `foundation_chapters.tex` |
| displayed equations with code alignment or accepted certificate | 8/8 | 100% when relevant | PASS | CB-001-CB-008 |

## Gold-Standard Comparator Scoring

| dimension | comparator requirement | artifact evidence | pass_fail |
| --- | --- | --- | --- |
| citation density | adjacent source rows/equations | 8/8 equations have visible source references | PASS |
| derivation density | derivation ID/status per displayed equation | 8/8 complete displayed derivation rows | PASS |
| notation provenance visibility | notation IDs visible | metadata and alignment matrix | PASS |
| source-equation traceability | inventory row per equation | A001-A008 | PASS |
| code correspondence | code block or certificate | CB-001-CB-008 plus no-run certificate | PASS |
| reader-facing motivation | baseline first, BGS as extension | Sections 1 and 5 of chapter | PASS |

## Regression Fixture Rejection Mapping

| fixture_path | NC failures observed | source/derivation linkage verdict | required verdict | actual verdict |
| --- | --- | --- | --- | --- |
| `docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex` | fails NC01-NC09 under v3/v4 audit | fail | REJECT | REJECT |
| `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex` | fails NC01-NC09 and depends on failed foundation | fail | REJECT | REJECT |

## Remaining Risks

- External OccBin/Sims-Wu/SW sources were inspected through live URLs or `/tmp` PDFs; a durable
  source cache would strengthen reproducibility.
- The baseline is intentionally narrow. It is not a complete derivation of BGS banking or
  medium-scale habit dynamics.
- No local baseline `.mod` was created or run.
- Claude foundation reviews are still required before Stage 4.

## Readiness Label

```text
partial_foundation_package_candidate_pending_claude_reviews
```
