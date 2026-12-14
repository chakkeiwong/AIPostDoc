# BGS D40 Prior-Start And Loglike Failure-Mode Diagnostic Plan

Date: 2026-06-18

Master-program row: `0.859EB`

## Objective

Diagnose the D39 finding that 107 of 108 one-step MCMC log probabilities were
finite. Before any longer sampler run, classify whether nonfinite log
probabilities are routine prior-support noise, a filter/likelihood failure mode,
or a start-policy blocker.

## Evidence Contract

| field | contract |
| --- | --- |
| question | What fraction of prior starts have finite `lprob`, and what failure signatures appear for nonfinite starts? |
| exact baseline/comparator | D39 one-step backend result and D38 pre-MCMC setup. |
| primary criterion | Bounded no-MCMC diagnostic evaluates at least 216 prior starts through `mod.lprob`, records finite fraction, summary statistics, worst/failing indices, and representative parameter summaries. |
| veto diagnostics | running MCMC; promoting finite fraction to posterior validity; editing source YAML/data; silently ignoring nonfinite starts; treating one seed as final. |
| explanatory diagnostics | finite count, log-prob quantiles, nonfinite parameter rows, per-start runtime, failure/no-exception status, start-filtering implication. |
| not concluded | no posterior validity, no convergence, no model truth, no branch truth, no final BGS model, no QE headline claim. |
| preserving artifact | D40 result JSON, finite-log-prob table, nonfinite-start table, local check/readout/close records, master-program update. |

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | Controlled: D40 uses the same pydsge setup path as D38/D39. |
| proxy metric risk | Controlled: finite likelihood starts only support initialization policy, not posterior validity. |
| missing stop condition | Controlled: no MCMC; fixed number of starts; timeout. |
| hidden assumption risk | Controlled: sample count, seed, and compatibility shims are recorded. |
| artifact-answer mismatch | PASS: artifacts answer failure-mode/start-policy question. |

Execution may proceed.
