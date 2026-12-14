# BGS D77 Leading D75-D Candidate Consolidation And Posterior Preflight

Date: 2026-06-23

D77 consolidates the post-D76 state and runs a bounded MH200 mechanics/readiness
probe from the D75-D mode. It does not claim posterior convergence.

## Verdict

```text
D77_D75D_LEADING_RESTRICTED_CANDIDATE_AND_MH200_READINESS_PASS_WITH_NONCLAIMS
```

## Main Artifacts

| role | path |
| --- | --- |
| plan | `docs/plans/bgs_d77_leading_d75d_candidate_consolidation_and_posterior_preflight_plan_2026_06_23.md` |
| runner | `run/d77_consolidate_and_mh200_preflight.py` |
| candidate comparison | `run/d77_candidate_comparison.tsv` |
| MH200 `.mod` | `local_inputs/d77_d75d_mh200.mod` |
| MH200 chain | `local_inputs/d77_d75d_mh200/metropolis/d77_d75d_mh200_mh1_blck1.mat` |
| MH200 summary | `run/d77_mh200_summary.tsv` |
| phase result | `d77_phase_result.md` |
| senior PI readout | `senior_pi_readout_d77.md` |

## Nonclaims

No posterior convergence, no posterior validity, no active `lamb_cbl` repair,
no full 54-row model, no shock/counterfactual readiness, and no final BGS truth
claim.
