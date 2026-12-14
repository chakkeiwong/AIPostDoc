# BGS D247 Paper-Shadow Candidate Comparison And Promotion Gate Plan

Date: 2026-06-30

## Objective

Compare the D246 paper-shadow-omission candidate against the limited-B16
surface of record and decide whether the paper-shadow branch should become the
next active validation candidate, remain a sensitivity branch, or be blocked.

This is a decision gate, not a posterior run.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong baseline | PASS: comparator is D139A/D243 limited B16, the current surface of record. |
| proxy metric | PASS: one-point likelihood improvement is not final model selection; it can only nominate the next validation lane. |
| hidden assumption | PASS: D246 still inherits fixed `lamb_cbl=0.149`; active `lamb_cbl` estimation remains open. |
| stale context | PASS: uses D246 final pass after the prior-probe repair, not the earlier false `41` residual. |
| artifact mismatch | PASS: output is a comparison/promotion decision and updated blocker map, not a final report. |
| missing stop condition | PASS: block if D139A or D246 evidence is missing, nonfinite, or not same-surface comparable. |

Audit verdict: proceed.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does D246 provide enough same-surface evidence to nominate the paper-shadow branch for bounded posterior/synthetic validation? |
| baseline | D139A limited-B16 mode-point pydsge/Dynare bridge. |
| comparator | D246 paper-shadow-omission mode-point pydsge/Dynare bridge. |
| primary criterion | D246 passes pydsge/Dynare bridge scale and improves same-mode pydsge likelihood/log posterior versus D139A by a material margin. |
| promotion threshold | D246 pydsge-Dynare residual <= `1.0` and D246 pydsge likelihood improvement over D139A >= `1.0` log unit. |
| veto diagnostics | non-comparable data/window/dimension, failed five-object contract, posterior/MCMC overclaim, or missing D139A/D246 evidence. |
| nonclaims | no final BGS, no posterior validity, no exact OBC, no effect-size validation, no independent regeneration, no synthetic known-truth validation, no paper-error accusation. |

## Closure Rule

D247 closes as one of:

- `D247_PAPER_SHADOW_BRANCH_PROMOTED_TO_NEXT_VALIDATION_CANDIDATE_WITH_BLOCKERS_OPEN`;
- `D247_PAPER_SHADOW_BRANCH_RETAINED_AS_SENSITIVITY_ONLY`;
- `D247_COMPARISON_BLOCKED_MISSING_OR_NONCOMPARABLE_EVIDENCE`;
- `D247_OVERCLAIM_VETO_FAILED`.
