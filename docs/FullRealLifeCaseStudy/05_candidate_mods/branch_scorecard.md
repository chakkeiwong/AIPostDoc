# Branch Scorecard: Iteration 1

Date: 2026-05-15T09:48:45+08:00
Status: one branch survived static evidence, one blocked, one pruned

## Summary

No diagnostic `.mod` files were generated. That is the correct outcome for this iteration because
every executable branch would require hidden closure assumptions. The useful result is evidence
collection and pruning, not prototype generation.

| Branch | Status | Main result | Next action |
| --- | --- | --- | --- |
| `bgs-branch-iter01-a` | `branch_survived` | Strongest static witness branch; C.56 candidate YAML counterpart found at line 35. | Loop back to Phase 4 derivations for C.80, C.76, C.56. |
| `bgs-branch-iter01-b` | `branch_blocked` | Literal paper world remains plausible but not testable without primitive derivations. | Derive max/ZLB, banking net worth, and bond FOC before `.mod`. |
| `bgs-branch-iter01-c` | `branch_pruned` | Reduced subset removes the QE/banking mechanism. | Do not continue for this pilot objective. |

## Scores

| Branch | Algebra | Witness | Closure | Diagnostics | Minimal Assumptions | Economic Plausibility | TFP Portability |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `bgs-branch-iter01-a` | 3 | 4 | 1 | 1 | 2 | 3 | 1 |
| `bgs-branch-iter01-b` | 2 | 3 | 0 | 0 | 1 | 3 | 0 |
| `bgs-branch-iter01-c` | 3 | 3 | 0 | 0 | 2 | 0 | 0 |

## Interpretation

The leading branch is `bgs-branch-iter01-a`, but only as a static-evidence survivor. It should not
be promoted to a corrected model. The new C.56 witness changes the next derivation agenda: C.56 is
no longer a pure missing-counterpart issue, but a mapping-validation issue.

## Iteration Decision

`loop_back_to_phase4`.

Another iteration is justified after targeted primitive derivations:

- C.80 complementarity/OBC semantics;
- C.76 banker net-worth law;
- C.56 household government-bond FOC mapped to YAML line 35.
