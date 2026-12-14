# Controller Scorecards: UCB150 Valid-Tick Redo

Date: 2026-05-19

Scores are ordinal `0-3` unless otherwise noted. The score is a research priority heuristic, not a
truth claim.

## Canonical Formula

```text
raw_value =
  thesis_value
+ chapter_completion_impact
+ dependency_unlock
+ mod_candidate_unlock
+ uncertainty_reduction
+ exploration_bonus_capped
+ evidence_availability
- expected_cost
- overclaim_risk
- local_completion_risk

selection_score = raw_value + ucb_bonus
```

## Selected Nodes

| Node | thesis | chapter | dep | mod | uncert | explore | evid | cost | overclaim | local | parent visits | node visits | ucb | score | One-sentence justification |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `CH-DYN-SS-01` | 3 | 3 | 3 | 3 | 2 | 2 | 3 | 2 | 2 | 2 | 20 | 2 | 1.6 | 14.6 | Steady-state badge work unlocks `.mod` promotion while preserving diagnostic-only limits. |
| `CH-BANK-FULL-01` | 3 | 3 | 3 | 2 | 3 | 2 | 3 | 3 | 2 | 2 | 20 | 3 | 1.4 | 12.4 | Banking proof depth can prune C.71/C.76/C.77 worlds central to the QE mechanism. |
| `CH-HH-FULL-01` | 3 | 3 | 2 | 1 | 3 | 2 | 3 | 2 | 2 | 2 | 20 | 2 | 1.6 | 12.6 | Household primitives are needed to make C.52-C.57 reader-facing rather than a notation note. |
| `CH-REAL-COEFF-01` | 3 | 3 | 2 | 2 | 3 | 2 | 3 | 2 | 2 | 2 | 20 | 2 | 1.6 | 13.6 | Real-side coefficient packets convert investment/Calvo/capital proof debt into child propositions. |
| `CH-OBC-RUNTIME-01` | 3 | 2 | 3 | 3 | 3 | 3 | 3 | 2 | 3 | 2 | 20 | 1 | 1.9 | 14.9 | OBC semantics are underexplored and can prune max/product/placeholder worlds for Dynare badges. |
| `CH-DATA-CONTRACT-01` | 2 | 3 | 3 | 2 | 2 | 2 | 3 | 2 | 2 | 1 | 20 | 2 | 1.6 | 14.6 | Data-contract closure is necessary for likelihood readiness and has local public evidence. |

Supplemental process node, not counted in the 150 BGS substantive ticks:

| Node | thesis | chapter | dep | mod | uncert | explore | evid | cost | overclaim | local | parent visits | node visits | ucb | score | One-sentence justification |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `CH-TOOL-ORCH-01` | 2 | 2 | 3 | 2 | 3 | 3 | 3 | 1 | 1 | 1 | 20 | 1 | 1.9 | 14.9 | Tool requirements convert repeated process failures into executable next-system tests, but do not count as BGS domain progress. |

## Breadth Certificate

No breadth certificate is required. The run uses exactly six primary nodes, matching the prompt's
default. The breadth is justified because the six nodes are distinct chapter families and each is
budgeted for depth.
