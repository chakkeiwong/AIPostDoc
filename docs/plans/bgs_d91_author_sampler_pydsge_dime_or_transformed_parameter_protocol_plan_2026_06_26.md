# BGS D91 Author-Sampler pydsge/DIME Or Transformed-Parameter Protocol Plan

Date: 2026-06-26

## Phase Objective

D91 executes the D90 handoff:

```text
D91_AUTHOR_SAMPLER_PYDSGE_DIME_OR_TRANSFORMED_PARAMETER_PROTOCOL_GATE
```

The endpoint is not "more MCMC." The endpoint is a decision-ready package that
answers whether the D75-D restricted candidate should next be debugged through
the author-style pydsge/DIME sampler lane or through a source-justified
transformed-parameter Dynare protocol.

D91 is not overall BGS completion. Overall completion still requires final code
and final document gates: runnable package-local code, finite/PD or justified
alternative covariance/mode gate, posterior/mechanics diagnostics appropriate
to the claim, parameter/observable/data mapping, source/code delta reasoning,
and exact remaining nonclaims.

## Entry Conditions

| condition | status |
| --- | --- |
| D90 Dynare D75-D B2 mechanics | passed: finite four-chain artifacts and target acceptance |
| D90 posterior diagnostic gate | blocked: max split R-hat `1.736`, `11/45` above `1.1` |
| D90 source transform diagnostic | narrowed root label issue, still blocked |
| D76 restricted pydsge surface | passed: 45-row D75-D restricted YAML and objective bridge |
| Historical pydsge environment | available by artifact: `/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python` used by D38-D43/D76 |
| Author-code sampler witness | official projectlib script uses pydsge, `emcwrap.DIMEMove(aimh_prob=0.1)`, `nwalks=200`, prior transform, and `mod.mcmc` |

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the known local pydsge/DIME environment run a bounded author-style diagnostic for the D75-D restricted surface, and does it materially change the D90 posterior-geometry blocker diagnosis? |
| baseline/comparator | D90 Dynare B2 (`mh_jscale=0.20`, four chains, target acceptance but failed R-hat/ESS), D76 restricted pydsge mapping/objective bridge, D43 author-lane pydsge 10-step mechanics pass |
| primary pass criterion | A package-local D91 runner verifies pydsge/DIME import/setup in the py38 env, loads the D75-D restricted YAML/data, reproduces projected-mode finite log probability, collects enough finite starts, and completes a bounded DIME mechanics probe with readable finite HDF backend. |
| diagnostics that can veto | missing/incorrect env, pydsge import/setup failure, D75-D restricted mapping drift, nonfinite projected mode, unable to collect finite starts, DIME/HDF backend failure, stale artifacts, source YAML/data/model edit, treating short DIME mechanics as posterior convergence. |
| explanatory diagnostics | pydsge prior names, finite-start rate, log-probability ranges by step, HDF chain/log-prob shapes, accepted-move counts, watched-parameter summaries for D90 blocker families, root source-transform summaries if enough draws exist. |
| not concluded | no posterior convergence, no posterior validity, no active `lamb_cbl` posterior, no full 54-row BGS model, no pydsge-Dynare equivalence, no shock extraction, no counterfactual readiness, no QE/CBL headline replication, no final unique BGS truth. |
| preserving artifacts | D91 package under `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26/` plus this plan and master-program row. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| D75-D restricted candidate | D75-D/D76/D77/D90 | current leading restricted matched candidate after H2/H3 weak-identification block | fixed `lamb_cbl=0.149` overinterpreted as full model | carry fixed-row nonclaim and 45-row count | reviewed baseline |
| pydsge py38 env | D38-D43/D76 artifacts | closest known working local author-stack environment | current shell env lacks pydsge and could falsely block author-lane | direct import/setup probe with executable recorded | closest known-answer delta |
| `DIMEMove(aimh_prob=0.1)` | official projectlib script | closest source-code sampler delta from plain Dynare RWMH | short DIME mechanics mistaken for convergence | bounded step count and nonclaims | author-code witness |
| finite-start prefilter | D40-D43 | prior starts can be nonfinite; finite-start collection avoids false sampler failures | start-filtering biases posterior if treated as final sample | mechanics-only label; record rejected count | reviewed diagnostic |
| D76 restricted YAML/data | D76 objective bridge | keeps pydsge surface matched to D75-D Dynare restriction | stale or wrong YAML/data copy | hash/source audit and 45-row prior-name check | reviewed baseline |
| short DIME probe | D43 mechanics scale and current budget | answers environment/sampler mechanics before any long author sampler | too short to diagnose convergence | only mechanics gate; no posterior claim | bounded diagnostic |
| transformed Dynare fallback | D90 transform diagnostic | required if pydsge lane is unavailable or insufficient | fallback becomes another blind Dynare run | source-transform protocol must use root/source coordinates and blocker-family ledger | conditional fallback |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D91 starts from D90 B2 and D76 D75-D restricted pydsge bridge, not from the full 54-row source YAML or old D63/D64 controls. |
| proxy metric promoted | PASS: a short DIME mechanics pass can only nominate the author-lane protocol; it cannot certify posterior validity. |
| missing stop conditions | PASS: D91 closes as author-lane ready, transformed-Dynare fallback nominated, exact blocker, or final gate pass only if final gates actually pass. |
| unfair comparison | PASS: D91 compares sampler/protocol mechanics, not posterior estimates. Dynare B2 remains the posterior-diagnostic baseline. |
| hidden assumptions | PASS: fixed `lamb_cbl`, 45-row restriction, py38 compatibility shims, and finite-start filtering are all recorded. |
| stale context | PASS: runner must read D76 and D90 artifacts directly and hash copied package-local inputs. |
| artifact-answer mismatch | PASS: the artifacts answer whether the next legitimate debugging route is author-style pydsge/DIME or transformed-parameter Dynare, not whether BGS is final. |

Audit verdict:

```text
D91_PLAN_AUDITED_AUTHOR_SAMPLER_PROBE_FIRST_TRANSFORMED_DYNARE_FALLBACK
```

## Execution Ladder

1. Create D91 package-local input copies and source hash audit from D76/D90.
2. Probe the known py38 pydsge environment with compatibility shims.
2a. If the local D91 data copy has a delimiter or date-token mismatch, repair only the package-local reader to preserve the same source copy and rerun the same probe.
3. Load D75-D restricted YAML/data, use the 187-row explicit date window, author QE measurement covariance, and D76 projected mode.
4. Verify 45-dimensional pydsge surface, prior names, observables, and finite projected-mode log probability.
5. Collect finite starts using pydsge prior draws and record rejected attempts.
6. Run a bounded DIME mechanics probe only if preflight gates pass.
7. Read HDF backend, record finite log-probability, accepted moves, and watched blocker-family summaries.
8. If pydsge/DIME probe passes mechanics, nominate a longer author-lane protocol with explicit posterior diagnostics; do not call the short probe final.
9. If pydsge/DIME probe is blocked, write exact blocker and nominate the transformed-parameter Dynare protocol if safe.
10. Write D91 phase close, gap ledger, senior-PI readout, node card, and master-program update.

## Allowed

- Package-local copies, scripts, HDF backend, logs, and diagnostics.
- Bounded pydsge/DIME mechanics diagnostics in the existing `bgs-pydsge-py38` env.
- Bounded read-only or package-local transformed-coordinate diagnostics from existing D90 chains.
- Source/code inspection and node-card creation.

## Forbidden

- Source YAML/data/model edits.
- Installed pydsge/Dynare/emcwrap/grgrlib edits.
- New package installation unless separately authorized.
- Branch deletion.
- Unbounded posterior/MCMC.
- Shock extraction, historical decomposition, or counterfactuals.
- Final BGS truth, full 54-row, active `lamb_cbl`, QE/CBL headline, or posterior-validity claims unless declared final gates pass.

## Close Conditions

```text
D91_AUTHOR_STYLE_PYDSGE_DIME_MECHANICS_READY_FOR_BOUNDED_PROTOCOL
D91_AUTHOR_STYLE_PYDSGE_DIME_BLOCKED_WITH_EXACT_ENV_OR_RUNTIME_BLOCKER
D91_TRANSFORMED_PARAMETER_DYNARE_PROTOCOL_NOMINATED_WITH_SOURCE_COORDINATES
D91_FINAL_CODE_AND_DOC_GATE_PASS_WITH_RESTRICTED_NONCLAIMS
```

Unless `D91_FINAL_CODE_AND_DOC_GATE_PASS_WITH_RESTRICTED_NONCLAIMS` is reached,
D91 is a phase close only, not overall BGS completion.
