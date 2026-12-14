# Learner Reconstruction Notes

Date: 2026-07-13

## Two-Minute Mechanism

The divisible model lets every worker vary hours smoothly. Hansen's
indivisible model instead lets each person work fixed hours or not work. A
lottery determines who works, and complete insurance equalizes consumption.
For a continuum of households, the work probability becomes aggregate hours.
This transformation makes aggregate utility linear in leisure, so employment
responds much more than in the divisible benchmark even if individual
preferences have ordinary curvature.

## What A Learner Must Derive

1. Factor prices from Cobb-Douglas production.
2. The common consumption Euler equation.
3. The two different labor FOCs.
4. Equation (14) from equations (9)-(10).
5. The common capital-hours ratio and branch-specific steady hours.
6. Why the code's `k(-1)` is the paper's `k_t`.
7. Why the two linear solution outputs need not come from the same
   approximation algorithm.

## Where The Paper Is Compressed

- It states rather than displays the planner FOCs.
- Footnote 15 contains the steady-state algebra.
- Footnote 16 contains reproduction-critical approximation scales.
- The Appendix supplies assumptions behind complete insurance.
- Table 1's note, not the main prose, defines Monte Carlo aggregation.

## Questions Phase 03 Must Answer

- Does paper-timed capital recover the near-zero correlation?
- How sensitive are moments to rounded `h_0`, initialization, and seeds?
- Are stored simulations logged but unfiltered before the helper runs?
- How much of any remaining difference is solution method versus stochastic
  law?

Until those questions are run, a learner may conclude that the candidate code
captures the core mechanism, but not that it exactly replicates Hansen.
