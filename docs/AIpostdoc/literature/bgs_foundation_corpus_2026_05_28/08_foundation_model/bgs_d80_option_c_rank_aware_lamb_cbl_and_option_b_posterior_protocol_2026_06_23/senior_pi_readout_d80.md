# Senior PI Readout: D80

D80 answered the Option C question enough to move forward.

Active `lamb_cbl` is still blocked. The blocker is not merely that Cholesky is
too strict; the active Hessian/covariance has nonfinite entries in the
`lamb_cbl` row/column. SVD is useful diagnostically, but it is not a valid
repair for an undefined row.

The practical result is that D75-D remains the best code candidate:

- active `phi_y`, `LEV`, `pac`, `theta`;
- fixed/profiled `lamb_cbl=0.149`;
- finite/PD mode and covariance;
- restricted pydsge/Dynare mapping;
- bounded MH mechanics already passed.

D80 also wrote the Option B posterior protocol. The next major work should be a
D81 restricted posterior run from D75-D, with explicit convergence diagnostics
and the repeated nonclaim that `lamb_cbl` is fixed/profiled.

Main remaining blockers:

| blocker | needs PI? |
| --- | --- |
| active `lamb_cbl` repair | not immediately; only revisit if we derive a new source-backed parameterization |
| D81 posterior run | needs authorization for real MCMC budget |
| shock/counterfactuals | needs later target-definition authorization |
| final unique BGS truth | not currently supportable |
