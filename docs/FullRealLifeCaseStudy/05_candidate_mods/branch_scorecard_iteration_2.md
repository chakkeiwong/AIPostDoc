# Branch Scorecard: Iteration 2

Date: 2026-05-15T14:12:00+08:00
Status: C.76/C.77 diagnostic source branches survived; full model still blocked

## Summary

C.76 leading-factor conflict is no longer a live math contradiction. Rendered PDF page 57 shows `theta/gamma`, matching YAML line 66. Two diagnostic branches were created to keep the C.77 choice explicit:

| Branch | C.77 choice | Status | Main limitation |
| --- | --- | --- | --- |
| `bgs-branch-iter02-a` | Paper bank-held `kb/bb` | `diagnostic_branch_survived_source_checks` | Needs market-clearing/QE closure versus YAML line 68. |
| `bgs-branch-iter02-b` | YAML aggregate `k/b` | `diagnostic_branch_survived_source_checks` | Needs derivation showing aggregate variables are valid in new-banker entry. |

## Diagnostic Evidence

- Page-image review: C.76 uses `theta/gamma`.
- Algebra: C.76 visual expression maps to YAML line 66 with zero residual for the old-banker sub-block.
- Algebra: C.77 equality requires alias/closure; literal bank-held versus aggregate variables are not generically equal.
- DynareMCP: both branch `.mod` files parse/list/timing under source heuristics and residual smoke returns zero at declared zero placeholders.

## Decision

`loop_back_to_phase4_market_clearing_closure`.

Do not promote either branch to full Dynare readiness. The next forensic move is to derive asset market-clearing and QE distribution conditions for `k`, `kb`, `b`, and `bb`.
