# D431 Phase Result: Appendix J Mode-Readiness Closure

Date: 2026-07-05 HKT

Verdict: `D431_APPENDIX_J_CURVATURE_PARTIAL_NOT_SAMPLER_READY`

D431 evaluates the two D351 Appendix J endpoints with a bounded diagonal
curvature/mode-readiness diagnostic. It does not run MCMC, does not compute a
full Hessian, and does not reproduce Tables J.4--J.5 or Figures J.11--J.12.

## Endpoint Results

- `appendix_j_strict_1983q1_2008q2`: `curvature_partial_not_sampler_ready_positive_directions`, finite curvature `45/45`, negative `44`, positive `1`, worst positive `51.46856391775136`.
- `appendix_j_strict_1983q1_2008q3`: `curvature_partial_not_sampler_ready_positive_directions`, finite curvature `45/45`, negative `44`, positive `1`, worst positive `112.65972168985152`.

## Route Matrix

| seed | classification | evidence | committee effect |
| --- | --- | --- | --- |
| appendix_j_strict_1983q1_2008q2 | curvature_partial_not_sampler_ready_positive_directions | finite=45/45 negative=44 positive=1 worst_positive=51.46856391775136 d351_best_gain=0.19991848686663616 residual=0.0 | finite and mostly mode-like but positive curvature blocks sampler promotion |
| appendix_j_strict_1983q1_2008q3 | curvature_partial_not_sampler_ready_positive_directions | finite=45/45 negative=44 positive=1 worst_positive=112.65972168985152 d351_best_gain=0.2555421947192258 residual=0.0 | finite and mostly mode-like but positive curvature blocks sampler promotion |

## Interpretation

Appendix J remains a constructible but pre-posterior lane unless a future
bounded covariance/posterior plan is separately justified with a same-endpoint
output contract. A finite diagonal-curvature diagnostic is not same-object
Appendix J replication.

## Nonclaims

No posterior mode, covariance matrix, sampler convergence, Table J.4--J.5,
Figures J.11--J.12, paper-error claim, final BGS truth claim, or overall
committee-submission completion is certified.
