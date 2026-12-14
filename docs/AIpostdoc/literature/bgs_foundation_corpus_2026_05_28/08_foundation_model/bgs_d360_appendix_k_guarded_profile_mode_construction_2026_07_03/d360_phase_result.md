# D360 Phase Result: Appendix K Guarded Profile Mode Construction

Date: 2026-07-03 HKT

Verdict: `D360_APPENDIX_K_GUARDED_PROFILE_MODE_CONSTRUCTION_PARTIAL`

D360 started from the D357 best Appendix K source-root-guarded candidate and
ran bounded profile/line-search construction under the same source-root and
positivity guards. It did not edit source YAML/data/model files and did not run
covariance, posterior sampling, MCMC, counterfactuals, or Appendix-output
replication.

## Candidate Summary

- Final status: `guarded_profile_construction_partial`
- Start lprob: `-1168.1961320082398`
- Final lprob: `-616.218936115771`
- Lprob gain versus D357 start: `551.9771958924688`
- Accepted moves: `513`
- Evaluation count: `9602`
- Final guard: `True:ok`
- Final cloud finite rate: `0.9901960784313726`
- Final cloud improving rate: `0.31683168316831684`
- Final best cloud gain: `0.2792196076467235`
- Final top directions: `45:pac:minus:0.27921961;24:rho_lk:plus:0.14287238;7:alpha:minus:0.14004749;23:rho_u:minus:0.09201736;3:h:plus:0.091776059;31:mu_w:plus:0.068568301;46:LEV:plus:0.061368464;9:zeta_w:minus:0.041499502;10:Phi_p:plus:0.037969378;0:sig_c:minus:0.033003913;36:sig_i:plus:0.023220127;8:zeta_p:plus:0.021666718`

## Profile Classification

| stage | parameter | classification | best gain | best multiplier | best value |
| --- | --- | --- | --- | --- | --- |
| initial | sig_cbl | monotone_edge_pressure | 171.22736179051765 | 128.0 | 0.24750981738829084 |
| final | sig_cbl | interior_or_weak_profile | 0.021793457100784508 | 16.0 | 0.5653649296667101 |
| final | rho_z | interior_or_weak_profile | 0.057714338677442356 | 0.5 | 0.9937499999999965 |
| final | mean_term_spread | interior_or_weak_profile | 0.048548919946028946 | 4.0 | 0.4977826989576335 |
| final | lamb_cbl | interior_or_weak_profile | 0.11062896085525153 | -0.5 | 0.02881199999999979 |

## Route Decision

- Route: `appendix_k_unfinished_pre_mode_construction`
- Status: `pre_mode_incomplete`
- Evidence: final_lprob=-616.218936115771 gain=551.9771958924688 finite=101/102 improve_rate=0.31683168316831684 best_gain=0.2792196076467235 top=45:pac:minus:0.27921961;24:rho_lk:plus:0.14287238;7:alpha:minus:0.14004749;23:rho_u:minus:0.09201736;3:h:plus:0.091776059;31:mu_w:plus:0.068568301;46:LEV:plus:0.061368464;9:zeta_w:minus:0.041499502;10:Phi_p:plus:0.037969378;0:sig_c:minus:0.033003913;36:sig_i:plus:0.023220127;8:zeta_p:plus:0.021666718 guard=True:ok
- Next action: continue bounded source-root-guarded construction only if remaining top directions are source-backed and not guard artifacts

## Artifacts

- Baseline screen: `run/d360_baseline_screen.tsv`
- Parameter profiles: `run/d360_parameter_profiles.tsv`
- Line-search trace: `run/d360_guarded_line_search_trace.tsv`
- Round summary: `run/d360_round_summary.tsv`
- Final cloud: `run/d360_final_cloud.tsv`
- Summary: `run/d360_summary.tsv`
- Route matrix: `run/d360_route_matrix.tsv`
- JSON result: `run/d360_appendix_k_guarded_profile_mode_construction_result.json`

## Nonclaims

No posterior mode, covariance, sampler readiness, Dynare agreement, Appendix K
table/figure replication, final BGS truth, paper-error proof, or committee
submission readiness is certified by D360.
