# Phase 10a Trial-2 Model Atlas Notation And Timing Dictionary

Date: 2026-05-17
Target class: `chapter_package_candidate`

## Status Categories

| Status | Meaning | Promotion limit |
| --- | --- | --- |
| `source_witnessed` | equation appears in rendered paper/YAML/branch source | no correction claim |
| `locally_derived_subclaim` | algebra or primitive-compatible local derivation has been reviewed | no full-block claim |
| `diagnostic_source_equation` | equation is included in candidate `.mod`/branch source for static tests | not implementation-ready |
| `branch_fork` | multiple plausible readings survive | no singleton promotion |
| `review_debt` | evidence exists but derivation/source reconciliation is incomplete | research queue |
| `blocked_from_final_promotion` | cannot be used for thesis-grade final model claim yet | Phase 10 remains blocked |

## Block Map

| Block | Equation families | Current atlas status |
| --- | --- | --- |
| Household | C.52-C.57, household aggregation, portfolio FOCs | local habit/portfolio subclaims accepted; full household block still forked |
| Real side | C.58-C.68, flexible-price counterparts | selected accounting/normalization subclaims accepted; investment/Calvo coefficients incomplete |
| Banking | C.69-C.77 | C.71/C.76 local subclaims accepted; C.75/C.77 remain branch forks |
| Government/QE | C.78-C.85, C.94-C.96 | diagnostic branch equations and OBC semantics; runtime policy closure incomplete |
| Shock processes | C.87-C.96 and branch driver equations | source/branch witnessed; not estimated or likelihood-ready |
| Measurement/data | Appendix A/YAML observables/final CSV | final-data/static-script/partial measurement subclaims accepted; production likelihood blocked |

## Timing Objects

| Object | Atlas treatment | Remaining risk |
| --- | --- | --- |
| Lagged habit | `h/gamma` branch strongly supported in C.52/YAML/diagnostic branches | C.57 paper witness has `h gamma`; final typo claim blocked |
| Capital stock | effective capital uses lagged capital in diagnostic branches | full investment/capital primitive derivation incomplete |
| Banking balance sheet | C.76 branch uses lagged assets/deposits and current returns | global settlement convention not fully proved |
| New banker entry | C.77 has paper bank-held and YAML aggregate worlds | market-clearing/alias equivalence not proved |
| OBC/ZLB | max/complementarity semantics locally proved; product-zero rejected | runtime OBC implementation not validated |
| Observables | YAML observable subset and final CSV panel distinguished | full CSV-panel mapping and covariance incomplete |

## Candidate-World Rule

The atlas treats unresolved objects as nodes on a tree:

```text
source witness -> candidate world -> derivation/test -> survivor/rejected/review debt
```

This means "full model blocked" should never stop exploration. It only prevents a singleton claim
that one branch is the corrected model.

## Phase 10 Promotion Rule

Phase 10 can only use this atlas as:

- an accepted map of the current candidate-world frontier;
- an index into local chapter packages;
- a statement of what remains unresolved.

It cannot use the atlas as:

- a corrected annotated paper;
- an implementation-ready Dynare model;
- a solved state-space model;
- a likelihood/TFP readiness certificate.

