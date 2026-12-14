# D43 Close Record

Date: 2026-06-18

Verdict:

`CLOSED_PASS_WITH_LIMITS_D43_FINITE_START_FILTERED_10_STEP_MCMC_PILOT`

## Work Completed

- Created the D43 runtime plan with evidence contract, default/assumption audit,
  skeptical plan audit, runtime contract, stop conditions, and forbidden claims.
- Implemented a package-local D43 runner derived from the D41 runtime lane.
- Executed exactly 10 finite-start-filtered MCMC steps in `bgs-pydsge-py38`
  under `timeout 1800`.
- Preserved the fresh HDF backend, raw result JSON, compatibility shim report,
  rejected-start table, and per-step log-probability summary.
- Performed a focused post-run HDF acceptance audit after the initial runner
  failed to extract acceptance from the backend.
- Patched the runner for future acceptance extraction through `h5py`.

## Key Evidence

| item | value |
| --- | --- |
| backend | `run/output/d43_10step_sampler.h5` |
| chain shape | `10 x 108 x 54` |
| log-prob shape | `10 x 108` |
| finite log-probs | `1080 / 1080` |
| accepted moves | `180` |
| starts attempted | `109` |
| rejected starts | `1` |
| wall time | about `653.55` seconds |

## Decision Table

| decision | primary criterion status | veto diagnostic status | main uncertainty | next justified action | not concluded |
| --- | --- | --- | --- | --- | --- |
| close D43 as passed with limits | `PASS_AFTER_HDF_ACCEPTANCE_AUDIT` | no backend, finite-log-prob, acceptance, timeout, or source-edit veto remains | short sampler mechanics do not certify the model being sampled | pydsge executable-semantics audit before any longer sampler ladder | no posterior validity, convergence, parameter estimate, branch truth, final BGS model, counterfactual, shock extraction, or QE headline claim |

## Post-Run Red-Team Note

The strongest alternative explanation is that the author-code lane is
mechanically runnable but not yet semantically aligned with the intended BGS
model or our Dynare diagnostic family. A 10-step sampler pass could be
misleading if treated as evidence about posterior validity, model truth, or QE
claims. The next audit must inspect the equations, observables, priors, timing,
ELB handling, and known L64/L68/EQ8 ambiguities in the pydsge/YAML lane before
any longer sampler run is promoted.

## Exact Next Frontier

`BGS_D44_PYDSGE_EXECUTABLE_SEMANTICS_AUDIT`

D44 should compare the runnable pydsge/YAML lane against the BGS paper,
source-led baseline/delta artifacts, and the Dynare diagnostic family. It
should answer: what model did D43 actually sample?

## Non-Claims

D43 does not establish posterior validity, convergence, parameter estimates,
branch truth, final BGS model status, BGS correctness, Dynare equivalence,
counterfactual replication, shock extraction, QE transmission validation, or
the paper's headline QE result.
