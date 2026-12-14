# BGS D262 D261 OBC Timing Report Integration Plan

Date: 2026-06-30

## Objective

Integrate the D261 timing-shift exact-OBC probe into the committee-readable
monograph so the current PDF reflects the latest OBC/effect-size evidence.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| overclaiming D261 | PASS: D261 only rules out a simple timing-offset rescue; it does not validate effect sizes. |
| governance text in report body | PASS: add reader-facing explanation, not artifact inventory. |
| stale OBC next step | PASS: report should now point to timing-aware comparator or approximation/impossibility certificate. |
| no PDF evidence | PASS: rebuild PDF and extract text after patch. |

Audit verdict: execute the scoped report patch.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the monograph reflect that timing shifts do not rescue exact-OBC validation? |
| baseline | D260 PDF before D261 integration. |
| primary criterion | PDF compiles and text states D261 aggregate 56 to 54, 1/4 improved, 0/4 rescued. |
| veto diagnostics | report implies D261 validates official masks, hides OBC blocker, or omits exact comparator/approximation certificate as next step. |
| nonclaims | no exact OBC validation, no structural effect-size validation, no final BGS claim. |
| artifact | refreshed D176 PDF plus D262 result/readout/review. |

## Closure Rule

D262 closes as one of:

- `D262_D261_OBC_TIMING_INTEGRATED_PDF_COMPILED`;
- `D262_BLOCKED_BY_COMPILE_FAILURE`;
- `D262_BLOCKED_BY_SCOPE_OVERCLAIM`.
