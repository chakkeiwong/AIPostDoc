# BGS D82 Report: `lambda_CBL=0` Versus `0.149`

Date: 2026-06-23

## Executive Verdict

D82 did not produce a final model choice between `lambda_CBL=0` and
`lambda_CBL=0.149`.

The symmetric comparison is blocked at the code/mode/covariance gate:

```text
verdict: D82_CODE_MODE_COVARIANCE_GATE_BLOCKED
reason: lambda_CBL=0 current-code candidate cannot clear the same gate as 0.149
```

The most important result is asymmetric:

| candidate | D82 result |
| --- | --- |
| `lambda_CBL=0` current-code mechanical zero | parser passes, but Dynare returns `-11`, writes no mode file, no `results.mat`, and no objective/log-density. Warm-start no-MCMC replay from the D75-D mode also returns `-11` with no result. |
| `lambda_CBL=0.149` current-code anchor | mode/covariance gate passes with 45 parameters, finite `45/45` mode vector, finite `2025/2025` Hessian, and Cholesky pass. Two MH400 chain files are finite, but short-chain split R-hat fails badly. |

This means D82 cannot proceed to economic analysis. A posterior/economic
comparison would be unfair because one candidate does not yet exist as a
runnable matched restricted model.

## Source/Code Ambiguity

The BGS paper says that `lambda_CBL=0` means liquidity injections have no
effect. The current YAML/Dynare code does not cleanly implement that statement
by setting only `lamb_cbl=0`.

The current bank liquidity coefficient is:

```text
(lamb_cbl + NU_CBL) * cbl
```

and the current `NU_CBL` formula contains:

```text
MU*lamb_cbl + OM*R
```

Therefore, in the current code, `lamb_cbl=0` can still leave a residual CBL
channel through `NU_CBL`. D82 tested only this mechanical current-code zero. It
does not certify the paper's stronger zero-effect model.

## Runtime Evidence

D82 wrote the reproducible runner:

```text
run/d82_two_candidate_build_and_diagnostics.py
```

The main result artifacts are:

| artifact | role |
| --- | --- |
| `run/d82_two_candidate_summary.tsv` | compact candidate comparison |
| `run/d82_two_candidate_build_and_diagnostics_result.json` | full verdict and manifest |
| `run/d82a0_detail.json` | `lambda_CBL=0` candidate detail |
| `run/d82b149_detail.json` | `lambda_CBL=0.149` candidate detail |
| `run/d82_zero_warm_replay_probe.tsv` | zero-candidate warm-start replay probe |

### Candidate A: `lambda_CBL=0`

| item | result |
| --- | --- |
| variant | `d82a0m` |
| parser | return code `0` |
| Dynare | return code `-11` |
| mode file | missing |
| finite/PD covariance gate | failed |
| replay/MH | skipped by gate |

The follow-up warm-start no-MCMC replay used the D75-D mode file as
`d82a0r_mode.mat` and normalized generated-file timestamps. It still returned
`-11`, wrote no `results.mat`, and printed no objective or Laplace density.

Interpretation: the current-code `lambda_CBL=0` candidate is not a valid
matched restricted candidate yet.

### Candidate B: `lambda_CBL=0.149`

| item | result |
| --- | --- |
| variant | `d82b149m` |
| parser | return code `0` |
| Dynare | return code `-11`, but mode artifact written |
| mode dimension | 45 |
| mode objective | `1052.271861014826` |
| Hessian finite count | `2025/2025` |
| Hessian Cholesky | pass |

D82 then ran a bounded two-block MH400 mechanics diagnostic:

| chain | finite `x2` | finite `logpo2` | unique-row proxy | logpo2 range |
| --- | ---: | ---: | ---: | --- |
| block 1 | `18000/18000` | `400/400` | 322 | `[-1064.1865, -1055.7174]` |
| block 2 | `18000/18000` | `400/400` | 354 | `[-1064.5557, -1055.7870]` |

Split-chain diagnostic:

```text
rhat_status = computed
rhat_max = 4.187324337384623
rhat_gt_1_1_count = 45 / 45
```

Interpretation: the `0.149` candidate remains runnable as a restricted
candidate, but D82 does not establish posterior convergence. The short chains
are mechanics evidence only.

## Engineering Note On `-11`

Fresh D82 clones often return `-11` after writing partial usable artifacts. This
matches the D81 profile replay problem. It should be treated as an artifact
writing/package fragility unless a run fails before writing the required gate
artifact.

For `0.149`, the inherited D75/D76/D77 artifacts remain cleaner gate evidence
because D76 and D77 have return-code-zero runs. For `0`, no equivalent accepted
artifact exists.

## Remaining Blockers

| blocker | current status | next source-backed node |
| --- | --- | --- |
| `lambda_CBL=0` current-code candidate | blocked before mode/covariance | inspect `NU_CBL` and CBL coefficient algebra to define a paper-zero-effect variant or prove current-code zero is invalid |
| paper-zero-effect interpretation | not implemented by merely setting `lamb_cbl=0` | create a separate source/code node for whether `NU_CBL` should be zeroed, redefined, or retained |
| `0.149` posterior convergence | not established | run longer/tuned chains only after the competing zero candidate has a valid gate or is explicitly rejected |
| fresh clone `-11` return | unresolved artifact fragility | prefer inherited D76/D77 return-zero gate for 0.149; debug clone writer only if needed for a formal appendix |
| economic analysis | not authorized by evidence | blocked until posterior gate passes for comparable candidates |

## Decision Surface

D82 narrows the decision:

1. Treat `lambda_CBL=0.149` as the current runnable restricted candidate, with
   honest nonclaims about posterior convergence and final BGS truth.
2. If a zero-effect candidate is still scientifically important, do not rerun
   blind posterior diagnostics. First build a source-backed paper-zero-effect
   variant that addresses the residual `NU_CBL` channel.
3. Defer shock/counterfactual and economic comparison until either both
   candidates pass comparable posterior gates, or the zero candidate is rejected
   by a documented source/code argument.

## Nonclaims

```text
No final BGS truth.
No unique fully active 54-parameter model.
No active lamb_cbl estimation repair.
No posterior convergence.
No fair posterior/economic comparison between zero and 0.149.
No shock extraction or counterfactual readiness.
No QE/CBL headline replication.
No source YAML/data/model edit.
```
