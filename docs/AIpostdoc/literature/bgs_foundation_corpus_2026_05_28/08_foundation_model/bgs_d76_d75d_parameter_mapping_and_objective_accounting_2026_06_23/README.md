# BGS D76 D75-D Parameter Mapping And Objective Accounting

Date: 2026-06-23

D76 continues from D75. It tests whether the D75-D fixed-low
`lamb_cbl=0.149` four-active sensitivity is only a Dynare artifact or can also
be represented on a restricted pydsge surface.

## Verdict

```text
D76_D75D_RESTRICTED_PYDSGE_MAPPING_AND_OBJECTIVE_ACCOUNTING_PASS_WITH_NONCLAIMS
```

## Main Artifacts

| role | path |
| --- | --- |
| plan | `docs/plans/bgs_d76_d75d_parameter_mapping_and_objective_accounting_plan_2026_06_23.md` |
| runner | `run/d76_d75d_mapping_objective_accounting.py` |
| restricted pydsge YAML | `local_inputs/bgs_rnk_exo_l68a_d75d_restricted.yaml` |
| matched-H Dynare replay | `local_inputs/d76_d75d_matchedH_replay.mod` |
| result JSON | `run/d76_d75d_mapping_objective_accounting_result.json` |
| objective accounting | `run/d76_objective_accounting.tsv` |
| parameter mapping | `run/d76_parameter_surface_mapping.tsv` |
| phase result | `d76_phase_result.md` |
| gap ledger | `d76_gap_ledger.md` |
| senior PI readout | `senior_pi_readout_d76.md` |

## Nonclaims

No active `lamb_cbl` repair, no full 54-parameter model, no posterior
validity/convergence, no shock/counterfactual readiness, no pydsge-Dynare
equivalence beyond the narrow accounting check, and no final BGS truth claim.
