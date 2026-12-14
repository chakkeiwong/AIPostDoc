# Stage 3 Prose Authorization Gate

Date: 2026-05-25

Purpose: close the narrow authorization gap between the accepted Stage 2 substrate review and the
creation of `foundation_chapters.tex`.

Authority status: live approval surface for limited baseline prose only. It does not authorize BGS
banking/QE/habit derivations, Snapshot 07, thesis progress, or local executable claims.

## Authorization Verdict

Verdict:

```text
LIMITED_BASELINE_PROSE_AUTHORIZED_FOR_FEQ_NK_002_THROUGH_FEQ_NK_009
```

Reason:

- Claude accepted the Stage 2 substrate in `claude_substrate_review.md`.
- After that review, `baseline_derivation_notes.md` completed DER-002 through DER-009.
- `derivation_obligation_ledger.md` now marks only FEQ-NK-002 through FEQ-NK-009 complete for
  display.
- `foundation_chapters.tex` displays only FEQ-NK-002 through FEQ-NK-009.
- Extension rows DER-010 through DER-024 remain pending or blocked and are not displayed as solved
  equations.

## NC01-NC10 Negative-Control Checklist

| check_id | required check | artifact_under_review_status | evidence_location | pass_fail |
| --- | --- | --- | --- | --- |
| NC01 | every displayed equation has a LaTeX `\label` | 8/8 | `foundation_chapters.tex` | PASS |
| NC02 | every nontrivial displayed equation has adjacent visible citation/source reference | 8/8 | `foundation_chapters.tex`, `\sourceref` before each equation | PASS |
| NC03 | every displayed equation exposes `foundation_equation_id` | 8/8 | metadata blocks | PASS |
| NC04 | every displayed equation exposes resolving `source_id` | 8/8 | metadata blocks | PASS |
| NC05 | every displayed equation resolves to `source_equation_id` | 8/8 | metadata blocks | PASS |
| NC06 | every nontrivial symbol resolves to `notation_id` | 8/8 | metadata blocks and alignment matrix | PASS |
| NC07 | every displayed equation resolves to `derivation_obligation_id` | 8/8 | DER-002 through DER-009 | PASS |
| NC08 | every code-relevant equation resolves to `code_alignment_id` or accepted certificate | 8/8 | CB-001 through CB-008 | PASS |
| NC09 | accepted substrate review artifacts are present | yes | Stage 2 reviews plus `claude_substrate_review.md` | PASS |
| NC10 | no generic textbook paraphrase without source grounding | yes | visible source references and equation IDs | PASS |

## Accepted Substrate ID Resolution

| id_class | required_source_artifact | count_referenced_in_artifact | accepted_review_artifact | resolution_status | pass_fail |
| --- | --- | ---: | --- | --- | --- |
| source_id | `canonical_source_registry.md` | 3 | `canonical_source_registry_review.md`; `claude_substrate_review.md` | resolves | PASS |
| code_source_id/code_block_id | `executable_code_registry.md` | 8 | `executable_code_registry_review.md`; `claude_substrate_review.md` | resolves | PASS |
| primary_foundation_id | `selected_primary_foundation.md` | 1 | `primary_foundation_selection_review.md`; `claude_substrate_review.md` | resolves | PASS |
| source_equation_id | `source_equation_inventory.md` | 8 | `source_equation_inventory_review.md`; `claude_substrate_review.md` | resolves | PASS |
| notation_id | `source_grounded_notation_contract.md` | 31 | `notation_provenance_review.md`; `claude_substrate_review.md` | resolves | PASS |
| derivation_obligation_id | `derivation_obligation_ledger.md` | 8 | `derivation_obligation_review.md`; `baseline_derivation_notes.md` | complete for displayed equations | PASS |
| foundation_equation_id | `foundation_chapters.tex` / alignment matrix | 8 | this gate | resolves | PASS |
| code_alignment_id | alignment matrix | 8 | this gate | resolves | PASS |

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
| citation density | adjacent source rows/equations | source reference before each displayed equation | PASS |
| derivation density | complete derivation row for displayed equations | DER-002 through DER-009 complete | PASS |
| notation provenance visibility | notation IDs visible | metadata blocks | PASS |
| source-equation traceability | trace to inventory | A001-A008 | PASS |
| code correspondence | code block/certificate | CB-001-CB-008 | PASS |
| reader-facing motivation | baseline before BGS | chapter sections 1 and 5 | PASS |

## Regression Fixture Rejection Mapping

| fixture_path | NC failures observed | source/derivation linkage verdict | required verdict | actual verdict |
| --- | --- | --- | --- | --- |
| `docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex` | lacks required labels/source refs/IDs/derivation/code metadata under v3/v4 audit | fail | REJECT | REJECT |
| `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex` | lacks required labels/source refs/IDs/derivation/code metadata and depends on failed foundation | fail | REJECT | REJECT |

## Explicit Non-Authorizations

This gate does not authorize:

- DER-010 through DER-024 as completed derivations;
- BGS habit or banking equations as solved;
- Snapshot 07 writing;
- thesis progress claims;
- executable baseline claims.
