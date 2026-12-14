# BGS D260 Restricted D246 Committee Candidate Scope Pass Plan

Date: 2026-06-30

## Objective

Convert the refreshed human monograph from a generic "blocked draft" posture
into a restricted D246 committee-report candidate posture, while preserving
all full-BGS nonclaims.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| full-BGS overclaim | PASS: D260 may only claim restricted D246 candidate readiness, not full BGS replication. |
| hiding blockers | PASS: exact OBC, effect-size validation, regeneration, and full known-truth validation must remain visible. |
| stale surface | PASS: frontmatter/verdict must name D246 paper-shadow, not limited B16, as the restricted target. |
| confusing "not committee-ready" language | PASS: distinguish "not full-BGS committee-ready" from "can be read as a restricted D246 committee candidate." |
| no PDF evidence | PASS: compile PDF and text-check the claim posture. |

Audit verdict: execute a scoped frontmatter/verdict patch.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the report clearly present a restricted D246 committee-report candidate without overclaiming full BGS? |
| baseline | D259 refreshed monograph: D246 evidence integrated, but still framed mostly as a blocked draft. |
| primary criterion | PDF compiles and text states restricted D246 report candidate plus full-BGS nonclaims. |
| veto diagnostics | claim that full BGS is replicated, claim that D258 is publication-grade convergence, missing remaining blocker list, or stale limited-B16 frontmatter. |
| explanatory diagnostics | text snippets and common-sense scope read. |
| nonclaims | no final BGS, no publication-grade posterior convergence, no exact OBC, no structural QE/CBL effect-size validation, no full known-truth validation. |
| artifact | D260 package plus refreshed `bgs_human_derivation_monograph_d176.pdf`. |

## Closure Rule

D260 closes as one of:

- `D260_RESTRICTED_D246_COMMITTEE_CANDIDATE_PDF_READY_WITH_NONCLAIMS`;
- `D260_BLOCKED_BY_SCOPE_OVERCLAIM`;
- `D260_BLOCKED_BY_COMPILE_FAILURE`;
- `D260_BLOCKED_BY_STALE_SURFACE`.
