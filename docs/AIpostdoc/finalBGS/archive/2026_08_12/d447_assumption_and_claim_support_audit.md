# D447 Assumption And Claim-Support Audit

Date: 2026-07-07

Target: `bgs_final_committee_report_d446.tex`

Status: `REPAIR_QUEUE_READY`

## Boundary

This audit classifies support levels for final-report claims. It does not
certify truth. It distinguishes report-status claims, diagnostic claims,
derivation claims, conjectural best-available reconstruction claims, and
nonclaims.

## MathDevMCP Claim Classification Probe

Probe claim:

> The D446 report claims the active-lambda paper-shadow surface is a restricted
> committee-report candidate, not final full-BGS truth, with exact OBC
> validation and Appendix I-L same-object replication retained as nonclaims.

MathDevMCP result: `unsupported`.

Interpretation: the classifier requires certifying or refuting evidence and does
not treat our report-text excerpts plus diagnostic evidence as proof. This is
useful. D447 should avoid phrasing final verdicts as mathematical certification
unless a certifying derivation or source-side evidence is explicitly given.

## OBC Assumption Audit

Question audited:

> assumptions needed for the D446 final report claim that exact structural OBC
> validation remains a nonclaim while the OBC lane can be treated as an
> accepted-method approximation boundary.

Labels:

- `eq:bgs-obc-actual-from-shadow`
- `eq:bgs-obc-shadow-rule-expanded`
- `eq:bgs-obc-policy-shortfall`

MathDevMCP result: `proposal_ready`, with three assumption-gap proposals.

Interpretation:

- The bounded assumption rule set did not detect route-required assumptions.
- This is not evidence that no assumptions are needed.
- The target needs either a typed obligation or a domain-specific rule before
  one can claim the assumption set is complete.

## Claim-Support Classification For D447

| Claim family | D447 support class | Required wording |
| --- | --- | --- |
| Active-lambda surface | restricted reconstruction candidate | Do not call final full-BGS truth. |
| pydsge-Dynare likelihood bridge | bounded numerical/accounting diagnostic | Do not call full cross-software proof or paper replication. |
| OBC lane | accepted-method approximation boundary | Exact structural validation remains a nonclaim. |
| Appendix I-L | best-available reconstruction / true-blocker certificates under public/package-local evidence | Do not call exact same-object replication. |
| Synthetic/ridge evidence | diagnostic evidence about identification/recovery difficulty | Do not call publication-grade known-truth validation. |
| MathDevMCP audit | localization and repair evidence | Do not call proof certification. |

## D447 Repair Implications

The final report should add a compact MathDevMCP audit-boundary note in the
introduction or final-verdict chapter and local notes in the likelihood bridge,
OBC, and SW/BGS conversion sections.
