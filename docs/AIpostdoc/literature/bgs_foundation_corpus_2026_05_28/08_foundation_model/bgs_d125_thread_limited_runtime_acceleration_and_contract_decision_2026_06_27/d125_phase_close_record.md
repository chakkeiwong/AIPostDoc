# D125 Phase Close Record

Date: 2026-06-27

## Verdict

```text
D125_TWO_LONG_REPLICATE_RESTRICTED_REPORT_GATE_PASS_WITH_NONCLAIMS
```

D125 repairs the D124 runtime blocker for the restricted fixed-low-`lamb_cbl`
posterior lane by using a clean thread-limited four-process environment. It
does not close the overall BGS project and does not certify final BGS truth.

## Decision Table

| decision | status | evidence |
| --- | --- | --- |
| thread-limited runtime gate | pass | both independent `64 x 8192` replicates completed under `OMP_NUM_THREADS=1`, `OPENBLAS_NUM_THREADS=1`, `MKL_NUM_THREADS=1`, and `NUMEXPR_NUM_THREADS=1`. |
| HDF completion gate | pass | both long backends record actual `mcmc.attrs["iteration"]=8192`, not merely allocated HDF shape. |
| finite log-probability gate | pass | both completed long backends have finite log probabilities. |
| acceptance gate | pass | seed `12511` acceptance `0.1910419464`; seed `12512` acceptance `0.1893749237`; both exceed the `0.05` floor. |
| tau-reportable gate | pass | seed `12511` min `nsteps/(50*tau)=0.8124909538`; seed `12512` min `nsteps/(50*tau)=0.5009637098`; both exceed the `0.50` reportable floor. |
| tau-strong gate | fail | neither two-replicate evidence clears the `1.00` strong floor; D125 is reportable, not strong. |
| log-probability neighborhood gate | pass | best log-probability spread is `1.2456403618`, below the `10.0` veto threshold. |
| replicate compatibility gate | pass | worst parameter median-spread/pooled-sd is `0.1277304837` for `phiss`, below the `2.5` veto threshold. |
| restricted report gate | pass with nonclaims | two independent long replicates pass the predeclared restricted-lane report checks. |
| overall final code/doc gate | not closed by D125 | active `lamb_cbl`, fully active 54-row surface, shock/counterfactual readiness, unique final BGS truth, and final consolidated report remain outside D125. |

## Key Runtime Evidence

| field | seed 12511 | seed 12512 |
| --- | ---: | ---: |
| chain shape | `8192 x 64 x 45` | `8192 x 64 x 45` |
| finite log probabilities | `True` | `True` |
| accepted moves | `100161` | `99287` |
| acceptance fraction | `0.1910419464` | `0.1893749237` |
| maximum rough tau | `201.6514759` | `327.0496381` |
| minimum `nsteps/(50*tau)` | `0.8124909538` | `0.5009637098` |
| log-probability maximum | `-1123.1068394` | `-1121.8611990` |

The bottleneck tau row is `rho_lk` in seed `12512`, with rough tau
`327.0496381` and `nsteps/(50*tau)=0.5009637098`.

## Artifacts

| artifact | role |
| --- | --- |
| `run/output/d125_long_64w8192_4p_seed12511_64w8192_4p.h5` | first completed long backend |
| `run/output/d125_long2_64w8192_4p_seed12512_64w8192_4p.h5` | second completed independent long backend |
| `run/d125_first_long_replicate_result_seed12511.json` | first replicate machine-readable result |
| `run/d125_second_long_replicate_result_seed12512.json` | second replicate machine-readable result |
| `run/d125_first_long_replicate_summary_seed12511.tsv` | first replicate summary |
| `run/d125_second_long_replicate_summary_seed12512.tsv` | second replicate summary |
| `run/d125_first_long_parameter_summary_seed12511.tsv` | first replicate parameter summary |
| `run/d125_second_long_parameter_summary_seed12512.tsv` | second replicate parameter summary |
| `run/d125_two_long_replicate_comparison_result.json` | two-replicate decision record |
| `run/d125_two_long_replicate_summary.tsv` | two-replicate runtime and tau summary |
| `run/d125_two_long_parameter_spread_summary.tsv` | parameter-spread compatibility table |
| `run/d125_two_long_replicate_comparison.py` | package-local comparison utility |
| `d125_progress_ledger.md` | heartbeat and supervision ledger |

## Interpretation

D125 materially changes the restricted posterior lane. D119/D121 had a coherent
but under-budgeted restricted fixed-low-`lamb_cbl` posterior diagnostic; D124
identified runtime as the obstacle. D125 shows that the thread-limited
four-process path can complete the two fresh long replicates required by the
restricted report contract, and the two long replicates pass the reportable
diagnostics.

The evidence is narrow. It supports reporting the current restricted
fixed-low-`lamb_cbl` candidate family under explicit nonclaims. It does not
repair active `lamb_cbl`, does not establish a fully active 54-row BGS surface,
does not certify shock extraction or counterfactuals, and does not prove a
unique BGS truth.

## Next Frontier

```text
D126_CURRENT_BEST_RESTRICTED_POSTERIOR_AND_CODE_DOC_CONSOLIDATION
```

D126 should consolidate the current best runnable code artifacts and the D125
restricted posterior evidence into a senior-PI-readable current-status report.
It must keep active `lamb_cbl` and full-54 claims blocked unless separate gates
pass.

## Nonclaims

```text
No active lamb_cbl repair.
No fully active 54-parameter BGS model.
No final unique BGS truth.
No shock extraction.
No counterfactual readiness.
No QE/CBL headline replication.
No source YAML/data/model edit.
No posterior strong-tau claim.
No overall project completion claim from D125 alone.
```
