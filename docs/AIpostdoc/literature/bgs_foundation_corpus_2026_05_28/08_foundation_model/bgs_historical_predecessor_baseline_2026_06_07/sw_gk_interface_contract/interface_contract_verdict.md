# SW-GK Interface Contract Verdict

Date: 2026-06-07

Block ID:

```text
MS00C3D_SW_GK_INTERFACE_CONTRACT
```

## Decision Table

| field | verdict |
| --- | --- |
| decision | accept the SW-GK interface package as a local predecessor-structure contract after accepted GK graft review and accepted interface review |
| primary criterion status | `PASS_LOCAL`: q/asset price, rate/timing, capital stock/holdings/services, resource/output-gap/observables, and known candidate breaks are recorded |
| veto diagnostic status | `PASS_LOCAL`: no candidate model, no pydsge/Dynare runtime, no YAML-as-truth claim, no thesis/PDF claim |
| main uncertainty | whether future candidate generation should prioritize source-faithful or code-faithful branches for SW eq. (8), BGS line 64, and BGS line 68 |
| next justified action | run bounded review of this interface package, then open controlled BGS candidate worlds only for named breaks if review accepts |
| what is not concluded | no singleton BGS model, no corrected BGS model, no executable BGS `.mod`, no runtime validation, no empirical replication, no thesis progress |

## Gate Checks

| gate item | status | evidence |
| --- | --- | --- |
| q/asset-price contract | `PASS_LOCAL` | `q_and_capital_asset_price_contract.md` |
| rate/timing/risk-premium contract | `PASS_LOCAL` | `rate_taxonomy_and_timing_contract.md` |
| capital stock/holdings/services contract | `PASS_LOCAL` | `capital_stock_holdings_services_contract.md` |
| resource/output-gap/observable contract | `PASS_LOCAL` | `resource_output_gap_observable_contract.md` |
| SW eq. (8) candidate split recorded | `PASS_LOCAL` | `candidate_breaks_eq8_and_line68_contract.md` |
| BGS line-64 timing break recorded | `PASS_LOCAL` | `candidate_breaks_eq8_and_line68_contract.md` |
| BGS line-68 candidate split recorded | `PASS_LOCAL` | `candidate_breaks_eq8_and_line68_contract.md` |
| canonical-versus-delta ID authority recorded | `PASS_LOCAL` | `README.md`; `q_and_capital_asset_price_contract.md` |
| candidate generation authorized | `FAIL_EXPECTED` | interface review accepted as substrate, but candidate package has not been created and runtime remains deferred |
| runtime validation authorized | `NOT_AUTHORIZED` | pydsge/Dynare deferred |

## Narrow Verdict

```text
MS00C3D_SW_GK_INTERFACE_CONTRACT_REVIEWED_LOCAL_PASS
SW2007_MACRO_AND_GK_BANK_QE_INTERFACES_RECORDED
TOKEN_MATCHING_FORBIDDEN_BEFORE_CANDIDATE_SEARCH
EQ8_LINE64_AND_LINE68_CANDIDATE_BREAKS_RECORDED
CANDIDATE_WORLD_GENERATION_REQUIRES_CONTROLLED_CANDIDATE_PACKAGE
PYDSGE_RUNTIME_REMAINS_DEFERRED
NO_THESIS_PROGRESS_OR_NEW_PDF
```

## Next Frontier

After review acceptance, create a controlled candidate-world package with only named branches:

```text
bgs_controlled_candidate_worlds/
  README.md
  candidate_world_registry.md
  candidate_world_A_source_faithful_static_contract.md
  candidate_world_B_code_faithful_static_contract.md
  static_residual_diagnostic_plan.md
  candidate_world_verdict.md
```

Do not run pydsge, Dynare, likelihood, posterior, MCMC/HMC, or PDF generation at this stage.
