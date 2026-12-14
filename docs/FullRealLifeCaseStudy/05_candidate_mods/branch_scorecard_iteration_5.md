# Branch Scorecard: Iteration 5

Date: 2026-05-15T21:20:00+08:00

Status: surrounding-closure diagnostic branch survived with explicit reduction.

| Branch | Purpose | Result | Main Limitation | Decision |
| --- | --- | --- | --- | --- |
| `bgs-branch-iter05-a` | Connect dominant banking block to witnessed portfolio, market-clearing, fiscal/bond, QE, shock, and policy source equations | Source parse, symbol table, and timing diagnostics pass; residual smoke partial because two-lag AR(2) calls are unsupported by bounded evaluator | Real-side drivers are exogenous; OBC runtime and data semantics untested | Survives as diagnostic closure slice, not full model |

## Scores

| Criterion | Score | Reason |
| --- | --- | --- |
| Algebraic consistency | 4 | QE feedback reduces to AR(2) under zero feedback; branch is source-coherent. |
| Witness consistency | 5 | All added equations are traced to paper/YAML witnesses. |
| Diagnostic success | 3 | Parse/timing pass; residual partial due evaluator limitation. |
| Closure without invention | 3 | Financial closure improves, but real-side drivers are explicit reductions. |
| Economic plausibility | 4 | Preserves the banking/QE mechanism and market-clearing structure. |
| Minimal assumptions | 3 | Exogenous real-side drivers are clear but substantial. |
| TFP portability | 2 | Useful for a future submodule, not a complete state-space model. |

## Decision

`bgs-branch-iter05-a` is the new dominant diagnostic closure slice. It can guide
the next real-side closure frontier, but it must not be called an implementable
BGS model.
