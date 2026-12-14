# D55 Pydsge-Dynare Non-Certificate With Component Alignment

Date: 2026-06-20

## Verdict

```text
D55_NON_CERTIFICATE_WITH_COMPONENT_ALIGNMENT
```

D55 certifies only a narrow component alignment between the D54-A pydsge L68-A
benchmark lane and the D5 Dynare planning-leading candidate. It does not certify
full pydsge-Dynare equivalence.

## What Is Aligned

| item | D55 status |
| --- | --- |
| planning-leading branch identity | aligned at component level: `L64-A`, `L68-A`, `EQ8-A` |
| endogenous variable names | aligned: 75/75 matched |
| exogenous shock names | aligned: 11/11 matched |
| structural equation count | aligned count: 74 model rows before the constraint row |
| constraint row count | aligned count: 1 pydsge constraint row and 1 Dynare constrained-rate placeholder |
| L64 banker SDF row | aligned anchor: negative lagged `rd(-1)` row present in both |
| L68 new-bank net worth row | aligned anchor: bank-held `kb,bb` row present in both |
| EQ8 capital-law shock factor | aligned anchor: BGS/YAML shock factor present in sticky and flex capital laws |
| D54-A pydsge benchmark mechanics | accepted with limits from D54-A; not posterior validity |
| D5 Dynare mechanics | accepted with limits from D5; not likelihood/posterior evidence |

## Why Full Certification Fails Closed

| gate | status | implication |
| --- | --- | --- |
| likelihood/data bridge | FAIL | D5 Dynare has no estimation/data/likelihood counterpart to D54-A pydsge backend evidence. |
| posterior/convergence | FAIL | D54-A is a 100-step mechanics ladder, not posterior validity or convergence. |
| OBC/ZLB solver semantics | FAIL | D5 Dynare has a linear constrained-rate row, not a cross-solver OccBin/ZLB equivalence result. |
| executable measurement bridge | FAIL | pydsge observables are executable measurement equations; Dynare D5 measurement rows are comments/source anchors only. |
| comparator demotion | FAIL | D55 cannot demote the official L68-B YAML comparator. |

## Report Permission

D57 may use D55 to put the pydsge L68-A benchmark lane and Dynare D5 candidate
in one **component-aligned planning-leading candidate table**.

D57 must present pydsge posterior/runtime evidence and Dynare diagnostic
evidence as separate evidence classes. The reader-facing report should say that
the structural candidate is aligned at named-component level, while the
likelihood/backend and constrained-solver bridges remain uncertified.

## Non-Claims

D55 does not establish:

```text
final BGS model
branch truth
pydsge-Dynare equivalence
posterior validity
convergence
parameter estimates
shock extraction authorization
counterfactual replication authorization
QE/CBL headline validity
ZLB/OBC solver equivalence
```
