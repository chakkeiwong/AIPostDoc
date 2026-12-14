# Foundation-To-Snapshot 07 v2 Integration Matrix

Date: 2026-05-25

Authority status: approval-capable only because this live artifact contains filled rows below. It
does not delegate authority to another checklist.

## Integration Rows

| item_id | foundation_or_extension_id | snapshot_location | source_id | source_equation_id | notation_ids | derivation_obligation_id | code_alignment_id_or_certificate | status | reader-facing use |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S07-A001 | FEQ-NK-002 | Ch. 1, Intertemporal Demand | SRC-001,SRC-002 | SEQ-002 | NOT-001,NOT-004,NOT-005,NOT-006 | DER-002 | CB-001 | accepted foundation | Opens thesis math with Euler spine. |
| S07-A002 | FEQ-NK-003 | Ch. 1, Nominal Rigidity | SRC-002 | SEQ-003 | NOT-007,NOT-008,NOT-009,NOT-010 | DER-003 | CB-002 | accepted foundation | Anchors price/wage extension discussion. |
| S07-A003 | FEQ-NK-004 | Ch. 1, Notional Policy | SRC-001,SRC-002 | SEQ-004 | NOT-005,NOT-007,NOT-011,NOT-012,NOT-013 | DER-004 | CB-003 | accepted foundation | Defines notional-rate object before BGS policy. |
| S07-A004 | FEQ-NK-005 | Ch. 1, Slack Regime | SRC-001,SRC-002 | SEQ-005 | NOT-005,NOT-012 | DER-005 | CB-004 | accepted foundation | Separates actual and notional rate in slack state. |
| S07-A005 | FEQ-NK-006 | Ch. 1, Binding Regime | SRC-001,SRC-002 | SEQ-006 | NOT-005,NOT-012,NOT-014 | DER-006 | CB-005 | accepted foundation | Defines lower-bound semantics. |
| S07-A006 | FEQ-NK-007 | Ch. 1, OccBin Regimes | SRC-001,SRC-002 | SEQ-007 | NOT-005,NOT-012,NOT-014,NOT-015 | DER-007 | CB-006 | accepted foundation | Anchors BGS OBC and pydsge constraint discussion. |
| S07-A007 | FEQ-NK-008 | Ch. 1, Real-Side Closure | SRC-002 | SEQ-008 | NOT-016,NOT-017,NOT-018,NOT-019 | DER-008 | CB-007 | accepted foundation | Anchors real-side extension evidence. |
| S07-A008 | FEQ-NK-009 | Ch. 1, Real-Side Closure | SRC-002 | SEQ-009 | NOT-011,NOT-018,NOT-020,NOT-021 | DER-009 | CB-008 | accepted foundation | Anchors production and capital discussion. |
| S07-E001 | FEQ-BGS-002 | Ch. 2, Policy Rule Extension | SRC-005 | SEQ-020 | NOT-005,NOT-007,NOT-011,NOT-012,NOT-014,NOT-037 | DER-020 | CB-009,CB-010 | source mapping complete; runtime semantics not certified | Frames BGS policy as richer notional rule plus lower bound. |
| S07-E002 | FEQ-BGS-004-005 | Ch. 2, QE Quantity Rules | SRC-005,SRC-003 | SEQ-022,SEQ-023 | NOT-005,NOT-012,NOT-025,NOT-026,NOT-028,NOT-029 | DER-022,DER-023 | CB-012 | source/code mapping complete with coefficient caveat | Separates QE quantities from ZLB equation. |
| S07-E003 | FEQ-BGS-006 | Ch. 2, Banking Block | SRC-005 | SEQ-024 | NOT-024,NOT-026,NOT-040,NOT-041,NOT-042 | DER-024 | CODE-003 | blocked extension | Displays banking balance-sheet witness without claiming full derivation. |
| S07-E004 | FEQ-SW-BGS-HH | Ch. 3, Household Habit | SRC-004,SRC-005 | SEQ-016,SEQ-019 | NOT-001,NOT-004,NOT-005,NOT-007,NOT-031,NOT-036 | DER-016,DER-019 | CODE-003 | blocked extension | Places C.52/C.57 habit evidence downstream of Euler spine. |

## NC01-NC10 Negative-Control Checklist

| check_id | required check | artifact_under_review_status | evidence_location | pass_fail |
| --- | --- | --- | --- | --- |
| NC01 | every displayed equation has a LaTeX `\label` | 12/12 | `thesis_snapshot_07.tex` labels `eq:s07-*` | PASS |
| NC02 | every nontrivial displayed equation has adjacent visible citation/source reference | 12/12 | `\sourceref{...}` before every display | PASS |
| NC03 | every displayed equation exposes `foundation_equation_id` | 12/12 | `\eqmetadata{...}` blocks | PASS |
| NC04 | every displayed equation exposes resolving `source_id` | 12/12 | metadata and rows above | PASS |
| NC05 | every displayed equation resolves to `source_equation_id` | 12/12 | metadata and rows above | PASS |
| NC06 | every nontrivial symbol resolves to `notation_id` | 12/12 equation rows list notation IDs | metadata and rows above | PASS |
| NC07 | every displayed equation resolves to `derivation_obligation_id` | 12/12 | metadata and rows above | PASS |
| NC08 | every code-relevant equation resolves to `code_alignment_id` or accepted certificate | 12/12 | CB/CODE rows above | PASS |
| NC09 | accepted substrate review artifacts are present | present | Stage 2/3 foundation package and Claude acceptance | PASS |
| NC10 | no generic textbook paraphrase without source grounding | no unsupported displayed equations | Ch. 1-3 source refs and metadata | PASS |

## Accepted Substrate ID Resolution

| id_class | required_source_artifact | count_referenced | accepted_review_artifact | resolution_status | pass_fail |
| --- | --- | ---: | --- | --- | --- |
| source_id | foundation `canonical_source_registry.md` | 5 source IDs | foundation substrate reviews and `claude_substrate_review.md` | resolves | PASS |
| source_equation_id | foundation `source_equation_inventory.md` | 14 source-equation references | `source_equation_inventory_review.md` and Claude substrate review | resolves | PASS |
| notation_id | foundation `source_grounded_notation_contract.md` | 42 notation IDs available; displayed rows reference accepted IDs | `notation_provenance_review.md` | resolves | PASS |
| derivation_obligation_id | foundation `derivation_obligation_ledger.md` | 14 derivation references | `derivation_obligation_review.md`, `baseline_derivation_notes.md`, `round_02_claude_derivation_closure_review.md` | resolves with complete/source-mapped/blocked statuses | PASS |
| code_alignment_id | foundation code registry and alignment matrix | CB-001 through CB-012 and CODE-003 | `executable_code_registry_review.md`, foundation alignment matrix | resolves | PASS |

## Displayed Equation Linkage Verdict

| measure | value | required | pass_fail | evidence |
| --- | ---: | ---: | --- | --- |
| displayed equations counted | 12 | report | PASS | `thesis_snapshot_07.tex` |
| displayed equations with accepted substrate ID resolution | 12/12 | 100% | PASS | rows above |
| displayed equations with source-and-derivation linkage | 12/12 | 100% | PASS | rows above |
| displayed equations with visible source references | 12/12 | 100% | PASS | TeX source |
| displayed equations with code alignment or certificate | 12/12 | 100% when relevant | PASS | rows above |

## Gold-Standard Comparator Scoring

| dimension | comparator requirement | artifact evidence | score | pass_fail |
| --- | --- | --- | --- | --- |
| citation density | source anchors around displayed equations | 12/12 displays have visible source refs; bibliography present | 1 | PASS |
| derivation density | displayed equations have derivation IDs/statuses | 12/12; policy/QE source-mapped and habit/banking blocked | 1 | PASS |
| notation provenance visibility | notation IDs visible | all displayed equations list notation IDs | 1 | PASS |
| source-equation traceability | every display resolves to source inventory | rows above | 1 | PASS |
| code correspondence | code/certificate mapping present | CB/CODE rows above | 1 | PASS |
| reader-facing motivation | baseline before BGS extensions | Ch. 1 precedes BGS Ch. 2-5 | 1 | PASS |

## Regression Fixture Rejection Mapping

| fixture_path | NC failures observed | source/derivation linkage verdict | required verdict | actual verdict |
| --- | --- | --- | --- | --- |
| `docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex` | lacks required equation-level labels, visible refs, IDs, derivation obligations, and code alignment metadata | fail | REJECT | REJECT |
| `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex` | lacks required equation-level labels, visible refs, IDs, derivation obligations, code alignment metadata, and depends on failed foundation | fail | REJECT | REJECT |
