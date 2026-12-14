# D56-B Dynare Short MCMC Mechanics Result

Date: 2026-06-20

Work order ID: `BGS-D56B-SHORT-DYNARE-MCMC-MECHANICS`

## Verdict

```text
D56B_DYNARE_SHORT_MCMC_MECHANICS_PASS_WITH_LIMITS
```

D56-B successfully moved the Dynare bridge beyond the D56-A `mh_replic=0`
likelihood smoke into an actual bounded random-walk Metropolis-Hastings
mechanics run. It produced finite chain and log-kernel artifacts.

This is not posterior validity, convergence, or parameter evidence.

## Commands

| command_id | command | exit | interpretation |
| --- | --- | --- | --- |
| parser_r1 | `timeout 60 dynare-preprocessor d56b_mcmc.mod onlyjson json=parse notime` | 0 | parser pass |
| mcmc_r1 | `timeout 900 octave ... dynare d56b_mcmc.mod ...` | 0 | likelihood only; no Metropolis files because `mode_compute=0` and no `mode_file` returned before MCMC |
| build_mode_r1 | `octave build_d56b_start_mode.m` | 1 | helper used missing Octave `startsWith`; package-local helper repaired |
| build_mode_r2 | `octave build_d56b_start_mode.m` | 0 | wrote 52-entry start file but shock names mismatched Dynare mode-file names |
| mcmc_r2 | `timeout 900 octave ... dynare d56b_mcmc.mod ...` | 1 | mode-file mismatch for shock std entries (`e_z`, etc.) |
| build_mode_r3 | `octave build_d56b_start_mode.m` | 0 | wrote 52-entry start file with Dynare names and diagonal `hh` |
| mcmc_r4 | `timeout 900 octave ... dynare d56b_mcmc.mod ...` | 0 | actual bounded MCMC mechanics pass |

## Repair Node

| node | issue | disposition | result |
| --- | --- | --- | --- |
| `D56B-NODE-001` | `mode_compute=0` without a `mode_file` returned before MCMC; mode-file helper needed Dynare names and diagonal `hh` | `APPROVE_EXPAND_NOW` | package-local synthetic mode/start file enabled bounded MCMC mechanics |

The synthetic file `local_inputs/d56b_start_mode.mat` contains 52 active
estimated entries, parameter names, and a diagonal `hh` from active prior
spreads. It is not an estimated posterior mode or tuned covariance policy.

## Key Diagnostics

| diagnostic | value |
| --- | --- |
| parser r2 exit | 0 |
| Dynare runtime r4 exit | 0 |
| generated equations | 90 |
| initial log posterior/likelihood | `-74948.2236` |
| D56-A `theta`/`pac` prior warnings after quarantine | absent |
| active estimated entries | 52 |
| quarantined parameters | `theta`, `pac` |
| MCMC iterations | 120 |
| MCMC blocks | 1 |
| kept draws | 120 |
| acceptance ratio | `33.3333%` |
| chain artifact | `local_inputs/d56b_mcmc/metropolis/d56b_mcmc_mh1_blck1.mat` |
| history artifact | `local_inputs/d56b_mcmc/metropolis/d56b_mcmc_mh_history_0.mat` |
| chain array | `x2` size `120 x 52`, `6240/6240` finite |
| log-kernel array | `logpo2` size `120 x 1`, `120/120` finite |
| results artifact | `local_inputs/d56b_mcmc/Output/d56b_mcmc_results.mat` |
| Dynare reported time | `0h00m06s` |

## Warnings And Vetoes Against Posterior Interpretation

| issue | status |
| --- | --- |
| `theta`/`pac` warning | resolved only by freezing those parameters in D56-B |
| mode/start file | synthetic mechanics scaffold, not estimated posterior mode |
| proposal covariance | prior-variance convenience proposal, not tuned covariance |
| chain length | 120 draws, one chain; far too short for convergence |
| marginal density | modified harmonic mean reported `-Inf` |
| covariance warning | singular matrix warning during marginal-density/posterior summary |
| OBC/ZLB semantics | unchanged from D55; not cross-solver-certified |

## Interpretation

D56-B answers the immediate mechanics question: the package-local Dynare bridge
can enter a Metropolis-Hastings loop and write finite chain/log-kernel artifacts
after prior-warning quarantine and a package-local start/covariance scaffold.

It also exposes the next serious-posterior blocker: any credible Dynare
posterior comparison now needs a real mode/covariance/prior protocol rather
than the synthetic D56-B mechanics scaffold.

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

