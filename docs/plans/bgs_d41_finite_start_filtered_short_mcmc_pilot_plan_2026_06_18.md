# BGS D41 Finite-Start Filtered Short MCMC Pilot Plan

Date: 2026-06-18

Master-program row: `0.859EC`

## Objective

Run a bounded short MCMC pilot after D40 established that finite-start
prefiltering is needed but nonfinite starts are rare. D41 tests continuation
mechanics, storage, acceptance, and immediate sampler failure modes only.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the BGS pydsge sampler run a few stored steps from finite prior starts without immediate API/storage/likelihood failure? |
| exact baseline/comparator | D39 one-step stored backend pass; D40 finite-start diagnostic. |
| primary criterion | Generate 108 finite starts, preserve rejected starts, run exactly 3 MCMC steps with package-local backend, and record backend chain/log-prob/acceptance diagnostics. |
| veto diagnostics | more than 3 steps; posterior/convergence claims; source YAML/data edits; ignoring rejected starts; using the result for scientific parameter inference. |
| explanatory diagnostics | draws attempted, finite/rejected starts, backend shapes, finite log-prob counts, acceptance fraction summary, runtime per step. |
| not concluded | no posterior validity, convergence, model truth, branch truth, final BGS model, counterfactual, shock extraction, or QE headline claim. |
| preserving artifact | D41 result JSON, rejected-start table, backend file, close/readout/check records, master-program update. |

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | Controlled: follows D38-D40 runtime lane. |
| proxy metric risk | Controlled: 3-step run only tests continuation mechanics. |
| missing stop condition | Controlled: exactly 3 steps, timeout, package-local backend. |
| hidden assumption risk | Controlled: finite-start filtering, seed, and rejection counts recorded. |
| artifact-answer mismatch | PASS: artifacts answer short-run mechanics only. |

Execution may proceed.
