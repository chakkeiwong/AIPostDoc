# BGS D447 Phase 02 Result: Derivation And Assumption Audit

Date: 2026-07-07

Status: `PASSED_WITH_REPAIR_QUEUE`

## Objective

Use MathDevMCP to diagnose missing derivation steps, hidden assumptions, and
unsupported claim classifications in the high-stakes target set from Phase 01.

## Artifacts

- `docs/AIpostdoc/finalBGS/d447_derivation_audit_report.md`
- `docs/AIpostdoc/finalBGS/d447_assumption_and_claim_support_audit.md`
- `docs/AIpostdoc/finalBGS/d447_repair_queue.tsv`

## Tool Results

| Tool | Target | Result |
| --- | --- | --- |
| `audit_derivation_label` | `eq:crosscheck-kernel-decomposition` | `inconclusive`; obligations `backend_not_encodable` |
| `audit_derivation_label` | `eq:bgs-obc-shadow-rule-expanded` | `inconclusive`; obligations `backend_not_encodable` |
| `audit_derivation_label` | `eq:sw-bgs-risk-premium-conversion` | `inconclusive`; mostly `backend_not_encodable`, one `not_extracted` |
| `classify_math_claim` | active-lambda/OBC/Appendix I-L nonclaim sentence | `unsupported` under certifying-evidence standard |
| `audit_and_propose_assumptions` | OBC accepted-approximation boundary | `proposal_ready`; typed/domain-specific obligation needed before assumption completeness claims |

## Assessment

The audit did not refute the report. It did not certify the report either. It
localized the main improvement: D447 should make explicit that these macro
equations are domain derivations and accounting diagnostics, not backend proof
certificates. This is a reader-facing repair, not merely a governance note.

## Gate Assessment

| Field | Status |
| --- | --- |
| Every prioritized high-stakes target receives status | `PASS` for first tranche; Appendix I-L textual claims reserved for Phase 04 wording repair and Phase 05 readback |
| Repair action or no-action reason exists | `PASS`; five repair queue rows |
| Diagnostics overpromoted to proof | `NO` |
| TeX-actionable queue exists | `YES` |

## Handoff To Phase 03

Proceed to math-code alignment audit. Phase 03 should check whether the
likelihood bridge and implementation-backed statements have enough structural
alignment explanation to support the D447 wording repairs.
