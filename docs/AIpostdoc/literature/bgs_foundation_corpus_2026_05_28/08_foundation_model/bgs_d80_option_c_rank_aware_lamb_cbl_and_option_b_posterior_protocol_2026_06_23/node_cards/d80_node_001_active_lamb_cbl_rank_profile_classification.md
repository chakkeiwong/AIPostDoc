# D80 Node 001: Active `lamb_cbl` Rank/Profile Classification

## Question

Does the active-`lamb_cbl` failure become usable if Cholesky is replaced by a
rank-aware eigensqrt/SVD treatment?

## Evidence

Rank-aware diagnostic:

- D75 active calibrated-H retest:
  `run/d80_rank_aware_hessian_summary.tsv`
  classifies the full matrix as
  `nonfinite_surface_not_svd_repairable`.
- The same D75 active artifact has `lamb_cbl ~= 1.0e-6`, `hh=1849/1936`,
  and a full nonfinite `lamb_cbl` row/column.
- Dropping only `lamb_cbl` from the D75 active matrix leaves a finite positive
  definite 43-dimensional subspace with Cholesky pass and minimum eigenvalue
  about `0.8219`.
- D62 active `lamb_cbl` shows the same pattern: active `lamb_cbl` lower-bound
  failure is nonfinite, while dropping `lamb_cbl` leaves a finite positive
  definite subspace.
- D75-D fixed-low `lamb_cbl=0.149` is finite positive definite as a restricted
  candidate.

Profile diagnostic:

- `run/d80_lamb_cbl_profile_short_summary.tsv` evaluates fixed
  `lamb_cbl` anchors `0`, `0.05`, `0.149`, `0.5`, `1`, `2`, and `3` from the
  D75-D active-parameter mode.
- All seven points print finite initial log-posterior/log-likelihood and
  Laplace log data density values.
- Both profile traces are monotone worse as `lamb_cbl` rises: the best printed
  fixed profile point among the tested anchors is `lamb_cbl=0`.
- The generated profile variants still exit `-11` after printing the result and
  do not write `results.mat`; therefore the profile is log-output sensitivity
  evidence, not a complete Dynare replay gate.

Source anchor:

- The BGS paper states that `lambda_CBL=0` implies liquidity injections have no
  effect, and reports a low estimate `lambda_CBL=0.149`, interpreted as limited
  liquidity effects.

## Verdict

`D80_ACTIVE_LAMB_CBL_NOT_SVD_REPAIRABLE_PROFILED_BOUNDARY_CLASSIFIED`

SVD/eigendecomposition is useful as a diagnostic, but it is not a legitimate
repair for the current active-`lamb_cbl` failure because the full active matrix
contains nonfinite entries. The evidence supports treating `lamb_cbl` as a
fixed/profiled boundary/sensitivity dimension for the current code path.

The best current candidate for Option B remains D75-D:

- active: `phi_y`, `LEV`, `pac`, `theta`;
- fixed/profiled: `lamb_cbl=0.149`;
- 45 estimated dimensions;
- finite/PD covariance from D75;
- restricted pydsge/Dynare objective accounting from D76;
- bounded MH200 mechanics from D77.

## Nonclaims

- No active `lamb_cbl` posterior has been repaired.
- No full 54-row active BGS model is established.
- No posterior convergence, shock/counterfactual readiness, QE headline, or
  unique final BGS truth is claimed.
