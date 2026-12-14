# D361 Phase Result: Appendix K Late-Stage Boundary Closure

Date: 2026-07-03 HKT

Verdict: `D361_APPENDIX_K_LATE_STAGE_BOUNDARY_CLOSURE_PASS`

D361 started from the D360 Appendix K candidate and continued bounded
source-root-guarded profile/line-search construction. It did not edit source
YAML/data/model files and did not run covariance, posterior sampling, MCMC,
counterfactuals, or Appendix-output replication.

## Candidate Summary

- Final status: `late_stage_boundary_closure_pass`
- Start lprob: `-616.218936115771`
- Final lprob: `-598.7725069859783`
- Lprob gain versus D360 start: `17.446429129792705`
- Accepted moves: `221`
- Evaluation count: `4544`
- Final guard: `True:ok`
- Final cloud finite rate: `0.9901960784313726`
- Final cloud improving rate: `0.18811881188118812`
- Final best cloud gain: `0.06528445403546357`
- Final `pac`: `0.06242599999999979`
- Final `lamb_cbl`: `0.057623999999999787`
- Final top directions: `1:sig_l:minus:0.065284454;22:rho_w:plus:0.063604776;20:rho_z:plus:0.015766263;23:rho_u:minus:0.011196097;36:sig_i:plus:0.007089684;16:rho:minus:0.0062203167;38:sig_w:plus:0.0044858397;14:phi_dy:minus:0.0044083598;3:h:plus:0.0037340714;39:sig_u:minus:0.0035900113;40:sig_lk:minus:0.0035765708;46:LEV:minus:0.0033628537`

## Boundary Profile Classification

| stage | parameter | classification | best gain | best multiplier | best value |
| --- | --- | --- | --- | --- | --- |
| final | pac | interior_or_weak_profile | -0.10203395436474239 | -0.5 | 0.06002499999999979 |
| final | lamb_cbl | interior_or_weak_profile | 0.09061984685058633 | -0.5 | 0.02881199999999979 |
| final | rho_lk | interior_or_weak_profile | -0.07242268387619788 | 0.5 | 0.8500000000000003 |
| final | alpha | interior_or_weak_profile | -0.007384747898072419 | -0.5 | 0.24165740837840777 |
| final | rho_u | interior_or_weak_profile | 0.024598764656275307 | -0.5 | 0.9112499999999923 |

## Route Decision

- Route: `appendix_k_late_stage_cloud_gate_pass`
- Status: `pass`
- Evidence: final_lprob=-598.7725069859783 gain=17.446429129792705 finite=101/102 improve_rate=0.18811881188118812 best_gain=0.06528445403546357 pac=0.06242599999999979 lamb_cbl=0.057623999999999787 pac_minus=interior_or_weak_profile:-0.10203395436474239 top=1:sig_l:minus:0.065284454;22:rho_w:plus:0.063604776;20:rho_z:plus:0.015766263;23:rho_u:minus:0.011196097;36:sig_i:plus:0.007089684;16:rho:minus:0.0062203167;38:sig_w:plus:0.0044858397;14:phi_dy:minus:0.0044083598;3:h:plus:0.0037340714;39:sig_u:minus:0.0035900113;40:sig_lk:minus:0.0035765708;46:LEV:minus:0.0033628537 guard=True:ok
- Next action: plan covariance/mode-certificate preflight for the D361 Appendix K candidate

## Artifacts

- Source anchors: `run/d361_source_anchor_table.tsv`
- Baseline screen: `run/d361_baseline_screen.tsv`
- Parameter profiles: `run/d361_parameter_profiles.tsv`
- Line-search trace: `run/d361_guarded_line_search_trace.tsv`
- Round summary: `run/d361_round_summary.tsv`
- Final cloud: `run/d361_final_cloud.tsv`
- Summary: `run/d361_summary.tsv`
- Route matrix: `run/d361_route_matrix.tsv`
- JSON result: `run/d361_appendix_k_late_stage_boundary_closure_result.json`

## Nonclaims

No posterior mode, covariance, sampler readiness, Dynare agreement, Appendix K
table/figure replication, final BGS truth, paper-error proof, or committee
submission readiness is certified by D361.
