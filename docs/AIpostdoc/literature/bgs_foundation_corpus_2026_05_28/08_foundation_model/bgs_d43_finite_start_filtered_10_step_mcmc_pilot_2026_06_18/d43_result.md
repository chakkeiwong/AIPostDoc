# BGS D43 Result: Finite-Start Filtered 10-Step MCMC Pilot

Date: 2026-06-18

Plan:
`docs/plans/bgs_d43_finite_start_filtered_10_step_mcmc_pilot_plan_2026_06_18.md`

Verdict:

`CLOSED_PASS_WITH_LIMITS_D43_FINITE_START_FILTERED_10_STEP_MCMC_PILOT`

## Executive Result

D43 executed the D42-approved 10-step pydsge sampler pilot in the isolated
`bgs-pydsge-py38` lane. The run used 108 finite prior starts, preserved one
rejected `-inf` start, wrote a fresh package-local HDF backend, and completed
under the 1800-second cap.

The D43 backend passed the mechanics contract after direct HDF acceptance audit:

| diagnostic | value |
| --- | --- |
| setup status | `OK` |
| finite starts | `108` |
| starts attempted | `109` |
| rejected starts | `1` |
| MCMC steps | `10` |
| backend chain shape | `10 x 108 x 54` |
| backend log-prob shape | `10 x 108` |
| finite stored log-probs | `1080 / 1080` |
| accepted move count | `180` |
| accepted fraction over step-walker cells | `0.16666666666666666` |
| setup time | about `16.50` seconds |
| finite-start collection time | about `183.45` seconds |
| MCMC time | about `452.95` seconds |
| MCMC seconds per step | about `45.30` seconds |
| wall time | about `653.55` seconds |
| backend size | `3,386,360` bytes |

## Log-Probability Diagnostics

All stored log-probabilities are finite. The backend-wide finite log-probability
range is from `-129840.75388699885` to `-19893.74107001229`, with median
`-44956.71542539969`.

The per-step summary is preserved in:

```text
run/d43_step_logprob_summary.tsv
```

The median stored log probability improved from about `-48616.82` at step 0 to
about `-40275.31` at step 9. This is an explanatory mechanics diagnostic only;
it is not posterior convergence evidence.

## Rejected Start

Finite-start filtering again found one rejected draw:

```text
run/d43_rejected_start_table.tsv
```

The rejected draw had `log_prob = -inf` and no exception, matching the D40-D41
diagnosis that rare nonfinite prior starts are a start-filtering issue rather
than a broad setup failure.

## Acceptance Extractor Note

The raw D43 result JSON reports `contract_pass: false` because the initial
runner did not extract the HDF `accepted` dataset correctly. A focused post-run
HDF audit directly read `mcmc/accepted` and found `180` accepted moves. The
runner has been patched for future reruns, but the raw run JSON was left as the
original run output.

Audit artifact:

```text
d43_hdf_acceptance_audit.md
```

## What D43 Establishes

D43 establishes that the local BGS pydsge author-code lane can execute a
finite-start-filtered, stored, 10-step MCMC mechanics pilot in the historical
Python 3.8 environment without backend, finite-log-probability, or catastrophic
acceptance failure.

## What D43 Does Not Establish

D43 does not establish posterior validity, convergence, parameter estimates,
branch truth, final BGS model status, Dynare alignment, counterfactual
replication, shock extraction, QE transmission validation, or the paper's
headline QE claim.

## Next Frontier

The next endpoint-relevant frontier should be a pydsge executable-semantics
audit before any longer sampler ladder. The audit should inspect what the
author-code lane is actually running: YAML equations, observables, priors,
timing, ELB/ZLB handling, QE/CBL blocks, and the known L64/L68/EQ8 branch
ambiguities against the source-led baseline and Dynare diagnostic family.
