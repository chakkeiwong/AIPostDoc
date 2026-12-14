# BGS D41 Result: Finite-Start Filtered Short MCMC Pilot

Date: 2026-06-18

## Verdict

`CLOSED_PASS_WITH_LIMITS_D41_FINITE_START_FILTERED_SHORT_MCMC_PILOT`

D41 shows that the BGS pydsge sampler can continue beyond the one-step D39
entry smoke when initialized from finite prior starts.

## Evidence

| metric | value |
| --- | --- |
| finite starts required | 108 |
| starts attempted | 109 |
| rejected starts | 1 |
| rejected reason | `-inf` log probability |
| MCMC steps | 3 |
| backend chain shape | 3 x 108 x 54 |
| backend log-prob shape | 3 x 108 |
| finite backend log-prob entries | 324 of 324 |
| accepted move count | 67 |
| finite-start collection time | about 81 seconds |
| MCMC time | about 217 seconds |
| total wall time | about 313 seconds |
| backend | `run/output/d41_short_sampler.h5` |

## Interpretation

The immediate pydsge sampling mechanics are working in the historical
environment with finite-start filtering:

- model setup works;
- finite prior starts can be collected cheaply enough for short pilots;
- package-local backend storage works;
- three stored sampler steps complete;
- all stored log probabilities are finite.

This supports a next bounded sampler-design block. It does not support any
posterior or convergence claim.

## Non-Claims

D41 is not a real posterior run. It does not establish convergence, parameter
estimates, branch truth, final BGS model, counterfactuals, shock extraction, or
headline QE claims.

## Next Frontier

`BGS_D42_SHORT_SAMPLER_PILOT_PROTOCOL`

Before running more steps, write a real short-sampler protocol: runtime budget,
walker/step ladder, finite-start policy, backend/resume policy, acceptance and
finite-log-prob veto checks, and exact non-claims. The first candidate runtime
step could be a 10-20 step pilot, but only after the protocol is written.

