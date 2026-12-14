# D85 Phase Close Record

Date: 2026-06-24

## Verdict

```text
D85_REPLAY_RESULTS_MAT_GATE_PASS_MH_MECHANICS_READY
D85I_BOUNDED_MH40_MECHANICS_GATE_PASS
```

D85 repaired the D84 replay `results.mat` / exit `-11` blocker and then ran a
bounded short-MH mechanics check for both paper-zero CBL candidates.

This is a phase close only. It is not overall BGS project completion.

## What Changed

D84 had finite/PD H2 and H3 modes, but replay printed posterior/Laplace output
and exited `-11` before a standard `results.mat`. D85 found that the same live
runtime failure also affected the D76 positive-control replay when stale files
were excluded. Package-local tracing localized the exit to Dynare's Lyapunov
initial-covariance call inside `DsgeSmoother`.

The repair is to use Dynare's documented `lyapunov_db` backend in the generated
driver, plus Octave MAT save behavior:

```matlab
save_default_options('-mat');
options_.lyapunov_fp = false;
options_.lyapunov_db = true;
options_.lyapunov_srs = false;
```

No installed Dynare source, source YAML, source data, or source model file was
edited.

## Main Evidence

| phase | result |
| --- | --- |
| D85D | exposed stale D76 `results.mat`/`pindx.mat` contamination |
| D85E | fresh direct-driver D76/H2/H3 all exited after `BEFORE DsgeSmoother` |
| D85F | localized exit `-11` to `lyapunov_solver(T,R,Q,options_)` |
| D85G | documented Lyapunov backends avoided the native exit after MAT save fix |
| D85H | clean `lyapunov_db` replay wrote fresh binary MAT `results.mat` for D76/H2/H3 |
| D85I | H2/H3 bounded `mh_replic=40` mechanics wrote finite chain/log-kernel artifacts |

## Current Best Artifacts

| role | path |
| --- | --- |
| D85 plan | `docs/plans/bgs_d85_replay_results_mat_save_exit_minus11_repair_plan_2026_06_24.md` |
| D85 package | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d85_replay_results_mat_save_exit_minus11_repair_2026_06_24/` |
| clean replay runner | `run/d85h_clean_lyapunov_backend_replay.py` |
| clean replay summary | `run/d85h_clean_lyapunov_backend_replay_summary.tsv` |
| bounded mechanics runner | `run/d85i_bounded_mh_mechanics.py` |
| bounded mechanics summary | `run/d85i_bounded_mh_mechanics_summary.tsv` |
| H2 clean replay result | `local_inputs/d85h031024_h2gdp0_db/Output/d85h031024_h2gdp0_db_results.mat` |
| H3 clean replay result | `local_inputs/d85h031024_h3gdp0_db/Output/d85h031024_h3gdp0_db_results.mat` |
| H2 mechanics `.mod` | `local_inputs/d85i031715_h2mh40_db.mod` |
| H3 mechanics `.mod` | `local_inputs/d85i031715_h3mh40_db.mod` |
| H2 mechanics result | `local_inputs/d85i031715_h2mh40_db/Output/d85i031715_h2mh40_db_results.mat` |
| H3 mechanics result | `local_inputs/d85i031715_h3mh40_db/Output/d85i031715_h3mh40_db_results.mat` |

## Bounded Mechanics Diagnostics

| candidate | return code | chain | log-kernel | result files |
| --- | ---: | --- | --- | --- |
| H2 | `0` | `x2` is `40x45`, `1800/1800` finite | `40/40` finite | fresh `results.mat`, `mh_mode.mat`, mean, history, chain |
| H3 | `0` | `x2` is `40x45`, `1800/1800` finite | `40/40` finite | fresh `results.mat`, `mh_mode.mat`, mean, history, chain |

The short-chain stdout reports that the modified harmonic mean estimator has a
problem and prints `Log data density is -Inf`. That is expected to be unusable
from a 40-draw mechanics probe and is treated as a posterior nonclaim, not as
a mechanics failure.

## Remaining Work

The next frontier is not another replay-save repair. The live blockers are now
posterior and economic-comparison blockers:

1. Create a reviewed posterior protocol for H2 versus H3 paper-zero candidates.
2. Decide chain length, seed policy, convergence diagnostics, and promotion/veto
   criteria before any longer MCMC.
3. Only after posterior gates pass, design the economic comparison and any
   shock/counterfactual authorization gate.

## Nonclaims

```text
No posterior validity.
No posterior convergence.
No model selection between H2 and H3.
No economic comparison.
No full active 54-row BGS model.
No pydsge-Dynare equivalence.
No shock extraction.
No counterfactual readiness.
No QE/CBL headline replication.
No final unique BGS truth claim.
No overall project completion claim.
```
