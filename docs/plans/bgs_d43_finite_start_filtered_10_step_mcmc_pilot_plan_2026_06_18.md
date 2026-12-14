# BGS D43 Finite-Start Filtered 10-Step MCMC Pilot Plan

Date: 2026-06-18

Master-program row: `0.859EE`

## Objective

Execute the D42-approved short pydsge sampler pilot in the isolated historical
`bgs-pydsge-py38` environment. D43 tests whether the D41 finite-start-filtered
sampler mechanics can continue to exactly 10 stored steps with a fresh
package-local backend.

This is a debugging/runtime mechanics block only. It is not posterior
estimation, convergence evidence, branch promotion, counterfactual replication,
or a final BGS model test.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the D41 finite-start-filtered BGS pydsge sampler continue from finite prior starts for exactly 10 stored steps without storage, finite-log-prob, or catastrophic acceptance failure? |
| exact baseline/comparator | D41 3-step backend: chain shape `3 x 108 x 54`, log-prob shape `3 x 108`, all `324` log-prob entries finite, accepted move count `67`, wall time about `313` seconds. |
| primary criterion | Generate 108 finite starts, preserve rejected starts, run exactly 10 MCMC steps with a fresh package-local HDF backend, read the backend, and record chain/log-prob/acceptance/runtime diagnostics. |
| veto diagnostics | backend unreadable; chain shape not `10 x 108 x 54`; any nonfinite stored log-probability; zero accepted moves; runtime exceeds `1800` seconds; source YAML/data/model edit; sampler crash. |
| explanatory diagnostics | starts attempted, rejected-start table, setup time, finite-start collection time, MCMC time, wall time, runtime per step, backend size, log-prob min/median/max per step, accepted move count and fraction. |
| not concluded | no posterior validity, convergence, parameter estimate, branch truth, final BGS model, pydsge scientific validation, Dynare alignment, counterfactual, shock extraction, or headline QE claim. |
| preserving artifact | D43 plan, run script, result JSON, per-step log-prob table, rejected-start table, backend, local check record, result note, close record, senior-PI readout, and master-program update. |

## Runtime Contract

| choice | setting | reason |
| --- | --- | --- |
| environment | `bgs-pydsge-py38` | D37-D41 identify this as the working historical pydsge lane. |
| source YAML/data | read-only local BGS replication assets | Runtime tests author-code lane without source edits. |
| starts | collect 108 finite starts | Red-blue/DIME minimum for 54 dimensions; D40-D41 support finite-start filtering. |
| MCMC steps | exactly 10 | D42 selected this as the next safe rung after the 3-step pass. |
| timeout | `timeout 1800` | Allows setup plus 10 steps without silently becoming an open-ended run. |
| backend | fresh package-local HDF: `run/output/d43_10step_sampler.h5` | Avoids contaminating D39/D41 evidence. |
| update frequency | disabled | Avoids misleading convergence summaries on a tiny diagnostic run. |
| stop after run | yes | No 20-step, posterior, or counterfactual work may be chained to D43. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| `bgs-pydsge-py38` | D37-D41 pass records | Historical package stack parses and runs where Python 3.10 fails | Environment-specific behavior could differ from modern pydsge | Record package/runtime paths and preserve Python 3.10 as nonleading comparator | reviewed runtime lane |
| finite-start filtering | D40-D41 | Prior draws can include rare `-inf` starts; filtering prevents known storage contamination | Filtering could hide pathological prior regions | Record attempts and rejected starts | diagnostic policy |
| fresh backend | D42 | Makes backend readout unambiguous | Prevents testing resume behavior | Backend path and size recorded | reviewed default for D43 |
| 10 steps | D42 | Next rung after 3 steps; bounded runtime | Too short for posterior conclusions | Non-claims and step-shape check | mechanics diagnostic only |
| DIME move and `tune=1` | D39-D41 author-script-compatible path | Same sampler entry family already passed | Sampler tuning may be poor | Acceptance count/fraction only, no convergence claim | inherited baseline |

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | PASS: D43 follows D41 and D42, not the Dynare diagnostic lane. |
| proxy metric risk | PASS: acceptance and finite log-probs are mechanics diagnostics only, not posterior validity. |
| missing stop condition | PASS: exactly 10 steps, `timeout 1800`, and stop-after-run are explicit. |
| unfair comparison risk | PASS: no candidate pruning or cross-lane ranking is authorized. |
| hidden assumption risk | PASS_WITH_LIMITS: inherited compatibility shims and sampler choices are recorded as runtime-lane assumptions. |
| stale context risk | PASS: D42 is the immediate protocol and D41 is the immediate runtime baseline. |
| artifact-answer mismatch | PASS: D43 artifacts answer short-run continuation mechanics only. |

Execution may proceed under this plan.

## Forbidden Claims And Actions

- Do not edit source YAML, source data, source model files, or candidate-family
  files.
- Do not run 20-step or longer MCMC as part of D43.
- Do not extract posterior objects, shocks, IRFs, QE counterfactuals, or policy
  claims.
- Do not claim convergence, posterior validity, branch truth, pydsge scientific
  validation, Dynare equivalence, final BGS model, or BGS correctness.

## Planned Command

```text
timeout 1800 conda run -n bgs-pydsge-py38 python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d43_finite_start_filtered_10_step_mcmc_pilot_2026_06_18/run/d43_finite_start_10step_mcmc.py
```
