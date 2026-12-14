# Local Contract Review

Date: 2026-06-17

## Review Question

Does the debug-contract package give a future agent enough structure to run a useful first
`cand_l64a_l68a_eq8a` debug step without collapsing branches or overclaiming?

## Review Table

| criterion | verdict | reason |
| --- | --- | --- |
| first target named | PASS | `cand_l64a_l68a_eq8a` is named as first target and planning-leading only. |
| eight-candidate family retained | PASS | all eight candidates appear in the main contract. |
| `L64-C` boundary retained | PASS | `L64-C` is non-executable unless new source/parameterized authorization exists. |
| evidence ladder predeclared | PASS | D0-D8 ladder separates parser, residual, stress, steady/check, OBC, and measurement stages. |
| veto-first interpretation | PASS | hard vetoes are listed before promotion language. |
| fallback policy | PASS | branch-specific failure routes to L64/L68/EQ8 comparators rather than ad hoc edits. |
| post-C.96 obligations | PASS | flex, helpers, constraint surface, observables, parafuncs, and priors are checklist items. |
| guard conventions | PASS | YAML authority, CBL/liquidity, OBC, observables, parafunc, C62, effective capital, bond coefficient, and risk-premium scaling are named. |
| runtime boundary | PASS | authorization boundary explicitly forbids runtime and model/YAML edits in this block. |
| overclaim resistance | PASS_WITH_LIMITS | non-claims are strong; future run plan must preserve them in the live artifact. |

## Main Concern

The contract is ready to guide a future runtime plan, but it is not itself evidence that the model
runs or is correct. The next agent must not quote this review as runtime readiness.

## Review Verdict

```text
LOCAL_CONTRACT_REVIEW_PASS_WITH_LIMITS
READY_TO_ASK_FOR_SEPARATE_RUNTIME_PLAN_OR_AUTHORIZATION
NOT_RUNTIME_READY
NOT_BGS_CORRECTNESS
```

