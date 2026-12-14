# D447 MathDevMCP Derivation Audit Report

Date: 2026-07-07

Target: `bgs_final_committee_report_d446.tex`

Status: `DIAGNOSTIC_REPAIR_QUEUE_READY`

## Boundary

MathDevMCP was used as a diagnostic audit system. Its outputs are not proof
certificates for the BGS model, the BGS paper, the D446 report, or the D447
repair. In this pass, the main value is localization: which displayed equations
and claim neighborhoods need clearer assumptions, clearer human-review
boundaries, or more explicit explanation.

## Audited Labels

| Label | Section | MathDevMCP status | Interpretation |
| --- | --- | --- | --- |
| `eq:crosscheck-kernel-decomposition` | Same-Surface Likelihood Bridge | `inconclusive`; 12 obligations all `backend_not_encodable` | The accounting identity and numeric residuals are meaningful report evidence, but not backend-certified proof. D447 should say this is an accounting decomposition and bounded cross-stack diagnostic. |
| `eq:bgs-obc-shadow-rule-expanded` | BGS Lower-Bound Spell Consistency | `inconclusive`; 7 obligations all `backend_not_encodable` | The OBC derivation is a domain derivation requiring human/source review, not a typed proof certificate. D447 should state that explicitly. |
| `eq:sw-bgs-risk-premium-conversion` | Risk-Premium Units And The BGS Deposit Wedge | `inconclusive`; 10 obligations `backend_not_encodable`, 1 `not_extracted` | The SW/BGS unit-conversion warning is reader-useful but not backend certified. D447 should clarify that the superscript convention is a paper-vs-code audit device and that limiting-case prose was not machine checked. |

## Main Findings

1. The D446 report already contains strong nonclaim language, but some sections
   read as if displayed algebra has been fully audited. MathDevMCP could locate
   the equation neighborhoods but could not certify the macro obligations with
   a bounded algebraic backend.

2. The pydsge-Dynare bridge should be described as an accounting and numerical
   likelihood-object diagnostic. It should not be described as proof of a full
   model, proof of published counterfactuals, or proof of exact replication.

3. The OBC lower-bound section needs an explicit proof-boundary paragraph:
   the displayed max rule, shadow rule, and policy shortfall equations define
   the domain derivation used by the report; exact structural validation of the
   official masks remains a nonclaim.

4. The SW/BGS risk-premium conversion section needs a short machine-audit
   boundary note. MathDevMCP flagged the limiting-case sentence as not cleanly
   extractable, so D447 should not imply that limiting-case prose is a
   machine-certified derivation.

## Phase 04 TeX Repair Candidates

| Repair ID | Location | Required D447 repair |
| --- | --- | --- |
| `D447-R01` | Before or after `eq:crosscheck-kernel-decomposition` | Add a short note that the kernel decomposition is an accounting identity and bounded diagnostic; MathDevMCP classifies it as human-review/not-backend-certified. |
| `D447-R02` | After `eq:bgs-obc-policy-shortfall` | Add a proof-boundary paragraph distinguishing domain derivation, accepted approximation boundary, and exact OBC validation nonclaim. |
| `D447-R03` | After `eq:sw-bgs-risk-premium-conversion` | Add a note that paper-vs-code superscripts are an audit convention and the conversion must be checked against implementation scaling; not machine-certified proof. |
| `D447-R04` | Introduction/final verdict nonclaims | Make explicit that MathDevMCP strengthens audit localization but does not certify final BGS truth or exact same-object Appendix I-L replication. |
