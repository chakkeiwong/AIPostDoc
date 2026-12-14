# Survivor Board State

Date: 2026-06-14

## Board Before This Gate

All 8 finite candidates survived the first executable ladder:

```text
parser -> resid(1) -> steady -> check -> model_diagnostics
```

No candidate was killed by the 0.859BC ladder.

## Board After This Gate

| status | candidates | meaning |
| --- | --- | --- |
| planning-leading survivor | `cand_l64a_l68a_eq8a` | all three selected branches have the strongest current planning evidence |
| high-rank retained survivors | `cand_l64a_l68a_eq8b`; `cand_l64a_l68b_eq8a`; `cand_l64b_l68a_eq8a` | two of three branches have strongest planning evidence; one comparator branch remains |
| retained comparator survivors | `cand_l64a_l68b_eq8b`; `cand_l64b_l68a_eq8b`; `cand_l64b_l68b_eq8a`; `cand_l64b_l68b_eq8b` | live finite-family comparators, not eliminated |
| source-boundary noncandidate | `L64-C` | still not a precise executable candidate |

## Why This Is Not A Singleton Model

`cand_l64a_l68a_eq8a` is planning-leading because:

```text
L64-A: official/public YAML and Euler/timing evidence strengthen it, but it is not source-certified.
L68-A: source-static C.25/C.77 evidence favors it.
EQ8-A: BGS source/YAML factor branch is favored for the BGS target.
```

The finite family remains live because:

```text
L64-B remains a printed-source stress branch.
L64-C remains an unresolved source/timing boundary.
L68-B remains a YAML comparator.
EQ8-B remains an SW/Pfeifer executable comparator.
CBL/OBC/QE guards still block runtime/final-report readiness.
```

