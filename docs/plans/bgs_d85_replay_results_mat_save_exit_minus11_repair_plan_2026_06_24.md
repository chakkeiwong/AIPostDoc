# BGS D85 Replay `results.mat` Save / Exit `-11` Repair Plan

Date: 2026-06-24

## Phase Objective

D85 repairs or exactly classifies the D84 paper-zero CBL replay blocker:
H2/H3 have finite/positive-definite 45-parameter modes and print posterior
tables plus Laplace log data density, but Octave/Dynare exits `-11` before a
standard `*_results.mat` is written.

This phase works backward from the final-code gate. A paper-zero candidate
cannot proceed to short MH mechanics, posterior comparison, or economic
analysis until a replay artifact gate passes or a narrowly justified substitute
artifact is accepted with explicit limitations.

## Entry Conditions

| prerequisite | status |
| --- | --- |
| D76 positive-anchor replay comparator | passed; writes `d76_d75d_matchedH_replay_results.mat` |
| D84 H2 mode | passed; `fval=1040.3984062147467`, Hessian `2025/2025`, Cholesky pass |
| D84 H3 mode | passed; `fval=1040.67110328379`, Hessian `2025/2025`, Cholesky pass |
| D84 H2/H3 replay | blocked; print Laplace output then exit `-11`, no standard `results.mat` |
| D84B manual-save probe | blocked; post-estimation marker not reached |

## Evidence Contract

| field | contract |
| --- | --- |
| engineering question | Why does D76 replay finalize and write `results.mat` while D84 H2/H3 replay reaches Laplace output but exits `-11` before finalization? |
| baseline/comparator | D76 matched-H replay using the same D75-D family and 45 estimated dimensions, with `lik_init=1`, `mh_replic=0`, `cova_compute=1`, and standard `results.mat` present |
| primary pass criterion | At least one package-local H2 or H3 replay variant exits cleanly and writes an inspectable standard `*_results.mat`, with `M_.H`, `estim_params_`, zero CBL coefficients, and 45 estimated dimensions verified |
| alternative pass criterion | If standard save remains impossible, a package-local pre/post-estimation artifact captures the necessary replay state before the crash and a bounded rationale shows why it is an engineering save/finalization failure rather than a model-state failure |
| veto diagnostics | source YAML/data/model edits; branch deletion; unbounded posterior/MCMC; shock/counterfactual runtime; malformed generated `.mod`; hidden change to H2/H3 CBL deltas; no D76 comparison; parser failure misreported as replay failure; standard `results.mat` absence without exact crash-boundary evidence |
| explanatory diagnostics | normalized `.mod` diff, mode-file naming/path test, `cova_compute` finalization test, `lik_init` test, `M_.H` saveability, output directory contents, stdout/stderr tails, Octave return code, optional short MH mechanics only after replay artifact gate |
| what will not be concluded | no posterior convergence, no economic comparison, no final BGS truth, no full 54-row claim, no QE headline, and no claim that a workaround artifact is equivalent to standard Dynare results unless separately justified |
| preserving artifacts | D85 package, runner script, generated `.mod` files, normalized diffs, TSV/JSON summaries, node cards, phase report/PDF, gap ledger, and master-program update |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| D76 replay as comparator | D76 accepted matched-H positive anchor | closest replay that writes standard results under the same restricted family | D76 success may depend on positive CBL economics, not save mechanics | normalized D76-vs-D84 diff and controlled naming tests | baseline |
| H2/H3 CBL deltas | D83-D86/D84 source-backed CBL algebra | separates contemporaneous CBL zero from full bank-dynamics zero | hidden patch changes could create a different model | generated-mod preflight for `lamb_cbl`, `NU_CBL`, lagged CBL cashflow | reviewed default |
| process-group-safe runner | D84 repair | prevents orphaned Octave/Dynare processes and false timeout evidence | still cannot prevent native segfault | record return code, timeout flag, logs | reviewed default |
| `mh_replic=0` replay gate | D76/D84 contract | replay artifact must pass before MH | no-MH replay may still trigger save bug not present in MH | try only bounded MH after replay gate | baseline |
| package-local copy/variant policy | master program and AGENTS.md | protects source artifacts and makes audit reproducible | local copies may diverge silently | source hash/audit table and generated manifests | required |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | D85 explicitly starts from D76 replay success and D84 finite modes, not a new pydsge or model-reconstruction branch. |
| proxy metric promoted | Laplace output alone is not promotion; primary gate is standard `results.mat` or a narrowly justified substitute state artifact. |
| missing stop condition | Stop only when replay artifact gate passes, all safe source-backed replay probes fail with exact blockers, or a true senior-PI boundary appears. |
| unfair comparison | D76 and D84 replay commands will be normalized by names/data/mode paths before interpreting deltas. |
| hidden assumption | The crash may be a Dynare/Octave finalization bug or a model-state consequence of zero CBL; D85 probes both without altering source files. |
| stale context | D85 follows master row `0.859ET-W11` after D84 and uses D84 finite H2/H3 modes. |
| artifact not answering question | Governance files do not count; runtime summaries must show standard results, substitute state evidence, or exact crash-boundary evidence. |

Plan verdict:

```text
D85_PLAN_AUDITED_AUTHORIZED_FOR_REPLAY_SAVE_REPAIR
```

## Execution Ladder

1. Create D85 package, source audit, and D76/D84 normalized replay diff.
2. Build package-local replay variants that preserve H2/H3 CBL deltas:
   - exact D84 replay rerun under D85 process-safe runner;
   - D76-style naming/mode-file convention with H2/H3 deltas;
   - `cova_compute=0` save-finalization probe;
   - `lik_init=2` or related bounded likelihood-initialization probe only if
     source/Dynare logs suggest the crash boundary is likelihood finalization;
   - optional pre-estimation `M_`/`options_` saveability probe.
3. For each variant, record parser status, Dynare status, stdout/stderr tails,
   standard results existence, `params.mat`/`pindx.mat`, `M_.H` dimensions,
   CBL coefficients, estimated dimension accounting, and interpretation.
4. If a replay artifact gate passes, run one bounded short MH mechanics probe
   from the accepted H2/H3 mode.
5. Write D85 phase report, gap ledger, senior-PI readout, and patch master row.

## D85B Smoother-Localization Addendum

The first D85 probe ladder classified the replay crash more narrowly but did
not pass the replay artifact gate. Evidence: D84-exact, D76-rebuilt, and
`cova_compute=0` H2/H3 variants all parse, print posterior tables, write
`*_params.mat`, and exit `-11` before post-estimation `.mod` markers,
`*_pindx.mat`, standard `*_results.mat`, or "Total computing time".

Installed Dynare 5.0 source inspection shows that after the posterior table and
`*_params.mat`, no-MH estimation continues through the smoother/finalization
path before `_pindx.mat` and final result save. The next source-backed D85B
node is therefore:

| field | contract |
| --- | --- |
| engineering question | Is the D84/D85 replay crash caused by default all-endogenous smoother finalization after no-MH estimation, and can an explicit bounded variable list or no-smoother-style replay make a standard artifact possible? |
| baseline/comparator | D85 `cova_compute=0` marker probes reach pre-estimation save and `_params.mat` but not post-estimation marker; Dynare source lines in `dynare_estimation_1.m` route next through `DsgeSmoother` / `store_smoother_results` before `_pindx.mat` |
| primary pass criterion | An H2 or H3 source-backed replay with explicit observed-variable list or a documented no-smoother-equivalent option writes standard `results.mat` and passes the 45D/CBL inspection gate |
| veto diagnostics | silently dropping the CBL deltas; editing installed Dynare source; treating a smoother-bypass artifact as shock/counterfactual readiness; running posterior/MCMC before replay gate |
| explanatory diagnostics | observed-only variable-list replay, compact single-variable replay, `filtered_vars=0`/forecast-off confirmation, stdout warning disappearance, `_pindx.mat` presence, standard `results.mat`, and optional short MH only after artifact pass |

D85B plan verdict:

```text
D85B_PLAN_AUDITED_AUTHORIZED_FOR_SMOOTHER_LOCALIZATION
```

## D85C Package-Local Dynare Trace Addendum

D85B removed the missing-varlist warning by passing explicit observed and
single-variable lists, but H2/H3 still exited `-11` after `*_params.mat` and
before `_pindx.mat`, standard `results.mat`, post-estimation `.mod` markers,
or "Total computing time".

The next node may use package-local copies of installed Dynare functions for
trace instrumentation only. This is not a source edit to the installed Dynare
tree. The trace path must include a D76 positive-control replay under the same
instrumented path.

| field | contract |
| --- | --- |
| engineering question | Which Dynare finalization call is the last reached before H2/H3 exit `-11`: post-table save, proposal setup, smoother call, smoother result storage, `_pindx.mat`, or top-level save? |
| baseline/comparator | D76 positive replay under the same D85C trace path must reach the final trace markers and standard `results.mat` |
| primary pass criterion | A trace-local H2 or H3 run writes standard `results.mat`, or the trace ledger identifies the exact last reached marker before native exit |
| veto diagnostics | editing `/usr/lib/dynare`; using instrumentation output as posterior/economic evidence; interpreting a failed D76 trace positive control as H2/H3 evidence; unbounded MCMC |
| explanatory diagnostics | generated instrumented function hashes, D76 trace ledger, H2/H3 trace ledger, stdout/stderr tails, `_params.mat`/`_pindx.mat`/`results.mat` file presence |

D85C plan verdict:

```text
D85C_PLAN_AUDITED_AUTHORIZED_FOR_PACKAGE_LOCAL_DYNARE_TRACE
```

## D85D Positive-Control Reproduction Addendum

D85C is not interpretable as an H2/H3 trace because the D76 positive-control
copy also exited `-11`, and the trace markers did not load. This creates a
higher-priority engineering blocker: before any H2/H3 replay conclusion, D85
must prove that the D76 positive replay success is reproducible under the live
runtime and under package-local copying.

| field | contract |
| --- | --- |
| engineering question | Is the D76 replay success reproducible now, and which single delta causes a D76 positive-control replay copy to exit `-11` in the D85 package? |
| baseline/comparator | Original D76 replay artifact and original D76 `.mod`/mode/data path |
| primary pass criterion | Original D76 rerun still writes standard `results.mat`, and at least one package-local D76 positive-control copy also writes standard `results.mat`; or the exact portability blocker is isolated |
| veto diagnostics | using H2/H3 crash evidence while the D76 positive-control copy fails; interpreting trace markers when positive control fails; editing installed Dynare; unbounded MCMC |
| explanatory diagnostics | original rerun, same-directory copied-stem rerun, D85-package copied-stem rerun, addpath-order trace smoke, output-file inventory, stdout/stderr tails |

D85D plan verdict:

```text
D85D_PLAN_AUDITED_AUTHORIZED_FOR_D76_POSITIVE_CONTROL_REPRODUCTION
```

## D85E Fresh-Artifact Direct-Driver Trace Addendum

D85D exposed a stale-artifact risk in the positive-control logic. The original
D76 directory still contained `*_pindx.mat` and `*_results.mat` from 2026-06-23,
while the 2026-06-24 live rerun refreshed only `*_params.mat` and exited `-11`.
Therefore a file-existence-only positive-control gate is invalid. Any replay
artifact must be fresh relative to the current run start, or it cannot count.

The next source-backed diagnostic uses only fresh package-local stems and the
generated Dynare driver as the execution anchor. This avoids rerunning inside
the historical D76 artifact directory and avoids Dynare front-door path resets
that can hide package-local trace overrides.

| field | contract |
| --- | --- |
| engineering question | Does current Octave/Dynare return from `dynare_estimation(var_list_)` for the D76 positive-control replay and H2/H3 paper-zero variants, and if not, what is the last source-order marker reached after Laplace and `*_params.mat`? |
| baseline/comparator | Fresh package-local D76 positive-control direct-driver replay rebuilt from the accepted D76 `.mod`, mode, and data; no historical output files are counted |
| primary pass criterion | A fresh H2 or H3 direct-driver replay writes fresh standard `*_results.mat`, with 45 estimated dimensions and CBL coefficients inspected |
| positive-control pass criterion | Fresh D76 direct-driver replay reaches `Total computing time` and writes fresh standard `*_results.mat`; otherwise H2/H3 replay-save conclusions remain contaminated by a live-runtime finalization blocker |
| localization criterion | Package-local trace markers identify whether the native exit happens before/inside `DsgeSmoother`, after `DsgeSmoother` but before/inside `store_smoother_results`, after smoother storage but before `_pindx.mat`, or after `_pindx.mat` but before top-level result save |
| veto diagnostics | counting stale D76 files; editing installed Dynare source; source YAML/data/model edits; unbounded posterior/MCMC; treating trace instrumentation as posterior/economic evidence |
| explanatory diagnostics | fresh-output mtime checks, direct driver stdout/stderr, trace ledger, `_params.mat`/`_pindx.mat`/`*_results.mat` freshness, exact source-order marker, D76/H2/H3 comparison |

D85E plan verdict:

```text
D85E_PLAN_AUDITED_AUTHORIZED_FOR_FRESH_ARTIFACT_DIRECT_DRIVER_TRACE
```

## D85F `DsgeSmoother` Internal Localization Addendum

D85E passed the trace-loading control and showed the same crash boundary for
fresh package-local D76, H2, and H3: after `BEFORE DsgeSmoother` and before
`AFTER DsgeSmoother`. D76 positive control is therefore also blocked under the
current live runtime. H2/H3 replay-save conclusions must remain suspended until
the common `DsgeSmoother` native exit is classified.

| field | contract |
| --- | --- |
| engineering question | Which internal `DsgeSmoother` stage triggers the live Octave exit `-11`: model resolution, initial covariance/Lyapunov setup, H1/H3 Kalman smoother call, state-vector expansion, or reconstruction? |
| baseline/comparator | Fresh package-local D76 direct-driver control from D85E, not stale historical D76 output |
| primary pass criterion | A fresh D76 control and at least one H2/H3 replay return from `DsgeSmoother` and write fresh standard results, or the exact internal smoother stage is localized with source-order markers |
| veto diagnostics | source YAML/data/model edits; installed Dynare source edits; counting stale files; unbounded posterior/MCMC; treating smoother-trace success/failure as economic evidence |
| explanatory diagnostics | `DsgeSmoother` trace markers, `kalman_algo`, dimensions of `T/R/Q/H/Z`, fresh `_params/_pindx/_results` artifacts, stdout/stderr tails |

D85F plan verdict:

```text
D85F_PLAN_AUDITED_AUTHORIZED_FOR_DSGE_SMOOTHER_INTERNAL_LOCALIZATION
```

## D85G Documented Lyapunov Backend Repair Addendum

D85F localized the common D76/H2/H3 live-runtime exit to
`lyapunov_solver(T,R,Q,options_)`, before the Kalman smoother call. The local
installed Dynare source documents three non-default Lyapunov backends:
fixed-point (`options_.lyapunov_fp`), doubling (`options_.lyapunov_db`), and
square-root solver (`options_.lyapunov_srs`, requiring the Octave control
package). The safest next repair is a package-local runtime-solver backend
comparison, not an economic-model branch.

| field | contract |
| --- | --- |
| engineering question | Can a documented Lyapunov backend avoid the default Schur/native exit `-11` and return a fresh replay artifact for D76 and then H2/H3? |
| baseline/comparator | D85F default Lyapunov path: fresh D76/H2/H3 all exit `-11` at `DS BEFORE lyapunov_solver` |
| primary pass criterion | A documented backend makes fresh D76 and at least one H2/H3 replay return from `DsgeSmoother`, write fresh `_pindx.mat` and standard `*_results.mat`, and pass 45D/CBL artifact inspection |
| fallback pass criterion | If no backend returns a full result, the backend table distinguishes native solver crash, backend unavailability, nonconvergence, and later smoother-stage crash |
| veto diagnostics | source YAML/data/model edits; installed Dynare source edits; counting stale files; unbounded posterior/MCMC; treating a solver-backend artifact as posterior/economic validity |
| explanatory diagnostics | backend flags, `lyapunov_solver` trace, fresh file checks, residual Lyapunov norm when `Pstar` returns, stdout/stderr, D76/H2/H3 comparison |

D85G plan verdict:

```text
D85G_PLAN_AUDITED_AUTHORIZED_FOR_DOCUMENTED_LYAPUNOV_BACKEND_REPAIR
```

## D85H Clean Replay Artifact Addendum

D85G passed the replay-results gate under documented Lyapunov backends after
restoring Octave's MAT save convention. D85G remains a traced diagnostic
artifact. The next step is to create a clean package-local replay artifact using
the chosen documented backend, without trace overrides, so later mechanics
diagnostics are not tied to instrumentation.

| field | contract |
| --- | --- |
| engineering question | Can the D85G repair be reproduced as a clean package-local replay, using a documented Lyapunov backend and normal MAT save behavior, without trace overrides? |
| baseline/comparator | D85G D76/H2/H3 binary-MAT results under `lyapunov_fp`, `lyapunov_db`, and `lyapunov_srs` |
| selected backend | `lyapunov_db` as first clean candidate because it is documented for large-scale models, is faster than fixed-point in D85G, and returned finite Lyapunov residuals; `lyapunov_fp` and `lyapunov_srs` remain backup backends |
| primary pass criterion | Fresh clean D76, H2, and H3 package-local direct-driver replays exit 0, write binary MAT `*_results.mat`, and pass 45D/CBL artifact inspection |
| veto diagnostics | trace override dependency; source YAML/data/model edits; installed Dynare source edits; stale files; unbounded posterior/MCMC; treating clean replay artifact as posterior/economic validity |
| explanatory diagnostics | stdout/stderr tails, binary MAT file check, 45D/CBL inspection, H2/H3 initial log posterior, standard results presence |

D85H plan verdict:

```text
D85H_PLAN_AUDITED_AUTHORIZED_FOR_CLEAN_LYAPUNOV_BACKEND_REPLAY_ARTIFACT
```

## D85I Bounded Short-MH Mechanics Addendum

D85H passed the clean replay-results gate for D76, H2, and H3 using the
documented `lyapunov_db` backend and binary MAT save behavior. The next
permitted frontier is a bounded mechanics probe, not a posterior or economic
comparison. This addendum carries forward the D85H repair and asks only whether
the paper-zero candidates can proceed past replay into a tiny finite
Metropolis-Hastings mechanics run.

| field | contract |
| --- | --- |
| engineering question | Can D85H H2/H3 paper-zero candidates, with the documented `lyapunov_db` repair, write finite bounded short-MH mechanics artifacts? |
| baseline/comparator | D85H clean H2/H3 replay artifacts and the D63 bounded `mh_replic=40`, one-chain mechanics gate |
| primary pass criterion | Fresh package-local H2 and H3 `mh_replic=40`, `mh_nblocks=1` runs exit cleanly, write standard `*_results.mat`, `*_mh_mode.mat`, and Metropolis chain/history files, with finite `x2` and `logpo2` entries |
| fallback pass criterion | If MH blocks, classify the exact stage and preserve D85H replay artifacts as accepted replay evidence |
| veto diagnostics | source YAML/data/model edits; installed Dynare source edits; stale files; unbounded posterior/MCMC; treating 40 draws as convergence, posterior validity, model selection, economic analysis, shock extraction, counterfactual readiness, or final BGS truth |
| explanatory diagnostics | stdout/stderr tails, binary MAT checks, `x2` and `logpo2` finiteness, acceptance/history fields when present, H2/H3 comparison, saved result paths |

D85I plan verdict:

```text
D85I_PLAN_AUDITED_AUTHORIZED_FOR_BOUNDED_SHORT_MH_MECHANICS
```

## Forbidden Actions

- Editing source YAML, source data, or source model files.
- Branch deletion.
- Unbounded posterior/MCMC or long posterior claims.
- Shock extraction or counterfactual runtime.
- Final BGS truth claims unless final code and doc gates pass.
- Treating a replay-save workaround as posterior/economic evidence.
- Blind optimizer/model branching without a replay-save/source-code rationale.

## Close Conditions

```text
D85_REPLAY_RESULTS_MAT_GATE_PASS_MH_MECHANICS_READY
D85_REPLAY_STANDARD_SAVE_BLOCKED_SUBSTITUTE_ARTIFACT_PASS_WITH_LIMITS
D85_REPLAY_SAVE_EXIT_MINUS_11_EXACTLY_CLASSIFIED_REMAINING_BLOCKER
D85_REQUIRES_SENIOR_PI_INTERVENTION
```

If D85 closes without final code/doc gates, it is a phase close only, not overall
project completion.
