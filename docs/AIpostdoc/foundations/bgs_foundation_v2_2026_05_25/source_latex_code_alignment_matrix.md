# BGS Foundation v2 Source-LaTeX-Code Alignment Matrix

Date: 2026-05-25

Project: BGS foundation v2

Foundation package path: `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/`

Canonical foundation choice: PF-001

`foundation_chapters.tex` path: `foundation_chapters.tex`

`foundation_chapters.pdf` path: `foundation_chapters.pdf`, if build succeeds

`baseline_model.mod` path or certificate path: `no_mod_foundation_certificate.md`

Authority status: approval-capable only with filled rows below. This live matrix does not delegate
authority to another checklist.

## Alignment Matrix

| item_id | foundation_equation_id | tex_label | source_id | source_equation_id | canonical_claim_or_equation | notation_ids | derivation_obligation_id | foundation_chapter_location | latex_explanation_status | code_alignment_id_or_certificate | code_or_mod_location | code_mapping_status | project_extension_or_gap | reviewer_notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A001 | FEQ-NK-002 | `eq:feq-nk-002` | SRC-001,SRC-002 | SEQ-002 | household/bond Euler condition | NOT-001, NOT-004, NOT-005, NOT-006 | DER-002 | Section 2.1 | explained | CB-001 | `dnk.mod` equation 2 | mapped_to_external_code | BGS C.52 extension gap via SEQ-019 | Baseline only. |
| A002 | FEQ-NK-003 | `eq:feq-nk-003` | SRC-002 | SEQ-003 | NK Phillips curve | NOT-007, NOT-008, NOT-009, NOT-010 | DER-003 | Section 2.2 | explained | CB-002 | `dnk.mod` equation 8 | mapped_to_external_code | SW/BGS price block extension | Code omits explicit shock in displayed inspected line. |
| A003 | FEQ-NK-004 | `eq:feq-nk-004` | SRC-001,SRC-002 | SEQ-004 | notional Taylor rule | NOT-005, NOT-007, NOT-011, NOT-012, NOT-013 | DER-004 | Section 2.3 | explained | CB-003 | `dnk.mod` equation 10 | mapped_to_external_code | BGS policy extension via SEQ-020 | Code smoothing caveat. |
| A004 | FEQ-NK-005 | `eq:feq-nk-005` | SRC-001,SRC-002 | SEQ-005 | slack regime rate equality | NOT-005, NOT-012 | DER-005 | Section 3.1 | explained | CB-004 | `dnk.mod` `r=rnot` | mapped_to_external_code | BGS actual/notional mapping | Baseline only. |
| A005 | FEQ-NK-006 | `eq:feq-nk-006` | SRC-001,SRC-002 | SEQ-006 | gross lower-bound max rule | NOT-005, NOT-012, NOT-014 | DER-006 | Section 3.2 | explained | CB-005 | `dnk_zlb.mod` `r=0` | mapped_to_external_code | BGS C.40/C.80 mapping | Gross-to-log caveat. |
| A006 | FEQ-NK-007 | `eq:feq-nk-007` | SRC-001,SRC-002 | SEQ-007 | OBC two-regime selection | NOT-005, NOT-012, NOT-014, NOT-015 | DER-007 | Section 3.3 | explained | CB-006 | `runsim_dnk.m` constraints | mapped_to_external_code | BGS pydsge constraint mapping | No pydsge run. |
| A007 | FEQ-NK-008 | `eq:feq-nk-008` | SRC-002 | SEQ-008 | resource/budget relation | NOT-016, NOT-017, NOT-018, NOT-019 | DER-008 | Section 4 | explained | CB-007 | `dnk.mod` equation 1 | mapped_to_external_code | SW/BGS real-side extension | Source-level, not simplified. |
| A008 | FEQ-NK-009 | `eq:feq-nk-009` | SRC-002 | SEQ-009 | production function | NOT-011, NOT-018, NOT-020, NOT-021 | DER-009 | Section 4 | explained | CB-008 | `dnk.mod` equations 5-7 | mapped_to_external_code | SW/BGS production extension | Baseline only. |

## Required Coverage Floors

| floor | measured_value | pass_fail | evidence |
| --- | --- | --- | --- |
| canonical equations/claims explained in LaTeX >= 80% | 8/9 primary rows displayed or explained; SEQ-001 not displayed by design | PASS | A001-A008 plus prose boundary for SEQ-001 |
| canonical equations/claims mapped to code >= 70%, or valid certificate | 8/8 displayed equations mapped to code blocks | PASS | CB-001-CB-008 |
| notation symbols mapped to sources >= 90% | 42/42 notation rows mapped | PASS | `source_grounded_notation_contract.md` |
| project-specific active claims mapped to foundation >= 80% | 6/6 mapped or explicit gaps | PASS | `project_extension_map.md` |
| displayed equations with `source_equation_id` = 100% | 8/8 | PASS | A001-A008 |
| displayed equations with `derivation_obligation_id` = 100% | 8/8 | PASS | A001-A008 |
| displayed equations with `code_alignment_id` or accepted certificate = 100% when relevant | 8/8 | PASS | A001-A008 |

## NC01-NC10 Negative-Control Checklist

| check_id | required check | artifact_under_review_status | evidence_location | pass_fail |
| --- | --- | --- | --- | --- |
| NC01 | every displayed equation has a LaTeX `\label` | 8/8 labels present | `foundation_chapters.tex`, labels `eq:feq-nk-002` through `eq:feq-nk-009` | PASS |
| NC02 | every nontrivial displayed equation has adjacent visible citation/source reference | 8/8 | `\sourceref{...}` before each equation | PASS |
| NC03 | every displayed equation exposes `foundation_equation_id` | 8/8 | metadata before each equation | PASS |
| NC04 | every displayed equation exposes resolving `source_id` | 8/8 | metadata and A001-A008 | PASS |
| NC05 | every displayed equation resolves to `source_equation_id` | 8/8 | metadata and A001-A008 | PASS |
| NC06 | every nontrivial symbol resolves to `notation_id` | 8/8 equation rows list notation IDs | metadata and A001-A008 | PASS |
| NC07 | every displayed equation resolves to `derivation_obligation_id` | 8/8 | metadata and A001-A008 | PASS |
| NC08 | every code-relevant equation resolves to `code_alignment_id` or accepted certificate | 8/8 | CB-001-CB-008 | PASS |
| NC09 | accepted substrate review artifacts are present | present | Stage 2 review files plus `claude_substrate_review.md` | PASS |
| NC10 | no generic textbook paraphrase without source grounding | no displayed generic equations; prose references source rows | `foundation_chapters.tex` Sections 1-5 | PASS |

## Accepted Substrate ID Resolution

| id_class | required_source_artifact | count_referenced_in_artifact | accepted_review_artifact | resolution_status | pass_fail |
| --- | --- | ---: | --- | --- | --- |
| source_id | `canonical_source_registry.md` | 3 displayed source IDs | `canonical_source_registry_review.md`; `claude_substrate_review.md` | resolves | PASS |
| code_source_id/code_block_id | `executable_code_registry.md` | 8 code block IDs | `executable_code_registry_review.md`; `claude_substrate_review.md` | resolves | PASS |
| primary_foundation_id | `selected_primary_foundation.md` | 1 | `primary_foundation_selection_review.md`; `claude_substrate_review.md` | resolves | PASS |
| source_equation_id | `source_equation_inventory.md` | 8 | `source_equation_inventory_review.md`; `claude_substrate_review.md` | resolves | PASS |
| notation_id | `source_grounded_notation_contract.md` | 31 IDs across displayed equations | `notation_provenance_review.md`; `claude_substrate_review.md` | resolves | PASS |
| derivation_obligation_id | `derivation_obligation_ledger.md` | 8 | `derivation_obligation_review.md`; `baseline_derivation_notes.md` | resolves to complete rows | PASS |
| foundation_equation_id | `foundation_chapters.tex` and this matrix | 8 | pending foundation reviews | resolves in live matrix | PASS |
| code_alignment_id | this matrix / `executable_code_registry.md` | 8 | pending fake-work review | resolves to CB rows | PASS |

## Displayed Equation Linkage Verdict

| measure | value | required | pass_fail | evidence |
| --- | ---: | ---: | --- | --- |
| displayed equations counted | 8 | report | PASS | `foundation_chapters.tex` |
| displayed equations with accepted substrate ID resolution | 8/8 | 100% | PASS | A001-A008 |
| displayed equations with source-and-derivation linkage | 8/8 | 100% | PASS | A001-A008 |
| displayed equations with visible source references | 8/8 | 100% | PASS | `\sourceref` blocks |
| displayed equations with code alignment or accepted certificate | 8/8 | 100% when relevant | PASS | CB-001-CB-008 |

## Gold-Standard Comparator Scoring

| dimension | comparator requirement | artifact evidence | score | pass_fail |
| --- | --- | --- | --- | --- |
| citation density | mechanism sections cite source rows/equations | visible source refs before every displayed equation | 1 | PASS |
| derivation density | every displayed equation has derivation ID/status | metadata and DER-002-DER-009 complete rows | 1 | PASS |
| notation provenance visibility | first equation uses notation IDs | every displayed row lists notation IDs | 1 | PASS |
| source-equation traceability | every displayed equation resolves to inventory | A001-A008 | 1 | PASS |
| code correspondence | every displayed equation maps to code/certificate | CB-001-CB-008 | 1 | PASS |
| reader-facing motivation | baseline before BGS extensions | Sections 1 and 5 frame BGS as extension/gap | 1 | PASS |

## Regression Fixture Rejection Mapping

| fixture_path | NC failures observed | source/derivation linkage verdict | required verdict | actual verdict |
| --- | --- | --- | --- | --- |
| `docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex` | lacks equation labels, visible source references, IDs, derivation obligations, and code alignment metadata per v3/v4 audit | fail | REJECT | REJECT |
| `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex` | lacks equation labels, visible source references, IDs, derivation obligations, and code alignment metadata per v3/v4 audit | fail | REJECT | REJECT |

## Fail-Closed Conditions

Code/model artifacts without source-to-LaTeX alignment fail. LaTeX chapters without code/model
alignment fail when code is relevant. BGS extension equations with pending/blocked derivations are
not displayed and remain gaps.
