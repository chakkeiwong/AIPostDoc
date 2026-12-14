# Snapshot 07 v2 Source-LaTeX-Code Alignment Audit

Date: 2026-05-25

Verdict:

```text
PASS_FOR_FOUNDATION_PLUS_EXTENSION_SNAPSHOT_WITH_BLOCKED_BGS_DERIVATIONS_DISCLOSED
```

Scope: `thesis_snapshot_07.tex`

## Displayed Equation Audit

| tex_label | foundation_equation_id | source_equation_id | derivation_status | code_alignment_status | verdict |
| --- | --- | --- | --- | --- | --- |
| `eq:s07-feq-nk-002` | FEQ-NK-002 | SEQ-002 | complete | CB-001 cited not run | PASS |
| `eq:s07-feq-nk-003` | FEQ-NK-003 | SEQ-003 | complete | CB-002 cited not run | PASS |
| `eq:s07-feq-nk-004` | FEQ-NK-004 | SEQ-004 | complete | CB-003 cited not run | PASS |
| `eq:s07-feq-nk-005` | FEQ-NK-005 | SEQ-005 | complete | CB-004 cited not run | PASS |
| `eq:s07-feq-nk-006` | FEQ-NK-006 | SEQ-006 | complete | CB-005 cited not run | PASS |
| `eq:s07-feq-nk-007` | FEQ-NK-007 | SEQ-007 | complete | CB-006 cited not run | PASS |
| `eq:s07-feq-nk-008` | FEQ-NK-008 | SEQ-008 | complete | CB-007 cited not run | PASS |
| `eq:s07-feq-nk-009` | FEQ-NK-009 | SEQ-009 | complete | CB-008 cited not run | PASS |
| `eq:s07-feq-bgs-002` | FEQ-BGS-002 | SEQ-020 | complete_for_source_to_foundation_mapping | CB-009/CB-010 project witness cited not run | PASS_AS_SOURCE_MAPPED_EXTENSION |
| `eq:s07-feq-bgs-004` | FEQ-BGS-004-005 | SEQ-022/SEQ-023 | complete_for_source_to_code_mapping / complete_for_source_to_foundation_mapping_with_code_caveat | CB-012 project witness cited not run | PASS_AS_SOURCE_MAPPED_EXTENSION_WITH_CODE_CAVEAT |
| `eq:s07-feq-bgs-006` | FEQ-BGS-006 | SEQ-024 | blocked | CODE-003 project witness cited not run | PASS_AS_BLOCKED_EXTENSION |
| `eq:s07-feq-habit-extension` | FEQ-SW-BGS-HH | SEQ-016/SEQ-019 | blocked | CODE-003 project witness cited not run | PASS_AS_BLOCKED_EXTENSION |

No displayed equation is unlinked. No BGS extension equation is presented as solved.

## NC01-NC10 Negative-Control Checklist

| check_id | required check | artifact_under_review_status | evidence_location | pass_fail |
| --- | --- | --- | --- | --- |
| NC01 | every displayed equation has a LaTeX `\label` | 12/12 | TeX labels listed above | PASS |
| NC02 | every nontrivial displayed equation has adjacent visible citation/source reference | 12/12 | `\sourceref` blocks | PASS |
| NC03 | every displayed equation exposes `foundation_equation_id` | 12/12 | metadata blocks | PASS |
| NC04 | every displayed equation exposes resolving `source_id` | 12/12 | metadata blocks | PASS |
| NC05 | every displayed equation resolves to `source_equation_id` | 12/12 | metadata blocks | PASS |
| NC06 | every nontrivial symbol resolves to `notation_id` | 12/12 | metadata blocks | PASS |
| NC07 | every displayed equation resolves to `derivation_obligation_id` | 12/12 | metadata blocks | PASS |
| NC08 | every code-relevant equation resolves to `code_alignment_id` or accepted certificate | 12/12 | metadata blocks | PASS |
| NC09 | accepted substrate review artifacts are present | present | BGS foundation v2 Stage 2/3 reviews | PASS |
| NC10 | no generic textbook paraphrase without source grounding | no unsupported displays | TeX and matrix | PASS |

## Accepted Substrate ID Resolution

| id_class | required_source_artifact | count | accepted_review_artifact | resolution_status | pass_fail |
| --- | --- | ---: | --- | --- | --- |
| source_equation_id | foundation `source_equation_inventory.md` | 14 | accepted Stage 2 substrate | resolves | PASS |
| notation_id | foundation `source_grounded_notation_contract.md` | all displayed rows | accepted Stage 2 substrate | resolves | PASS |
| derivation_obligation_id | foundation `derivation_obligation_ledger.md` | 14 | accepted Stage 2/3 records | resolves | PASS |
| code_alignment_id | foundation code registry/alignment matrix | 12 display rows | accepted code registry review | resolves | PASS |

## Displayed Equation Linkage Verdict

| measure | value | required | pass_fail |
| --- | ---: | ---: | --- |
| displayed equations counted | 12 | report | PASS |
| source-and-derivation linked | 12/12 | 100% | PASS |
| visible source anchored | 12/12 | 100% | PASS |
| code-aligned or certificated | 12/12 | 100% when relevant | PASS |

## Gold-Standard Comparator Scoring

| dimension | evidence | score | pass_fail |
| --- | --- | --- | --- |
| citation density | 12 visible source refs plus bibliography | 1 | PASS |
| derivation density | 12 derivation IDs/statuses | 1 | PASS |
| notation provenance visibility | notation IDs on every display | 1 | PASS |
| source-equation traceability | all displays map to source inventory | 1 | PASS |
| code correspondence | all displays map to CB/CODE row | 1 | PASS |
| reader-facing motivation | thesis begins with baseline, then extensions | 1 | PASS |

## Regression Fixture Rejection Mapping

| fixture_path | NC failures observed | source/derivation linkage verdict | required verdict | actual verdict |
| --- | --- | --- | --- | --- |
| `docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex` | no live equation metadata/schema | fail | REJECT | REJECT |
| `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex` | no live equation metadata/schema and failed foundation dependency | fail | REJECT | REJECT |
