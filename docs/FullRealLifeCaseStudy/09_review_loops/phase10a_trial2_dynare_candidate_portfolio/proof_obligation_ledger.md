# Phase 10a Trial-2 Dynare Candidate Portfolio Proof Obligation Ledger

Date: 2026-05-17
Target class: `chapter_package_candidate`

| ID | Claim | Status | Evidence | Limit |
| --- | --- | --- | --- | --- |
| `DYN-P1` | The case study has 17 branch reports and 14 diagnostic `.mod` files. | `proved_by_filesystem_inventory` | `find` output in execution log | no readiness implication |
| `DYN-P2` | The diagnostic portfolio contains distinct hypothesis families, not one model. | `proved_by_scorecards` | branch scorecards for iterations 1,2,3,5,6,7,9 | branch taxonomy is current-state |
| `DYN-P3` | No implementation-ready `.mod` file is currently admitted. | `proved_by_gate_absence` | scorecards repeatedly forbid full readiness; no steady/determinacy/OBC/data gates | future gates may promote a branch |
| `DYN-P4` | `iter07-b` is a leading diagnostic branch, not a corrected model. | `proved_by_branch_scorecard` | 75/75 YAML-parity branch with unsupported residuals and no solve | not production-ready |
| `DYN-P5` | The portfolio should be used as a model-tree-search instrument. | `proved_by_research_logic` | branch rankings and next discriminating tests | not a final thesis model |

## Proof Sketch For `DYN-P3`

Implementation readiness requires at least source parsing, symbol/equation count consistency,
timing incidence, steady state, determinacy/solution diagnostics, OBC runtime semantics, data
contract, and reviewer acceptance. The portfolio has diagnostic source files and some local static
or placeholder residual checks, but lacks admitted steady-state, determinacy, OBC runtime, and
data/likelihood gates. Therefore no `.mod` file is currently implementation-ready.

## Proof Sketch For `DYN-P5`

Each diagnostic branch encodes a declared world: C.77 bank-held versus aggregate, C.75 sign,
surrounding closure, real-side expansion, household/YAML parity, or OBC semantics. Since these
branches correspond to explicit unresolved hypotheses, their correct use is comparative: test,
rank, prune, or refine. Treating them as final implementations would collapse the tree-search
structure and lose the evidence value.

## Tool-Design Requirement

DynareMCP should distinguish:

- `parse_ok`;
- `count_ok`;
- `timing_source_smoke_ok`;
- `zero_placeholder_residual_ok`;
- `steady_state_ok`;
- `determinacy_ok`;
- `obc_runtime_ok`;
- `data_contract_ok`;
- `likelihood_ready`.

Only the last cluster can support implementation or likelihood claims.

