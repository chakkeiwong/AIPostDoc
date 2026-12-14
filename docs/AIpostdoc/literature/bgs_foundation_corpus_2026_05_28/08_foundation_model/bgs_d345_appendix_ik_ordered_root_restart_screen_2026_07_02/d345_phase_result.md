# D345 Phase Result: Appendix I/K Ordered-Root Restart Screen

Date: 2026-07-02

Verdict: `D345_ORDERED_ROOT_RESTART_NOMINATES_CANDIDATE`

D345 tested bounded, source-backed asymmetric QE root restarts after D344. It
did not edit source YAML/data/model files and did not run covariance
construction, MCMC, posterior sampling, counterfactuals, or Appendix I/K
replication commands.

## Route Matrix

| seed | status | evidence | committee effect | nonclaim | next action |
| --- | --- | --- | --- | --- | --- |
| appendix_i_endogenous_qe_source_seed | ordered_root_restart_preserves_blocker | no restart passed; best_observed=yaml_calibration finite=112/112 improve_rate=0.4732142857142857 best_gain=6.667461590237053 base_error= | Appendix I/K remain pre-sampler with root blocker | not posterior mode, covariance, sampler, appendix replication, or paper-error evidence | preserve Appendix I/K root-geometry blocker or plan deeper method escalation |
| appendix_k_extended_1983q1_2019q4 | ordered_root_restart_nominates_candidate | best=hybrid_mid_high finite=108/108 improve_rate=0.49074074074074076 best_gain=12.092622763178952 lprob_gain_vs_d341=3338.2845840985838 | Appendix I/K remain pre-sampler; restart can nominate only a next diagnostic candidate | not posterior mode, covariance, sampler, appendix replication, or paper-error evidence | successor bounded continuation/covariance-preflight plan may use nominated candidate |

## Artifacts

- Screen table: `run/d345_ordered_root_restart_screen.tsv`
- Cloud table: `run/d345_ordered_root_restart_cloud.tsv`
- Route table: `run/d345_ordered_root_restart_route_matrix.tsv`
- JSON result: `run/d345_appendix_ik_ordered_root_restart_result.json`

## Nonclaims

- No Appendix I/K posterior mode, covariance, or sampler readiness is
  certified.
- No Appendix I/K table/figure replication is certified.
- No source YAML edit or published-paper error claim is made.
