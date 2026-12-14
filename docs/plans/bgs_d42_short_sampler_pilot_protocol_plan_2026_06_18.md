# BGS D42 Short Sampler Pilot Protocol

Date: 2026-06-18

Master-program row: `0.859ED`

## Objective

Define the next executable sampler pilot after D41 without overclaiming. The
next run may test whether the BGS pydsge sampler can continue for a small number
of stored steps with finite-start filtering, but it must not be interpreted as a
posterior, convergence, replication, or scientific estimate.

## Evidence Contract For Next Runtime Block

| field | contract |
| --- | --- |
| question | Can the D41 finite-start-filtered sampler continue for a short 10-20 step pilot without storage, finite-log-prob, or catastrophic acceptance failure? |
| exact baseline/comparator | D41 3-step backend with chain shape 3 x 108 x 54, all 324 log-prob entries finite, accepted move count 67. |
| primary criterion | A package-local backend for 10-20 stored steps exists; all log-prob entries are finite; backend is readable; accepted moves are nonzero; runtime is recorded. |
| veto diagnostics | backend unreadable; any nonfinite stored log probability; zero accepted moves; runtime exceeds the declared cap; source YAML/data edit; sampler crashes. |
| explanatory diagnostics | acceptance fraction summary, log-prob min/median/max per step, runtime per step, rejected finite-start table, backend size, resumed-vs-fresh decision. |
| not concluded | no posterior validity, convergence, parameter estimates, branch truth, final BGS model, counterfactual, shock extraction, or headline QE claim. |
| preserving artifact | D43 runtime plan/result package, backend, run manifest, senior-PI readout, master-program row update. |

## Recommended D43 Runtime Contract

| choice | setting | reason |
| --- | --- | --- |
| environment | `bgs-pydsge-py38` | D37-D41 identify this as the working pydsge lane. |
| starts | collect 108 finite starts | Red-blue/DIME minimum for 54 dimensions; D40-D41 support finite-start filtering. |
| MCMC steps | 10 initially, not 20 | D41 took about 72 seconds per step on average after setup; 10 steps is a safer next rung. |
| timeout | 1800 seconds | Gives room for 10 steps plus setup without silently becoming an open-ended run. |
| backend | package-local fresh HDF | Avoids contaminating D39/D41 evidence; fresh pilot is easier to inspect. |
| update frequency | disabled or greater than steps | Avoids misleading convergence summaries on tiny runs. |
| success criterion | readable backend, 10 x 108 x 54 chain, 100 percent finite log-prob, nonzero accepted moves | Tests mechanics only. |
| stop after run | yes | Do not chain into longer MCMC until D43 is read and protocol revised. |

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | Controlled: protocol uses D41 as the immediate baseline. |
| proxy metric risk | Controlled: 10-step pilot is mechanics evidence only. |
| missing stop condition | Controlled: explicit step count, timeout, and stop-after-run rule. |
| hidden assumption risk | Controlled: finite-start filtering and historical env are inherited from D37-D41 evidence. |
| artifact-answer mismatch | PASS: D43 would answer short-pilot mechanics, not posterior validity. |

## D42 Verdict

`CLOSED_PASS_WITH_LIMITS_D42_SHORT_SAMPLER_PILOT_PROTOCOL_READY`

Next executable block:

```text
BGS_D43_FINITE_START_FILTERED_10_STEP_MCMC_PILOT
```

No sampler execution is part of D42.
