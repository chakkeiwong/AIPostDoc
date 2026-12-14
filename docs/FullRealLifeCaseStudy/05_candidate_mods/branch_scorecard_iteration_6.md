# Branch Scorecard: Iteration 6 Real-Side Frontier

Date: 2026-05-15T23:05:00+08:00

Status: diagnostic frontier survived. No full model, Dynare solve, OBC runtime, data, or TFP readiness claim.

| Branch | Status | Eq/Var | Residual Smoke | Main Boundary | Decision |
| --- | --- | ---: | --- | --- | --- |
| `bgs-branch-iter06-a` | diagnostic_real_side_frontier_survived_minimal_shock_processes | 31/31 | 29 ok, 2 unsupported, max 0.0 | actual-side investment/capital/Phillips closure | survived diagnostic only |
| `bgs-branch-iter06-b` | diagnostic_actual_side_frontier_survived_with_boundary_drivers | 41/41 | 39 ok, 2 unsupported, max 0.0 | household consumption/labor closure | survived diagnostic only |
| `bgs-branch-iter06-c` | diagnostic_output_gap_frontier_survived_with_flexible_boundary_drivers | 52/52 | 50 ok, 2 unsupported, max 0.0 | complete household consumption/labor closure | survived diagnostic only |

Interpretation: Iteration 6 confirms that the financial closure branch can be expanded
toward real-side closure in controlled slices. The broadest surviving branch is
`bgs-branch-iter06-c`, but it remains a diagnostic branch because important
household/labor/production, OBC, data, likelihood, and TFP layers are still boundaries.
