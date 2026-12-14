# BGS D277 Active-CBL Boundary / Total-Coefficient Contract Plan

Date: 2026-07-01

## Objective

Reopen the first D276 final-surface blocker in a source-backed way: determine
whether the active central-bank-liquidity block can be turned into a legitimate
runtime candidate through either a boundary-aware direct-\(\lambda_{CBL}\)
contract or a total-coefficient reparameterization contract.

The endpoint is one of:

```text
D277_ACTIVE_CBL_RUNTIME_CONTRACT_NOMINATED
D277_ACTIVE_CBL_REMAINS_MODEL_DESIGN_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Is there a mathematically and source-grounded active-CBL contract that handles all five CBL objects and is ready for a bounded package-local pydsge/Dynare preflight? |
| baseline/comparator | D118 source/runtime evidence, D120 five-object derivation map, D131 NU_CBL algebra and node table, D244 paper-shadow/total-coefficient derivation note, D245/D246 restricted paper-shadow code evidence, D276 final-surface blocker table. |
| primary criterion | A runtime-nominated contract must state contemporaneous incentive effect, lagged old-bank CBL cashflow, CBL AR(1) state, CBL observable, `NU_CBL` treatment, prior/support mapping, and whether it is source-equivalent or a declared model change. |
| promotion vetoes | one-scalar lambda tweak; unchanged `NU_CBL` with claimed paper-zero effect; no prior/support mapping; changes CBL observables without declaring target shift; no pydsge/Dynare mapping path; uses numerical stabilization as a substitute for model semantics. |
| explanatory diagnostics | D131 algebra values, boundary profile deltas, source paper/code tension, D246 fixed-lambda bridge result. |
| not concluded | No final BGS surface, no posterior validity, no OBC validation, no paper-error claim, no runtime pass before a later bounded run. |
| artifact | D277 package under `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d277_active_cbl_boundary_total_coefficient_contract_2026_07_01/`. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: starts from source-led D118/D120/D131/D244 evidence, not a blind optimizer failure. |
| proxy metric drift | PASS: profile likelihood gains can motivate a branch but cannot by themselves nominate runtime without a five-object contract. |
| missing stop condition | PASS: close only with an admissible runtime contract or a named model-design blocker. |
| unfair comparison | PASS: boundary direct-lambda, paper-shadow D246, no-CBL robustness, and total-coefficient model-change lanes are kept separate. |
| hidden assumptions | PASS: prior/support and `NU_CBL` semantics must be explicit. |
| stale context | PASS: incorporates D276 final-surface status and D275 D139A hygiene repair. |
| artifact irrelevance | PASS: output must include a contract matrix, blocker/nominated-node decision, and next-runtime preflight conditions. |

Audit verdict:

```text
D277_PLAN_AUDIT_PASS_SOURCE_BACKED_ACTIVE_CBL_CONTRACT_BEFORE_RUNTIME
```

## Work Order

1. Summarize the current five-object evidence from D120/D131.
2. Evaluate three live repair candidates:
   - boundary-aware direct \(\lambda_{CBL}\);
   - total CBL incentive coefficient reparameterization;
   - D246 paper-shadow fixed-\(\lambda_{CBL}\) as restricted fallback.
3. Apply the five-object and prior/support admissibility criteria.
4. Write the contract matrix and phase result.
5. If a contract is nominated, state the exact package-local runtime preflight
   inputs and forbidden claims.

## Forbidden

- Source YAML/data/model edits.
- Runtime before contract acceptance.
- Treating D246 fixed-\(\lambda\) evidence as active full-BGS repair.
- Paper-error claims.
- Numerical covariance regularization as a substitute for model design.

## Close Conditions

```text
D277_ACTIVE_CBL_RUNTIME_CONTRACT_NOMINATED
D277_ACTIVE_CBL_REMAINS_MODEL_DESIGN_BLOCKED
```
