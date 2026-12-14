# Born-Pfeifer Table 4 Wage Dispatch Probe Result

Date: 2026-07-14

Status: `PASSED_NORMAL_DISPATCH_FALLBACK_NOT_TRIGGERED`

Lane: `audit_replicate_controller`

## Outcome

The one authorized CPU-only process completed successfully for
`same_slope__ehl_calvo__strict__wage`. Dynare preprocessing, normal generated-
package dispatch, both stochastic-solution blocks, and all four welfare-root
checks completed. The runtime payload passed every existing per-case veto.

The exact-error fallback did not trigger. This establishes that the wage case
and ordinary Dynare 5.0/Octave 6.4 package dispatch work on this fresh run. It
supports the prior failure's classification as intermittent runtime dispatch
behavior, but it does not directly execute or validate the fallback branch.

## Evidence Contract Disposition

| Field | Result |
| --- | --- |
| engineering question | wage case reached and completed the generated driver |
| exact case | `same_slope__ehl_calvo__strict__wage` |
| process budget | exactly 1 attempted of 1 authorized |
| primary criterion | pass: return code zero and runtime validation accepted |
| solver/root vetoes | all pass; solver codes and four root codes are zero |
| maximum absolute root residual | `4.523770247288894e-12`, below `1e-7` veto |
| fallback observation | not triggered; normal package dispatch succeeded |
| preflight/expansion | no certificate, no preflight restart, no expansion |

## Warning Classification

Dynare reported that `lambda_p` had no assigned value when entering
`stoch_simul`. In this wage-only target branch, the composite expression that
uses `lambda_p` is preprocessor-inactive, and `lambda_p` is assigned inside the
model's `steady_state_model` block. Both solution codes, all four root codes,
finite/shape/flag checks, and fresh root residuals passed. The warning is
therefore explanatory for this compatibility diagnostic, not a veto. It must
remain visible in later runs; it is not a general proof that `lambda_p`
initialization is harmless in composite cases.

The missing-X13 warning is irrelevant to this theoretical-moment run. Octave's
shutdown message occurred after successful output serialization with process
return code zero; it did not invalidate the complete payload.

## Run Manifest

| Field | Value |
| --- | --- |
| git commit | `f42a7efd313ef87cdad844c0b7b217cee39828f7` |
| environment | Python `3.11.15`, Octave `6.4.0`, Dynare `5.0-1build1` |
| CPU/GPU | CPU-only; `CUDA_VISIBLE_DEVICES=-1`; no GPU used |
| network/install | none |
| implementation SHA-256 | `6120beeb93100d78a2f52e4fe0bb1c09dad03dec73a70d42deeec233f9d0aa81` |
| focused-test SHA-256 | `165fe726ad51a259d346cca32ffb2f4d5a8432fa53927cb83a1cd61f2e4d49ca` |
| process wall time | `4.23610332599992` seconds |
| seeds | N/A; deterministic theoretical moments |
| manifest | `.../dispatch_probe_v1/run_manifest.json` |
| result payload | `.../dispatch_probe_v1/dispatch_probe_result.json` |

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| accept one-case compatibility | passed | all per-case vetoes clear | original dispatch failure did not recur | retain diagnostic evidence | fallback branch validated |
| consume probe authority | complete, 1/1 | no extra process attempted | none for this budget | block further runtime | preflight authority |
| nominate fresh paired preflight | not run | requires all 12 fresh cases | repeat/control/composite behavior | request new 12-process CPU budget | Table 4 reproduction |

## Post-Run Red Team

The strongest alternative explanation is that the original failure was not
fixed but merely did not recur. That is consistent with `fallback_used=false`.
A complete fresh paired preflight is the better next discriminating artifact:
it tests repeat determinism, both definitions, inactive-definition controls,
and composite cases without spending another process solely trying to force an
intermittent error.

The result would be overturned if the preserved payload or process count were
wrong, any solver/root code were nonzero, a source hash drifted, or a future
fresh preflight showed systematic wage dispatch failure. The weakest evidence
is the unobserved fallback branch.

## Nonclaims

This probe is not an accepted paired preflight, Table 4 reproduction, welfare
validation, definition ranking, repeat-determinism result, exact author-runtime
replication, universal controller evidence, or expansion authority.

