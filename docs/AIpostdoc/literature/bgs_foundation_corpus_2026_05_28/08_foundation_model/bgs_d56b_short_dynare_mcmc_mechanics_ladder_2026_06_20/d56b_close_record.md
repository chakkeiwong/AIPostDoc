# D56-B Close Record

Date: 2026-06-20

Work order ID: `BGS-D56B-SHORT-DYNARE-MCMC-MECHANICS`

Supervisor: Codex

Worker: Codex local bounded worker

Time box: bounded single-turn execution with `timeout 900` for Dynare runtime

Actual elapsed: under 1 hour of supervised local execution

## Verdict

```text
CLOSED_PASS_WITH_LIMITS_D56B_DYNARE_SHORT_MCMC_MECHANICS
```

## Objective Status

Achieved with limits. D56-B reviewed and quarantined the D56-A `theta` and
`pac` prior warnings, repaired a package-local Dynare mode/start-file mechanics
blocker through a node card, and ran a bounded 120-draw Dynare random-walk
Metropolis-Hastings mechanics rung that produced finite chain/log-kernel
artifacts.

## Artifact Manifest

| artifact | role | status |
| --- | --- | --- |
| `docs/plans/bgs_d56b_short_dynare_mcmc_mechanics_ladder_plan_2026_06_20.md` | D56-B plan/evidence contract | accepted |
| `d56b_work_order.md` | supervised work order | accepted |
| `local_inputs/d56b_mcmc.mod` | package-local D56-B Dynare mechanics bridge | accepted with limits |
| `local_inputs/BGS_est_data_d56b.csv` | package-local data copy | accepted; hash-identical to D56-A data copy |
| `d56b_prior_warning_and_mcmc_preflight.md` | warning-quarantine preflight | accepted |
| `node_cards/d56b_node_001_mode_file_start_vector.md` | fixable mode-file/start-vector blocker card | accepted |
| `run/build_d56b_start_mode.m` | package-local start-file helper | accepted with limits |
| `local_inputs/d56b_start_mode.mat` | synthetic mode/start scaffold | accepted for mechanics only |
| `run/logs/d56b_parser_r2_stdout.log` | accepted parser log | accepted |
| `run/logs/d56b_dynare_mcmc_r4_stdout.log` | accepted runtime stdout | accepted |
| `run/logs/d56b_dynare_mcmc_r4_stderr.log` | accepted runtime stderr | accepted with warnings |
| `local_inputs/d56b_mcmc/metropolis/d56b_mcmc_mh1_blck1.mat` | chain artifact | present; finite |
| `local_inputs/d56b_mcmc/metropolis/d56b_mcmc_mh_history_0.mat` | MCMC history artifact | present |
| `local_inputs/d56b_mcmc/Output/d56b_mcmc_results.mat` | Dynare result artifact | present |
| `dynare_short_mcmc_mechanics_result.md` | readable result note | accepted |
| `supervisor_review.md` | supervisor review | accepted |
| `d56b_close_record.md` | close record | present |
| `senior_pi_readout_d56b.md` | senior-PI readout | pending at close-record draft time |

## Run Manifest

| field | value |
| --- | --- |
| git commit | `d2104e73a90fbebaabb2df295fddd7a1ff59831c` |
| environment | local Octave/Dynare 5.0 route via `/usr/lib/dynare/matlab` |
| CPU/GPU | CPU-only Dynare/Octave run; GPU not applicable |
| data version | `local_inputs/BGS_est_data_d56b.csv`, hash-identical to D56-A data copy |
| random seed | Dynare/Octave default stream; no production seed claim |
| accepted runtime command | `timeout 900 octave --no-gui --quiet --eval "setenv('XDG_RUNTIME_DIR','/tmp/bgs-d56b-runtime'); addpath('/usr/lib/dynare/matlab'); dynare d56b_mcmc.mod noclearall nograph nointeractive"` |
| accepted runtime logs | `run/logs/d56b_dynare_mcmc_r4_stdout.log`, `run/logs/d56b_dynare_mcmc_r4_stderr.log` |
| plan file | `docs/plans/bgs_d56b_short_dynare_mcmc_mechanics_ladder_plan_2026_06_20.md` |
| result file | `dynare_short_mcmc_mechanics_result.md` |

## Decision Table

| decision | primary criterion status | veto diagnostic status | main uncertainty | next justified action | not concluded |
| --- | --- | --- | --- | --- | --- |
| accept D56-B as short Dynare MCMC mechanics evidence | PASS_WITH_LIMITS | PASS for mechanics; VETO for posterior interpretation because of 120 draws, one chain, synthetic start/mode scaffold, singular covariance warning, and `-Inf` modified harmonic mean | whether a serious Dynare posterior can be made valid under a real mode/covariance/prior protocol | D56-C real Dynare mode/covariance/prior protocol, or D57 honest final report boundary | no posterior validity, convergence, parameter estimate, branch truth, final BGS model, pydsge-Dynare equivalence, shock extraction, counterfactual, or QE headline |

## Key Diagnostics

| diagnostic | value |
| --- | --- |
| parser r2 exit | 0 |
| Dynare runtime r4 exit | 0 |
| equations | 90 |
| initial log posterior/likelihood | `-74948.2236` |
| D56-A `theta`/`pac` prior warnings after quarantine | absent |
| active estimated entries | 52 |
| MCMC iterations | 120 |
| MCMC blocks | 1 |
| kept draws | 120 |
| acceptance ratio | `33.3333%` |
| chain dimensions | `x2` is `120 x 52` |
| finite chain entries | `6240/6240` |
| log-kernel dimensions | `logpo2` is `120 x 1` |
| finite log-kernel entries | `120/120` |
| modified harmonic mean | `-Inf` |
| covariance warning | singular matrix warning during marginal-density/posterior summary |
| reported Dynare time | `0h00m06s` |

## Node Discovery Summary

| node proposal ID | title | supervisor disposition | next state |
| --- | --- | --- | --- |
| `D56B-NODE-001` | mode file start vector | `APPROVE_EXPAND_NOW` | repaired package-locally |

## Boundary And Non-Claim Check

| item | status |
| --- | --- |
| source/model edits avoided or authorized | PASS: avoided |
| external disclosure avoided or authorized | PASS: avoided |
| runtime/posterior boundaries respected | PASS: bounded mechanics only |
| branch truth/final-model claims avoided | PASS |
| endpoint drift avoided | PASS |

## Senior-PI Readout

D56-B is useful but narrow. We now have evidence that the planning-leading
Dynare bridge can actually enter Metropolis-Hastings and write finite chain and
log-kernel artifacts after quarantining two problematic priors. The accepted
run kept 120 finite draws over 52 active estimated entries with 33.3333%
acceptance.

This is not a valid posterior. The short single-chain run, synthetic start/mode
scaffold, singular covariance warning, and `-Inf` modified harmonic mean mean
that D56-B should be cited only as mechanics evidence. A serious Dynare
posterior requires a separate mode/covariance/prior protocol.

## Exact Next Frontier

```text
BGS_D56C_REAL_DYNARE_MODE_COVARIANCE_PRIOR_PROTOCOL_OR_D57_HONEST_BOUNDARY_REPORT
```

