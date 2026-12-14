# D55 Mismatch Ledger

Date: 2026-06-20

Work order ID: `BGS-D55-PYDSGE-DYNARE-ALIGNMENT-CERTIFICATE-OR-NONCERTIFICATE`

## Verdict Summary

```text
D55_COMPONENT_ALIGNMENT_PASS_WITH_LIMITS
D55_FULL_PYDSGE_DYNARE_EQUIVALENCE_CERTIFICATE_FAILS_CLOSED
```

D55 found strong component-level alignment for the planning-leading L68-A
structural candidate, but not enough evidence to certify full pydsge-Dynare
equivalence. The final report may align named structural components; it must
not merge pydsge posterior/runtime evidence and Dynare diagnostics into one
equivalence claim.

## Positive Alignment Evidence

| component | evidence | classification |
| --- | --- | --- |
| endogenous variable names | `run/d55_component_coverage.tsv`: pydsge 75, Dynare 75, matched 75 | aligned |
| exogenous shock names | `run/d55_component_coverage.tsv`: pydsge 11, Dynare 11, matched 11 | aligned |
| structural model count | pydsge 74 `model:` rows; Dynare 74 non-constraint tagged rows | aligned count before constraint row |
| constraint count | pydsge 1 constraint row; Dynare 1 constrained-rate placeholder row | aligned count, solver semantics not certified |
| L64 branch | pydsge L68-A benchmark and Dynare D5 both carry negative lagged `rd(-1)` banker SDF row | aligned branch component |
| L68 branch | pydsge L68-A benchmark and Dynare D5 both carry bank-held `kb,bb` new-bank net-worth row | aligned branch component |
| EQ8 branch | pydsge L68-A benchmark and Dynare D5 both carry the BGS/YAML capital-law shock factor for sticky and flex capital | aligned branch component |
| shock names | all 11 pydsge structural shocks appear in Dynare `varexo` | aligned names |

## Material Mismatches And Boundaries

| mismatch_id | area | evidence | why it matters | D55 disposition |
| --- | --- | --- | --- | --- |
| `D55-M01` | likelihood/data/posterior bridge | D54-A pydsge has a likelihood/posterior backend with `100 x 108 x 54` benchmark outputs; D5 Dynare is `steady`, `check`, and `model_diagnostics` only | pydsge posterior mechanics cannot be treated as Dynare posterior or likelihood evidence | blocks full equivalence certificate |
| `D55-M02` | OBC/ZLB and constrained-solver semantics | pydsge has a constrained `r = rn` surface; D5 Dynare has a linear row `r = rn` and no D5 OccBin/ZLB solve | equality of the row does not certify equality of constrained-regime solution behavior | blocks policy/ZLB equivalence certificate |
| `D55-M03` | observable/measurement bridge | pydsge YAML has executable observables; Dynare D5 keeps measurement rows as comments/source anchors only | empirical observables, data handling, and likelihood measurement are not implemented in D5 Dynare | blocks empirical measurement certificate |
| `D55-M04` | official L68-B comparator | L68-B official YAML row is present in pydsge comparator but not in planning-leading Dynare D5 candidate | L68-B remains retained comparator and cannot be demoted by D55 | retain in final candidate table |
| `D55-M05` | posterior/convergence | D54-A is 100-step mechanics evidence only | short benchmark chains do not certify posterior validity, convergence, or parameter estimates | carry D54-A as mechanics evidence only |
| `D55-M06` | expression-level formal proof | D55 checked named branch anchors, counts, variables, shocks, and artifact provenance; it did not run a full symbolic equivalence proof of all equations after Dynare preprocessing | component alignment is strong enough for report organization, not for mathematical equivalence theorem | use component certificate only |

## Node Discovery

No new node was expanded. Two existing boundary nodes remain active:

| node | disposition |
| --- | --- |
| L68-B official YAML comparator | retained in candidate family; not demoted |
| OBC/ZLB cross-solver semantics | deferred to D56/D57 boundary handling unless a separately authorized OccBin/policy solver run is created |

## Reporting Consequence

D57 may write:

```text
The planning-leading pydsge L68-A benchmark lane and the Dynare D5 planning-leading candidate
share the same named variables, shocks, L64/L68/EQ8 branch rows, and structural equation/constraint
count at the component-alignment level.
```

D57 must not write:

```text
The pydsge posterior backend and the Dynare candidate are equivalent.
The Dynare model certifies the pydsge likelihood/posterior evidence.
The pydsge benchmark run establishes the final BGS model.
The ZLB/OBC policy semantics are cross-solver certified.
```
