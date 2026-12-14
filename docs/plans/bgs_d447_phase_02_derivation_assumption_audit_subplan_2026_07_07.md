# BGS D447 Phase 02 Subplan: Derivation And Assumption Audit

Date: 2026-07-07

Status: `DRAFT_UNDER_REVIEW`

## Phase Objective

Use MathDevMCP to diagnose missing derivation steps, hidden assumptions, and
unsupported claim classifications in the high-stakes target set from Phase 1.

## Entry Conditions Inherited From Previous Phase

- Phase 1 inventory exists and identifies high-stakes labels/claims.
- Phase 1 result explains target coverage.

## Required Artifacts

- `docs/AIpostdoc/finalBGS/d447_derivation_audit_report.md`
- `docs/AIpostdoc/finalBGS/d447_assumption_and_claim_support_audit.md`
- `docs/AIpostdoc/finalBGS/d447_repair_queue.tsv`
- `docs/plans/bgs_d447_phase_02_derivation_assumption_audit_result_2026_07_07.md`

## Required Checks, Tests, Reviews

- Run `audit_derivation_label` for prioritized equation labels where supported.
- Run `audit_and_propose_derivations` for labels or targets with derivation gaps.
- Run `audit_and_propose_assumptions` for final claims and boundary statements.
- Run `classify_math_claim` on high-stakes verdict sentences.
- Run `literature_local_audit` only with explicitly supplied theorem/source and
  local assumptions; do not invent paper facts.
- Review the repair queue for actionability and nonclaim boundaries.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Which high-stakes derivations and claims need repair, downgrade, or clearer assumptions? |
| Baseline/comparator | Phase 1 target list and D446 report text. |
| Primary criterion | Every prioritized high-stakes target receives a diagnostic status and either a repair action, no-action reason, or explicit nonclaim/downgrade recommendation. |
| Veto diagnostics | Tool output is promoted to proof; assumptions are invented without provenance; high-stakes targets are left unaudited; repair queue lacks TeX-actionable items. |
| Explanatory diagnostics | Number of labels audited, number of repair candidates, claim classification distribution. |
| Not concluded | No repair is applied yet; no final document improvement until Phase 4/5. |

## Forbidden Claims And Actions

- Do not claim derivation closure from diagnostic output alone.
- Do not accuse the paper of error without source/derivation evidence.
- Do not modify source model/code files.
- Do not use literature_local_audit with unsourced theorem assumptions.

## Exact Next-Phase Handoff Conditions

Advance to Phase 3 if:

- derivation/assumption audit artifacts exist;
- repair queue separates TeX repairs, code-alignment repairs, and non-actionable
  limitations;
- result records all high-stakes targets as audited, deferred with reason, or
  blocked with reason.

## Stop Conditions

- MathDevMCP cannot audit selected labels and no alternative target text audit is
  possible.
- The audit reveals a scientific claim that cannot be repaired without senior PI
  direction.
- The target set is too weak and must return to Phase 1.
