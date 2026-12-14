# D119 Phase Close Record

Date: 2026-06-27

## Verdict

```text
D119_RESTRICTED_POSTERIOR_DIAGNOSTIC_BLOCKED_BY_TAU_BUDGET_NOT_MODEL_COHERENCE
```

D119 closes the first longer restricted fixed-low-`lamb_cbl` posterior diagnostic
after the D117 diagnostic-contract repair and D118 lane decision. It does not
close the overall BGS project and does not certify posterior validity.

## Decision Table

| decision | status | evidence |
| --- | --- | --- |
| setup and dimension gate | pass | 45-dimensional restricted surface loaded with 45 priors and 186 data rows. |
| finite/moving gate | pass | both `64 x 2048 x 45` backends have finite log probabilities and accepted moves. |
| acceptance gate | pass | acceptance fractions are `0.2313` and `0.2151`, above the `0.05` floor. |
| replicate compatibility gate | pass | worst watched median-spread/pooled-sd is `0.4400`, below the `2.5` veto threshold. |
| log-probability neighborhood gate | pass | best log-probability spread is `1.3725`, below the `10.0` veto threshold. |
| integrated-time report gate | fail | minimum `nsteps/(50*tau)` is `0.1635` for seed `11911` and `0.1362` for seed `11912`, below the `0.50` reportable threshold. |
| restricted-candidate report gate | blocked | all coherence gates pass, but tau budget is insufficient under the predeclared evidence contract. |
| overall final code/doc gate | blocked | active `lamb_cbl`, full-54 surface, posterior validity, shock/counterfactuals, and final-report gates remain unresolved. |

## Key Runtime Evidence

| field | seed 11911 | seed 11912 |
| --- | ---: | ---: |
| chain shape | `2048 x 64 x 45` | `2048 x 64 x 45` |
| finite log probabilities | `True` | `True` |
| accepted moves | `30317` | `28190` |
| acceptance fraction | `0.2313003540` | `0.2150726318` |
| maximum rough tau | `250.5576482` | `300.7737569` |
| minimum `nsteps/(50*tau)` | `0.1634753531` | `0.1361820939` |
| log-probability maximum | `-1122.7124905` | `-1124.0849872` |

The worst pooled parameter tau row is `rho_lk`, with maximum rough tau
`300.7737569` and minimum `nsteps/(50*tau)=0.1361820939`.

## Artifacts

| artifact | role |
| --- | --- |
| `run/d119_a1_longer_lane_a_replicates_result.json` | machine-readable D119 verdict and decision booleans |
| `run/d119_a1_longer_lane_a_replicate_summary.tsv` | replicate-level acceptance, log-probability, and tau summary |
| `run/d119_a1_longer_lane_a_parameter_replicate_summary.tsv` | seed-by-parameter posterior summary and rough tau |
| `run/d119_a1_longer_lane_a_watched_spread_summary.tsv` | watched-parameter between-replicate spread diagnostics |
| `run/d119_a1_longer_lane_a_pooled_parameter_summary.tsv` | pooled parameter summaries and tau bottlenecks |
| `run/output/d119_a1_lane_a_seed11911_64w2048.h5` | first long DIME backend |
| `run/output/d119_a1_lane_a_seed11912_64w2048.h5` | second long DIME backend |
| `node_cards/d119_node_a1_longer_lane_a_replicates.md` | compact node card |

## Interpretation

D119 is a constructive blocked result. It does not point to a new source-equation
failure, and it does not justify source YAML/data/model edits. The run says the
restricted fixed-low-`lamb_cbl` surface remains finite, moving, and replicate
compatible, but the posterior diagnostic budget is too short relative to the
rough integrated autocorrelation time.

The next legitimate debugging work is therefore method-backed and same-lane:
either continue/extend the same restricted posterior diagnostics to the tau
budget needed by the predeclared report gate, or design a bounded mixing repair
whose evidence contract still treats tau and replicate compatibility as primary
diagnostics. Active `lamb_cbl` remains a separate D120/D121-style source/model
design problem.

## Next Frontier

```text
D121_RESTRICTED_POSTERIOR_TAU_BUDGET_CONTINUATION_OR_MIXING_REPAIR_PROTOCOL
```

The D121 entry condition is that D119 passed finite/movement, acceptance,
replicate compatibility, and log-probability neighborhood gates, while failing
only the integrated-time report gate.

## Nonclaims

```text
No posterior convergence or validity.
No final debugged BGS code.
No final BGS document.
No active lamb_cbl repair.
No full 54-parameter BGS model.
No proof liquidity effects are zero.
No pydsge-Dynare exact objective equivalence.
No shock extraction.
No counterfactual readiness.
No QE/CBL headline replication.
No final unique BGS truth.
No source YAML/data/model edit.
No overall project completion claim.
```
