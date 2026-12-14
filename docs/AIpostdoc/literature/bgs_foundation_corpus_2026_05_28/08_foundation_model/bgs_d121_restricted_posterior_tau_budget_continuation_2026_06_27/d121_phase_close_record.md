# D121 Phase Close Record

Date: 2026-06-27

## Verdict

```text
D121_RESTRICTED_POSTERIOR_REPORT_GATE_REQUIRES_DEDICATED_LONG_RUNTIME_PROTOCOL
D121_A1_FRESH_8192_PROTOCOL_NOMINATED
D121_A2_INTERACTIVE_8192_ATTEMPT_NOT_COMPLETED_PARTIAL_BACKEND_ONLY
```

D121 closes a tau-budget planning and runtime-feasibility phase. It does not
close the overall BGS project and does not certify posterior validity.

## Decision Table

| decision | status | evidence |
| --- | --- | --- |
| D119 failure type | pure tau-budget failure | D119 passed finite/movement, acceptance, watched-spread, and log-probability-neighborhood gates, but failed `tau_reportable`. |
| D121-A1 forecast | pass | D121-A1 computed raw/source-parameter tau forecasts from completed D119 backends. |
| fresh 8192 protocol | nominated | D121-A1 estimated maximum reportable total steps `7520`, so a fresh `64 x 8192` run is likely reportable if tau stays stable. |
| strong protocol | larger future budget | D121-A1 estimated maximum strong total steps `15039`. |
| D121-A2 smoke | pass for wrapper mechanics only | `8 x 4` smoke wrote D121-local outputs and exposed the one-replicate classification patch. |
| D121-A2 fresh 8192 interactive attempt | not completed | backend allocated `8192` rows but recorded only `109` actual iterations before the process ended; partial backend status is finite/moving but non-authoritative. |
| final restricted report gate | blocked | needs at least one completed `64 x 8192` long replicate, and then a second independent long replicate or accepted alternative evidence contract. |
| overall final code/doc gate | blocked | posterior validity, active `lamb_cbl`, full-54, shock/counterfactual, and final-report gates remain unresolved. |

## Key Evidence

### D121-A1 Forecast

| seed/backend | worst parameter | D119 tau | current ratio | estimated total steps for reportable | estimated total steps for strong |
| --- | --- | ---: | ---: | ---: | ---: |
| seed `11911` | `rho_lk` | `250.5576482` | `0.1634753531` | `6264` | `12528` |
| seed `11912` | `rho_lk` | `300.7737569` | `0.1361820939` | `7520` | `15039` |

### D121-A2 Partial Attempt

| backend | active steps | allocated steps | finite log probabilities | acceptance | status |
| --- | ---: | ---: | --- | ---: | --- |
| `run/output/d119_a1_lane_a_seed12121_64w8192.h5` | `109` | `8192` | `True` | `0.3618119266` | partial only |

The allocated `8192` HDF rows are not completed samples. The backend metadata
records `iteration=109`, and the D121 partial inspector uses that field as the
active step count.

## Artifacts

| artifact | role |
| --- | --- |
| `run/d121_a1_d119_tau_budget_forecast_result.json` | A1 verdict and runtime budget forecast |
| `run/d121_a1_replicate_tau_forecast_summary.tsv` | per-backend reportable/strong step estimates |
| `run/d121_a1_prefix_tau_by_parameter.tsv` | prefix tau diagnostics by parameter |
| `run/d121_a2_fresh_8192_restricted_replicate.py` | package-local long-replicate runner wrapper |
| `run/output/d119_a1_lane_a_seed12121_64w8192.h5` | partial A2 backend, not a completed chain |
| `run/d121_partial_backend_status.tsv` | corrected partial-backend status using HDF iteration metadata |
| `node_cards/d121_node_a1_d119_tau_budget_forecast.md` | A1 node card |
| `node_cards/d121_node_a2_fresh_8192_restricted_replicate.md` | A2 wrapper node card from smoke result only |

## Interpretation

D121 materially narrowed the posterior-debugging problem. The next posterior
gate is not a source-equation or active-`lamb_cbl` issue; it is a dedicated
long-runtime protocol. D119 and D121 together say:

```text
The restricted fixed-low-lamb_cbl lane is coherent enough to justify a long
posterior diagnostic, but the report-bearing diagnostic requires a fresh
64 x 8192 run and likely a second independent 64 x 8192 run.
```

The interactive D121-A2 attempt should not be used as a failed posterior result.
It is a partial runtime artifact only. Its useful evidence is operational:
the wrapper starts, the backend writes, and the early samples are finite/moving,
but the current interactive window did not complete the run.

## Next Frontier

```text
D122_DEDICATED_RESTRICTED_POSTERIOR_LONG_RUNTIME_PROTOCOL
```

D122 should use a dedicated long-running execution mechanism, not an ordinary
interactive debug slot. It should run:

```text
64 walkers x 8192 steps x 2 independent seeds
```

or an explicitly reviewed alternative with the same report-gate evidence. If
the first 8192 replicate completes and passes finite/moving, acceptance,
tau-reportable, and log-probability gates, the second independent replicate is
required before a two-replicate restricted-candidate report claim.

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
