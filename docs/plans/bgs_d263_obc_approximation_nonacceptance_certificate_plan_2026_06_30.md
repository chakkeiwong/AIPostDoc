# BGS D263 OBC Approximation Nonacceptance Certificate Plan

Date: 2026-06-30

## Objective

Write a committee-grade certificate for the official-mask OBC/effect-size
blocker after D261. The certificate should state what the current evidence
does and does not allow, and what would be sufficient to reopen structural
effect-size validation.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| replacing science with governance | PASS: certificate is a scientific claim-boundary artifact tied to D153/D157/D199/D201/D217/D236/D261 evidence. |
| overclaiming paper error | PASS: certificate may reject structural validation under current evidence, not accuse the published paper of being wrong. |
| hiding possible repair | PASS: certificate must state exact reopening conditions. |
| another stale report body | PASS: certificate is sidecar now; report already includes D261. |

Audit verdict: execute certificate write and scoped checks.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the current official-mask counterfactuals be accepted as exact-OBC or defended approximation structural effect-size evidence? |
| baseline | D217/D236 rejection plus D261 timing-shift non-rescue. |
| primary criterion | A plain-language certificate lists evidence, vetoes, allowed claims, forbidden claims, and reopening conditions. |
| diagnostics that veto | Any statement of full structural validation, final paper-error verdict, or closed exact-OBC blocker. |
| explanatory diagnostics | Event counts, D199/D201 headline overlap, D261 timing-shift counts, and comparator absence. |
| nonclaims | no final BGS, no exact OBC validation, no structural effect-size validation, no paper-error claim. |
| artifact | `committee_obc_approximation_nonacceptance_certificate.md`. |

## Closure Rule

D263 closes as one of:

- `D263_OBC_APPROXIMATION_NONACCEPTANCE_CERTIFICATE_RECORDED`;
- `D263_BLOCKED_BY_SCOPE_OVERCLAIM`;
- `D263_BLOCKED_MISSING_EVIDENCE`.
