# D77 Phase Result: Leading D75-D Candidate And MH200 Readiness

Date: 2026-06-23

## Verdict

```text
D77_D75D_LEADING_RESTRICTED_CANDIDATE_AND_MH200_READINESS_PASS_WITH_NONCLAIMS
D77_NO_POSTERIOR_CONVERGENCE_CLAIM
D77_NO_OVERALL_BGS_COMPLETION_CLAIM
```

D77 consolidates the new post-D76 state: D75-D is the current leading
restricted matched candidate. It dominates D63/D64 for the current endpoint
because it jointly activates `phi_y`, `LEV`, `pac`, and `theta`, while D63 and
D64 remain useful controls/predecessors.

## Candidate Status

| candidate | active key dimensions | status after D77 |
| --- | --- | --- |
| D63/D74 | `phi_y`, `LEV` | control/predecessor |
| D64/D74 | `pac`, `theta` | control/predecessor |
| D75-D/D76 | `phi_y`, `LEV`, `pac`, `theta` | leading restricted matched candidate |

D75-D still fixes/defer these nine rows:

```text
lamb_cbl=0.149
mean_spread=0.5739
mean_term_spread=0.1975
rho_g=0.8
rho_gz=0.01
rho_i=0.5
rho_w=0.7
rho_z=0.7
zeta_w=0.7
```

## MH200 Readiness Evidence

| item | value |
| --- | ---: |
| parser return code | 0 |
| Dynare return code | 0 |
| chain draws | 200 |
| parameter dimension | 45 |
| finite parameter entries | 9000 / 9000 |
| finite log posterior entries | 200 / 200 |
| logpo2 min | -1060.6886989805773 |
| logpo2 median | -1057.0112325632388 |
| logpo2 max | -1052.3290585195928 |
| unique-row proxy | 166 |

This is a bounded mechanics/readiness pass only. It is not a convergence,
mixing, or posterior validity result.

## Current Code Artifacts

| role | path |
| --- | --- |
| leading Dynare candidate | `../bgs_d75_remaining_blocker_resolution_2026_06_23/local_inputs/d75d_joint.mod` |
| matched-H no-MCMC replay | `../bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/local_inputs/d76_d75d_matchedH_replay.mod` |
| restricted pydsge YAML | `../bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/local_inputs/bgs_rnk_exo_l68a_d75d_restricted.yaml` |
| bounded MH200 readiness `.mod` | `local_inputs/d77_d75d_mh200.mod` |
| bounded MH200 chain | `local_inputs/d77_d75d_mh200/metropolis/d77_d75d_mh200_mh1_blck1.mat` |

## Remaining Blockers

| blocker | status | next legitimate path |
| --- | --- | --- |
| active `lamb_cbl` | still blocked | new source/code parameterization or report as nonidentified/fixed sensitivity |
| full 54-row surface | still blocked | source-backed restoration plan only; no blind optimizer branch |
| posterior convergence | not established | needs a real posterior protocol with convergence diagnostics and explicit budget |
| shock/counterfactual replication | not authorized and not supported yet | requires posterior protocol and exact target definitions |
| final report/doc | needs refresh around D75-D/D76/D77 | write a senior-PI-readable candidate report with D75-D as leading restricted candidate |

## Nonclaims

```text
No active lamb_cbl estimation is repaired.
No full 54-parameter BGS model is established.
No posterior convergence or validity is established.
No shock extraction or counterfactual readiness is established.
No unique final BGS truth is claimed.
D77 is a continuation phase, not overall project completion.
```
