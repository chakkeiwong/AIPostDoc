# Scholarly Foundation Chapter Review

Date: 2026-05-25

Review target: `scholarly_foundation_chapter_review`

Artifact under review: `foundation_chapters.tex` and `foundation_chapters.pdf`

Foundation package path: `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/`

Required substrate reviews accepted? yes, for Stage 2 substrate; limited baseline prose authorized
by `stage3_prose_authorization_gate.md`.

Gold-standard comparator path: `gold_standard_foundation_chapter_comparator.md`

Verdict: ACCEPT_LOCAL_PENDING_EXTERNAL_CLAUDE

## Invalid-To-Run Gate

All referenced `source_equation_id`, `notation_id`, `derivation_obligation_id`, and
`code_alignment_id` rows exist in accepted substrate artifacts for displayed equations FEQ-NK-002
through FEQ-NK-009.

## Gold-Standard Comparator Scoring

| dimension | comparator requirement | artifact evidence | score | pass_fail |
| --- | --- | --- | --- | --- |
| citation density | source row/equation adjacent to mechanisms | visible source reference before each displayed equation | 1 | PASS |
| derivation density | derivation ID/status per displayed equation | DER-002 through DER-009 complete | 1 | PASS |
| notation provenance visibility | notation IDs visible | metadata blocks and alignment matrix | 1 | PASS |
| source-equation traceability | every displayed equation to inventory | FEQ-NK-002 through FEQ-NK-009 map to SEQ-002 through SEQ-009 | 1 | PASS |
| code correspondence | code row/certificate | CB-001 through CB-008; no-run certificate | 1 | PASS |
| reader-facing motivation | baseline first, BGS extension later | Sections 1 and 5 keep BGS as mapped extension/gap | 1 | PASS |

## Equation Linkage Table

| foundation_equation_id | tex_label | visible_source_reference | source_id | source_equation_id | notation_ids | derivation_obligation_id | code_alignment_id_or_certificate | accepted_substrate_resolution | pass_fail |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| FEQ-NK-002 | `eq:feq-nk-002` | yes | SRC-001,SRC-002 | SEQ-002 | NOT-001,NOT-004,NOT-005,NOT-006 | DER-002 | CB-001 | yes | PASS |
| FEQ-NK-003 | `eq:feq-nk-003` | yes | SRC-002 | SEQ-003 | NOT-007,NOT-008,NOT-009,NOT-010 | DER-003 | CB-002 | yes | PASS |
| FEQ-NK-004 | `eq:feq-nk-004` | yes | SRC-001,SRC-002 | SEQ-004 | NOT-005,NOT-007,NOT-011,NOT-012,NOT-013 | DER-004 | CB-003 | yes | PASS |
| FEQ-NK-005 | `eq:feq-nk-005` | yes | SRC-001,SRC-002 | SEQ-005 | NOT-005,NOT-012 | DER-005 | CB-004 | yes | PASS |
| FEQ-NK-006 | `eq:feq-nk-006` | yes | SRC-001,SRC-002 | SEQ-006 | NOT-005,NOT-012,NOT-014 | DER-006 | CB-005 | yes | PASS |
| FEQ-NK-007 | `eq:feq-nk-007` | yes | SRC-001,SRC-002 | SEQ-007 | NOT-005,NOT-012,NOT-014,NOT-015 | DER-007 | CB-006 | yes | PASS |
| FEQ-NK-008 | `eq:feq-nk-008` | yes | SRC-002 | SEQ-008 | NOT-016,NOT-017,NOT-018,NOT-019 | DER-008 | CB-007 | yes | PASS |
| FEQ-NK-009 | `eq:feq-nk-009` | yes | SRC-002 | SEQ-009 | NOT-011,NOT-018,NOT-020,NOT-021 | DER-009 | CB-008 | yes | PASS |

## NC01-NC10 Negative-Control Checklist

| check_id | required check | artifact_under_review_status | evidence_location | pass_fail |
| --- | --- | --- | --- | --- |
| NC01 | every displayed equation has a LaTeX `\label` | 8/8 | `foundation_chapters.tex` | PASS |
| NC02 | every nontrivial displayed equation has adjacent visible citation/source reference | 8/8 | source refs before equations | PASS |
| NC03 | every displayed equation exposes `foundation_equation_id` | 8/8 | metadata blocks | PASS |
| NC04 | every displayed equation exposes resolving `source_id` | 8/8 | metadata blocks | PASS |
| NC05 | every displayed equation resolves to `source_equation_id` | 8/8 | metadata blocks | PASS |
| NC06 | every nontrivial symbol resolves to `notation_id` | 8/8 | metadata blocks | PASS |
| NC07 | every displayed equation resolves to `derivation_obligation_id` | 8/8 | metadata blocks | PASS |
| NC08 | every code-relevant equation resolves to `code_alignment_id` or accepted certificate | 8/8 | metadata blocks | PASS |
| NC09 | accepted substrate review artifacts are present | yes | Stage 2 reviews, Claude substrate review, Stage 3 gate | PASS |
| NC10 | no generic textbook paraphrase without source grounding | yes | source-grounded sections | PASS |

## Regression Fixture Rejection Mapping

| fixture_path | NC failures observed | source/derivation linkage verdict | required verdict | actual verdict |
| --- | --- | --- | --- | --- |
| `docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex` | no visible equation-level metadata/source/derivation/code IDs | fail | REJECT | REJECT |
| `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex` | no visible equation-level metadata/source/derivation/code IDs and depends on failed foundation | fail | REJECT | REJECT |
