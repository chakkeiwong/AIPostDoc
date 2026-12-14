# D90 Phase Close Record

Date: 2026-06-25

## Verdict

```text
D90_DYNARE_RUNTIME_REPAIR_AND_RESTRICTED_B2_DIAGNOSTIC_COMPLETE
D90_B2_FINITE_TARGET_ACCEPTANCE_BUT_POSTERIOR_DIAGNOSTIC_GATE_BLOCKED
D90_AUTHOR_SAMPLER_PYDSGE_DIME_GATE_NOMINATED
D90_PHASE_CLOSE_NOT_OVERALL_BGS_COMPLETION
```

D90 did not produce a final debugged BGS model or posterior-valid final report.
It did produce a package-local working Dynare posterior runner for the D75-D
restricted candidate and a real B2 posterior diagnostic rung.

## What Changed

D90 repaired two runtime blockers without editing source YAML, source data,
source model files, or installed Dynare:

1. The Octave seed path was changed from the unavailable `set_dynare_seed` helper
   to Octave-native `rand('seed', seed); randn('seed', seed);`.
2. The D85 `lyapunov_db` repair was carried into D90 by running the generated
   Dynare driver directly and patching only package-local generated `driver.m`
   files:

```text
options_.lyapunov_fp = false;
options_.lyapunov_db = true;
options_.lyapunov_srs = false;
```

This closed the previous front-door Dynare `exit -11` / missing fresh
`results.mat` blocker. The D90 runner now records the generated driver path,
backend flags, fresh result/mode/history files, chain files, acceptance, R-hat,
ESS, and top offenders.

## Main Runtime Evidence

| rung | result |
| --- | --- |
| B1 repair, `mh_jscale=0.05` | clean return code, fresh `results.mat`, finite two-chain artifacts; acceptance too high at about `0.838-0.841`; max split R-hat `2.795` |
| scale grid, `mh_jscale=0.10` | clean finite artifacts; acceptance about `0.655-0.680`; target acceptance not met |
| scale grid, `mh_jscale=0.15` | clean finite artifacts; acceptance about `0.497-0.539`; R-hat still broad |
| scale grid, `mh_jscale=0.20` | clean finite artifacts; acceptance about `0.375-0.386`; selected for B2 |
| B2, `mh_jscale=0.20` | four chains x `28,572` draws each; fresh finite chain/result/mode/history artifacts; acceptance `0.363-0.373`; posterior diagnostic gate failed |

The D76 objective-accounting gate was rechecked and passed:

```text
D75D_OBJECTIVE_ACCOUNTING_NEAR_D73_D74_BRIDGE
pydsge_minus_dynare_objective = 2.0115173295066597
likelihood_residual = 0.24187429993378373
```

## B2 Posterior Diagnostic

| diagnostic | value |
| --- | ---: |
| Dynare return code | `0` |
| Dynare runtime | `6000.427` seconds |
| fresh chain files | `4/4` |
| generated draws per chain | `28,572` |
| runner-retained diagnostic draws per chain | `20,000` |
| finite `x2` entries | `1,285,740/1,285,740` per chain |
| finite `logpo2` entries | `28,572/28,572` per chain |
| acceptance range | `0.3630827383452331` to `0.37277754444911104` |
| max split R-hat | `1.7361393122003401` |
| parameters with R-hat > 1.1 | `11/45` |
| parameters with R-hat > 1.2 | `5/45` |
| ESS min | `215.55183532131394` |
| ESS median | `355.2550084235644` |

Leading B2 R-hat offenders:

```text
rootb1=1.736
rootb2=1.262
rho_lk=1.256
e_lk=1.251
phi_y=1.201
LEV=1.196
rho_p=1.187
pac=1.168
```

## Transform And Source-Code Diagnosis

The source YAML defines the QE bond-root dynamics through the symmetric
coordinates:

```text
rho_qe_b1 = rootb1 + rootb2
rho_qe_b2 = -rootb1*rootb2
```

D90 therefore ran a source-transform diagnostic on the completed B2 chains. The
primitive root coordinates are worse than the source coordinates, so label
symmetry is part of the story, but it does not fully close the posterior gate:

| quantity | split R-hat |
| --- | ---: |
| `rootb1` | `1.7361393122003401` |
| `rootb2` | `1.262006117494626` |
| `rho_qe_b1=rootb1+rootb2` | `1.1259308681639684` |
| `rho_qe_b2=-rootb1*rootb2` | `1.1303439779084474` |
| `rho_lk` | `1.2556913652686943` |
| `e_lk` | `1.2509021782967844` |
| `phi_y` | `1.2013846237674302` |
| `LEV` | `1.1964789927843735` |
| `pac` | `1.1683307940885233` |

Windowed R-hat shows this is not a simple burn-in accounting issue. With no
drop the transformed root coordinates are near 1.01, but the declared 30 percent
diagnostic window exposes remaining drift, and later windows worsen in the
financial/CBL block (`rho_lk/e_lk`, `phi_y`, `LEV`, `pac`).

## Closest Source Delta

The official projectlib replication script does not use plain Dynare RWMH. It
uses `pydsge`, `emcwrap.DIMEMove(aimh_prob=0.1)`, `nwalks=200`, prior-transformed
parameters, and `mod.mcmc(..., nsteps=2500, tune=500, update_freq=250)`.

The current Codex environment cannot import `pydsge`:

```text
ModuleNotFoundError: No module named 'pydsge'
```

Therefore the closest legitimate next frontier is not another blind Dynare
length rung. It is an author-sampler/pydsge-DIME environment and protocol gate,
or a source-justified transformed-parameter Dynare protocol that explicitly
handles the root symmetry and financial/CBL ridge.

## Current Best Artifacts

| role | path |
| --- | --- |
| D90 plan | `docs/plans/bgs_d90_d75d_restricted_posterior_protocol_plan_2026_06_25.md` |
| D90 runner | `run/d90_d75d_restricted_posterior_protocol.py` |
| B2 `.mod` | `local_inputs/d900335_b2_d75d_j0p2.mod` |
| B2 generated driver | `local_inputs/+d900335_b2_d75d_j0p2/driver.m` |
| B2 result JSON | `run/d90_d75d_restricted_posterior_protocol_result.json` |
| B2 stage diagnostics | `run/d90_stage_diagnostics.tsv` |
| B2 offender table | `run/d90_top_rhat_offenders.tsv` |
| source-transform diagnostic | `run/d90_b2_transform_diagnostics.py` |
| transform R-hat table | `run/d90_b2_transform_rhat_diagnostics.tsv` |
| windowed transform table | `run/d90_b2_windowed_transform_rhat_diagnostics.tsv` |
| node card | `node_cards/d90_node_001_d75d_restricted_posterior_protocol.md` |

## Decision Table

| decision | primary criterion status | veto diagnostic status | next justified action | not concluded |
| --- | --- | --- | --- | --- |
| D90 package-local Dynare runtime repair | passed | no stale/missing B2 result artifacts | preserve direct-driver `lyapunov_db` runner as current Dynare code artifact | no installed Dynare/source edit |
| D75-D restricted B2 posterior diagnostic | failed | R-hat and ESS veto fail despite finite chains and target acceptance | do not claim posterior readiness; inspect author sampler or transformed parameterization | no posterior convergence/validity |
| More blind Dynare RWMH lengthening | rejected | windowed R-hat and author-code delta make this a weak next move | D91 author-sampler/pydsge-DIME or source-transform protocol gate | no proof that longer chains could never help |
| Final code/doc gate | blocked | posterior validity and source-consistent sampler gate missing | final report should state current runnable restricted code and exact blockers | no final BGS truth or QE/CBL headline |

## Run Manifest

| field | value |
| --- | --- |
| git commit | `91d1bdc4a8289fe93caf7c66d44e01d5812d04c9` |
| date/time | `2026-06-25T04:55:19+08:00` |
| environment | `Python 3.11`; `numpy`; `scipy`; Octave/Dynare via `/usr/lib/dynare/matlab` |
| GPU status | N/A |
| data version | D75-D package-local data copy from `BGS_est_data_d75d_joint.csv` |
| random seeds | B1 `900101`; grid `900201-900203`; B2 `900401` |
| main commands | `python3 run/d90_d75d_restricted_posterior_protocol.py --mode b1 --run-tag 0308`; `--mode grid --run-tag 0320`; `--mode b2 --run-tag 0335 --b2-jscale 0.20`; `python3 run/d90_b2_transform_diagnostics.py` |
| plan file | `docs/plans/bgs_d90_d75d_restricted_posterior_protocol_plan_2026_06_25.md` |
| result files | this close record; `d90_gap_ledger.md`; `senior_pi_readout_d90.md` |

## Required Next Frontier

```text
D91_AUTHOR_SAMPLER_PYDSGE_DIME_OR_TRANSFORMED_PARAMETER_PROTOCOL_GATE
```

The next phase should start from the author-code delta: official replication
uses pydsge plus DIME ensemble sampling, while D90 used Dynare RWMH. The phase
should either establish a package-local pydsge/DIME environment and reproduce a
bounded setup/sample diagnostic, or write a precise no-run certificate and
construct a source-transform Dynare protocol for the root and financial/CBL
ridge.

## Nonclaims

```text
No posterior convergence.
No posterior validity.
No full active 54-row BGS model.
No active lamb_cbl posterior.
No pydsge-Dynare equivalence.
No shock extraction.
No counterfactual readiness.
No QE/CBL headline replication.
No final unique BGS truth claim.
No overall project completion claim.
```
