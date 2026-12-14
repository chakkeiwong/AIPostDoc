# BGS D39 Result: Tiny pydsge MCMC Entry Smoke

Date: 2026-06-18

## Verdict

`CLOSED_PASS_WITH_LIMITS_D39_TINY_MCMC_API_STORAGE_ENTRY`

D39 shows that the BGS pydsge stack can enter the MCMC API and write/read a
package-local HDF backend in the isolated `bgs-pydsge-py38` environment.

## Evidence

| check | result |
| --- | --- |
| setup inherited from D38 | OK |
| DIME move | OK, `DIMEMove` |
| prior starts | OK, 108 x 54 |
| red-blue walker-count repair | needed; 8 walkers failed, 108 walkers passed the API requirement |
| backend-storage repair | needed; `debug=True` ran in memory, `debug=False` stored to HDF |
| MCMC steps | exactly 1 |
| MCMC entry status | OK |
| backend path | `run/output/d39_tiny_sampler.h5` |
| backend size | about 3.2 MB |
| backend chain shape | 1 x 108 x 54 |
| backend log-prob shape | 1 x 108 |
| finite log probabilities | 107 of 108 |
| elapsed wall time | about 201 seconds |

## Interpretation

The pydsge/emcee/emcwrap sampling boundary is no longer blocked at import,
model setup, DIME move construction, walker initialization, MCMC call entry, or
HDF backend storage.

The single nonfinite log probability is not a posterior verdict. It is a
diagnostic signal for the next block: determine whether nonfinite prior starts
are expected under the prior/support geometry, whether a filter/likelihood
failure occurs for identifiable parameter regions, and what start-filtering
policy the author code implicitly expects.

## Non-Claims

D39 is not a posterior run. It does not establish convergence, model validity,
branch truth, counterfactual replication, shock extraction, final BGS model, or
headline QE claims.

## Next Frontier

`BGS_D40_PRIOR_START_AND_LOGLIKE_FAILURE_MODE_DIAGNOSTIC`

Use bounded no-MCMC diagnostics plus, if needed, tiny one-step repeats to
characterize finite versus nonfinite starts before any longer sampler run is
considered.

