# Branch Report: bgs-branch-iter01-c

Date: 2026-05-15T09:48:45+08:00
Status: branch_pruned; diagnostic `.mod` not generated

## Branch Hypothesis

Reduced high-confidence subset candidate:

- Exclude OBC/ZLB policy semantics.
- Exclude banking net-worth dynamics.
- Exclude C.56 household government-bond-share condition.
- Keep only the Phase 4 high-confidence non-financial/production evidence packet.
- Treat measurement as formula-level only.

## Static Diagnostics Attempted

- Checked whether the reduced subset still answers the BGS/QE banking research-salvage question.
- Checked whether the excluded blocks are peripheral or central to the target mechanism.
- Checked whether a diagnostic `.mod` would be a useful branch test under the current objective.

## Results

- `fail`: research-salvage relevance. Removing OBC/ZLB, banking net worth, and the bond-share block
  removes the QE/banking mechanism under evaluation.
- `blocked`: a diagnostic `.mod` for the remaining subset would require extra closures and would
  test a toy parser/math benchmark rather than the BGS/QE banking mechanism.
- `not_generated`: no diagnostic `.mod` was created.

## Evidence Interpretation

This branch is useful as a warning against local optimization. A closed-looking reduced artifact
could be attractive to generate, but it would not answer the research question. The correct action is
to prune this branch for the BGS pilot and keep it only as a possible future parser/math benchmark
under a separate objective.

## Branch Score

- algebraic consistency: 3
- witness consistency: 3
- closure without invention: 0
- diagnostic success: 0
- minimal assumptions: 2
- economic plausibility: 0
- TFP portability: 0

## Decision

`branch_pruned`.

Do not spend more of the BGS research-salvage budget on this branch unless the user explicitly asks
for a separate reduced benchmark exercise.
