# D56-A Dynare Likelihood Smoke Result

Date: 2026-06-20

Work order ID: `BGS-D56A-DYNARE-POSTERIOR-LIKELIHOOD-BRIDGE`

## Verdict

```text
D56A_DYNARE_LIKELIHOOD_SMOKE_PASS_WITH_LIMITS
```

The package-local Dynare estimation bridge parsed and executed a bounded
`mh_replic=0` estimation smoke. Dynare reached an initial log
posterior/likelihood value and exited 0.

This is not a posterior-validity or convergence result.

## Commands

| command_id | command | exit | logs |
| --- | --- | --- | --- |
| parser_r1 | `timeout 60 dynare-preprocessor cand_l64a_l68a_eq8a_d56a_estimation_bridge.mod onlyjson json=parse notime` | 0 | `run/logs/d56a_parser_stdout.log`, `run/logs/d56a_parser_stderr.log` |
| smoke_r1 | `timeout 120 octave ... dynare cand_l64a_l68a_eq8a_d56a_estimation_bridge.mod ...` | 1 | blocked by long filename |
| parser_r2 | `timeout 60 dynare-preprocessor d56a_est.mod onlyjson json=parse notime` | 0 | `run/logs/d56a_parser_r2_stdout.log`, `run/logs/d56a_parser_r2_stderr.log` |
| smoke_r2 | `timeout 120 octave ... dynare d56a_est.mod ...` | 1 | blocked by date parsing |
| parser_r3 | `timeout 60 dynare-preprocessor d56a_est.mod onlyjson json=parse notime` | 0 | `run/logs/d56a_parser_r3_stdout.log`, `run/logs/d56a_parser_r3_stderr.log` |
| smoke_r3 | `timeout 120 octave ... dynare d56a_est.mod ...` | 0 | `run/logs/d56a_dynare_smoke_r3_stdout.log`, `run/logs/d56a_dynare_smoke_r3_stderr.log` |

## Fixable Bridge Repairs

| node | issue | disposition |
| --- | --- | --- |
| `D56A-NODE-001` | Dynare refused the long generated `.mod` filename | `APPROVE_EXPAND_NOW`; regenerated as `d56a_est.mod` |
| `D56A-NODE-002` | Dynare could not parse original mixed date strings | `APPROVE_EXPAND_NOW`; package-local data copy normalized date column to sequential `YYYYQ#` labels |

Both repairs are package-local and do not change source YAML, source data, source
`.mod`, branch rows, model equations, or observable values.

## Key Evidence

| diagnostic | value |
| --- | --- |
| generated equations reported by Dynare | 90 equations |
| auxiliary substitutions | 2 endogenous lag auxiliaries; 2 exogenous lag auxiliaries |
| observable variables | 11 |
| data rows | 187 |
| missing required observable columns | 0 |
| translated pydsge YAML priors | 54 |
| shock stderr rows | 11 |
| initial log posterior/likelihood | `-75647.9258` |
| runtime | `0h00m01s` reported by Dynare |
| result artifact | `local_inputs/d56a_est/Output/d56a_est_results.mat` |

## Warnings And Limits

| warning/limit | status |
| --- | --- |
| `theta` prior unbounded density | recorded; prior translation needs review before serious MCMC |
| `pac` prior unbounded density | recorded; prior translation needs review before serious MCMC |
| Octave/Dynare environment warnings | recorded: X13 unavailable, Dynare shadows core function, Octave exit warning |
| no MCMC | by design: `mh_replic=0` |
| no convergence diagnostics | by design |
| no pydsge-Dynare posterior comparison yet | only the Dynare bridge smoke now exists |
| no OBC/ZLB cross-solver semantics | unchanged from D55 |

## Interpretation

D56-A closes the D55 complaint that Dynare had no posterior/likelihood surface at
all. It gives us a package-local Dynare likelihood-smoke surface for the
planning-leading structural candidate.

It does not establish that a Dynare MCMC run is valid, tuned, converged, or
comparable to the pydsge D54-A posterior ladder. The next posterior-class step,
if desired, is a separately planned short Dynare MCMC ladder with prior-review,
mode/initialization policy, and comparison criteria.

## Non-Claims

```text
no posterior validity
no convergence
no parameter estimate claim
no branch truth
no final BGS model
no pydsge-Dynare equivalence
no shock extraction
no counterfactual
no QE/CBL headline
```
