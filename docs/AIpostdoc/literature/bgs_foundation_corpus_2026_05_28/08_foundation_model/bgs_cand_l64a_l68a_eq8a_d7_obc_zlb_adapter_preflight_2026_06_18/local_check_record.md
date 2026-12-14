# Local Check Record

Date: 2026-06-18

## Checks

| check | verdict | evidence |
| --- | --- | --- |
| package plan exists | PASS | `docs/plans/bgs_cand_l64a_l68a_eq8a_d7_obc_zlb_adapter_preflight_plan_2026_06_18.md` |
| master row exists | PASS | row `0.859CT` added before execution |
| source candidate hash recorded | PASS | `a8f261f1cae527974f92e2a8d413ace5767ce9c59f3e68b09f5c0d26e275638c` |
| isolated adapter hash recorded | PASS | `243c5a404fb6b1129374c196ff62a1d69bd4fe4bc5bb89c8c4e97ee9d6ad2f19` |
| adapter contract exists | PASS | `obc_zlb_semantics_adapter_contract.md` |
| transform record exists | PASS | `adapter_transform_record.md` |
| slack row exists | PASS | adapter has `relax='ZLB'` row `r = rn` |
| binding row exists | PASS | adapter has `bind='ZLB'` row `r = x_bar` |
| constraints block exists | PASS | adapter has `occbin_constraints` with `bind rn < x_bar; relax rn >= x_bar` |
| parser command exit | PASS | parser exited 0 |
| parser stderr | PASS | empty |
| parse JSON exists | PASS | `run/cand_l64a_l68a_eq8a_d7_obc_adapter/model/json/modfile.json` exists |
| parsed OccBin indicator visible | PASS | JSON contains `occbin_ZLB_bind` |
| parsed slack/bind equations visible | PASS | JSON contains transformed equations using `occbin_ZLB_bind` |
| active runtime command scan | PASS | no active-line hits for `resid`, `steady`, `check`, `model_diagnostics`, `occbin_solver`, `stoch_simul`, `perfect_foresight`, or `estimation` |
| all-eight carry-forward | PASS_WITH_LIMITS | transform record states all eight finite candidates remain retained |
| `L64-C` boundary carry-forward | PASS | transform record keeps `L64-C` as source boundary |

## Tool Limit

`jq` was unavailable in this shell, so structured JSON queries were not used. The fallback checks
used file existence, Dynare parser exit/output, and focused `rg` scans of the generated JSON.

## Non-Claims

```text
NO_OCCBIN_SOLVER_RUN
NO_PYDSGE_RUN
NO_OBC_ZLB_VALIDATION
NO_POLICY_SIMULATION
NO_BRANCH_TRUTH
NO_BGS_CORRECTNESS_CLAIM
NO_EXECUTABLE_READINESS_CLAIM
NO_RUNTIME_READINESS_CLAIM
```

## Verdict

```text
LOCAL_PASS_WITH_LIMITS_FOR_D7_ADAPTER_PREFLIGHT
```

