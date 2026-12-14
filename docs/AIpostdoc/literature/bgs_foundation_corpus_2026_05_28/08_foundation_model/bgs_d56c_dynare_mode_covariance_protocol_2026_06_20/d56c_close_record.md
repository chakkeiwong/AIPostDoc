# D56-C Close Record

Date: 2026-06-20

Work order ID: `BGS-D56C-DYNARE-MODE-COVARIANCE-PROTOCOL`

Supervisor: Codex

Worker: Codex local bounded worker

Time box: bounded single-turn execution with `timeout 900` for each Dynare
runtime

Actual elapsed: under 1 hour of supervised local execution

## Verdict

```text
CLOSED_BLOCKED_WITH_USEFUL_DIAGNOSIS_D56C_REAL_MODE_COVARIANCE
```

## Objective Status

Achieved as a diagnostic blocker. D56-C tested whether the D56-B-quarantined
Dynare bridge could replace the synthetic D56-B mode/start scaffold with a real
Dynare mode/covariance artifact. Dynare `mode_compute=5` produced a real mode
file, but the covariance/Hessian failed the evidence gate because `hh` contains
nonfinite entries. The gated short MH confirmation was correctly skipped.

## Artifact Manifest

| artifact | role | status |
| --- | --- | --- |
| `docs/plans/bgs_d56c_dynare_mode_covariance_prior_protocol_plan_2026_06_20.md` | D56-C plan/evidence contract | accepted |
| `d56c_work_order.md` | supervised work order | accepted |
| `local_inputs/d56c_mode.mod` | package-local D56-C mode/covariance bridge | accepted |
| `local_inputs/BGS_est_data_d56c.csv` | package-local data copy | accepted; hash-identical to D56-B data copy |
| `d56c_preflight.md` | source-hash/prior-quarantine preflight | accepted |
| `run/logs/d56c_parser_stdout.log` | parser log | accepted |
| `run/logs/d56c_dynare_mode_stdout.log` | mode-5 runtime stdout | accepted |
| `run/logs/d56c_dynare_mode_stderr.log` | mode-5 runtime stderr | accepted with warnings |
| `local_inputs/d56c_mode/Output/d56c_mode_mode.mat` | real mode/covariance artifact | present but covariance gate failed |
| `node_cards/d56c_node_001_boundary_hessian_optimizer_route.md` | approved fixable node card | accepted |
| `local_inputs/d56c_mode6.mod` | package-local alternative optimizer variant | accepted |
| `run/logs/d56c_mode6_parser_stdout.log` | mode-6 parser log | accepted |
| `run/logs/d56c_dynare_mode6_stdout.log` | mode-6 runtime stdout | accepted as timeout/incomplete evidence |
| `run/logs/d56c_dynare_mode6_stderr.log` | mode-6 runtime stderr | accepted as timeout/incomplete evidence |
| `dynare_mode_covariance_result.md` | readable result note | accepted |
| `supervisor_review.md` | supervisor review | accepted |
| `d56c_close_record.md` | close record | present |
| `senior_pi_readout_d56c.md` | senior-PI readout | pending at close-record draft time |

## Run Manifest

| field | value |
| --- | --- |
| git commit | `d2104e73a90fbebaabb2df295fddd7a1ff59831c` |
| environment | local Octave/Dynare 5.0 route via `/usr/lib/dynare/matlab` |
| CPU/GPU | CPU-only Dynare/Octave run; GPU not applicable |
| data version | `local_inputs/BGS_est_data_d56c.csv`, hash-identical to D56-B data copy |
| random seed | Dynare/Octave default stream; no production seed claim |
| accepted parser command | `timeout 60 dynare-preprocessor d56c_mode.mod onlyjson json=parse notime` |
| accepted mode-5 runtime command | `timeout 900 octave --no-gui --quiet --eval "setenv('XDG_RUNTIME_DIR','/tmp/bgs-d56c-runtime'); addpath('/usr/lib/dynare/matlab'); dynare d56c_mode.mod noclearall nograph nointeractive"` |
| accepted mode-6 parser command | `timeout 60 dynare-preprocessor d56c_mode6.mod onlyjson json=parse notime` |
| accepted mode-6 runtime command | `timeout 900 octave --no-gui --quiet --eval "setenv('XDG_RUNTIME_DIR','/tmp/bgs-d56c-mode6-runtime'); addpath('/usr/lib/dynare/matlab'); dynare d56c_mode6.mod noclearall nograph nointeractive"` |
| mode-5 runtime logs | `run/logs/d56c_dynare_mode_stdout.log`, `run/logs/d56c_dynare_mode_stderr.log` |
| mode-6 runtime logs | `run/logs/d56c_dynare_mode6_stdout.log`, `run/logs/d56c_dynare_mode6_stderr.log` |
| plan file | `docs/plans/bgs_d56c_dynare_mode_covariance_prior_protocol_plan_2026_06_20.md` |
| result file | `dynare_mode_covariance_result.md` |

## Decision Table

| decision | primary criterion status | veto diagnostic status | main uncertainty | next justified action | not concluded |
| --- | --- | --- | --- | --- | --- |
| accept D56-C as real-mode diagnosis but not covariance/posterior readiness | FAIL_WITH_USEFUL_DIAGNOSIS: real mode exists, covariance gate fails | VETO for short MH/posterior interpretation because `hh` has nonfinite entries and mode table reports NaN standard errors/Laplace density | whether a reviewed prior/identification repair for boundary parameters can produce a usable covariance without changing the scientific target improperly | D56-D reviewed prior/identification boundary repair packet, or D57 honest final report boundary | no posterior validity, convergence, parameter estimate, branch truth, final BGS model, pydsge-Dynare equivalence, shock extraction, counterfactual, or QE headline |

## Key Diagnostics

| diagnostic | value |
| --- | --- |
| parser exit for `d56c_mode.mod` | 0 |
| Dynare mode-5 runtime exit | 0 |
| equations | 90 |
| initial log posterior/likelihood | `-74948.2236` |
| final minus log posterior/likelihood | `1065.490395` |
| real mode artifact | `local_inputs/d56c_mode/Output/d56c_mode_mode.mat` |
| active estimated entries | 52 |
| `xparam1` finite entries | `52/52` |
| `hh` finite entries | `2500/2704` |
| nonfinite `hh` entries | 204 |
| reported posterior standard errors | all NaN |
| Laplace log data density | NaN |
| boundary clues | `rho_g` near upper bound; `lamb_cbl` at lower bound |
| mode-6 parser exit | 0 |
| mode-6 runtime exit | 124 timeout |
| mode-6 completed mode file | absent |

## Node Discovery Summary

| node proposal ID | title | supervisor disposition | next state |
| --- | --- | --- | --- |
| `D56C-NODE-001` | boundary-parameter Hessian and optimizer route | `APPROVE_EXPAND_NOW_WITHIN_D56C` | one mode-6 alternative attempted; timeout/incomplete; no further expansion inside D56-C |

## Boundary And Non-Claim Check

| item | status |
| --- | --- |
| source/model edits avoided or authorized | PASS: avoided |
| external disclosure avoided or authorized | PASS: avoided |
| runtime/posterior boundaries respected | PASS: bounded mode/covariance; no short MH after failed gate |
| branch truth/final-model claims avoided | PASS |
| endpoint drift avoided | PASS |

## Senior-PI Readout

D56-C is useful because it turned the vague "we need a real Dynare mode" issue
into a concrete obstacle. Dynare can find a real mode for the D56-B-quarantined
bridge, but the Hessian/covariance is not usable. The failure localizes around
boundary behavior in `rho_g` and `lamb_cbl`, with all reported standard errors
and the Laplace density becoming NaN.

This means the next debugging move is not a longer MCMC or shock extraction.
The next move is either a reviewed prior/identification boundary repair packet,
or an honest final report that says the current candidate family has executable
mechanics but no valid posterior/counterfactual evidence yet.

## Exact Next Frontier

```text
BGS_D56D_REVIEWED_PRIOR_IDENTIFICATION_BOUNDARY_REPAIR_OR_D57_HONEST_FINAL_REPORT
```
