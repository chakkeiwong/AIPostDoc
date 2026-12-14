# Dynamic Signature Comparison

Date: 2026-06-14

## Source

Dynamic signatures are inherited from:

```text
../bgs_executable_candidate_convergence_ladder_2026_06_14/common_blocker_analysis.md
```

No new runtime was run for this comparison.

## Comparison

| candidate | first-ladder status | unstable roots | largest finite reported root | infinite root | interpretation |
| --- | --- | --- | --- | --- | --- |
| `cand_l64a_l68a_eq8a` | survivor | 12 | `1.55e+19` | no | no branch-specific dynamic veto |
| `cand_l64a_l68a_eq8b` | survivor | 12 | `1.569e+19` | no | no branch-specific dynamic veto |
| `cand_l64a_l68b_eq8a` | survivor | 12 | `2.348e+19` | no | no branch-specific dynamic veto |
| `cand_l64a_l68b_eq8b` | survivor | 12 | `1.834e+17` | no | no branch-specific dynamic veto |
| `cand_l64b_l68a_eq8a` | survivor | 12 | `2.508e+17` | yes | caution, not veto |
| `cand_l64b_l68a_eq8b` | survivor | 12 | `2.51e+17` | no | no branch-specific dynamic veto |
| `cand_l64b_l68b_eq8a` | survivor | 12 | `4.926e+17` | no | no branch-specific dynamic veto |
| `cand_l64b_l68b_eq8b` | survivor | 12 | `5.245e+17` | yes | caution, not veto |

## Verdict

```text
DYNAMIC_SIGNATURES_DO_NOT_KILL_ANY_FIRST_LADDER_SURVIVOR
```

The dynamic signatures do not select the final BGS model. They also do not override the source/code
planning evidence.

The infinite-root reports on two L64-B candidates are caution flags. They are not treated as
candidate-killing evidence because the 0.859BC ladder had verified rank condition for every
candidate and the package has not established a source/economic contract making root magnitude a
promotion or veto criterion.

