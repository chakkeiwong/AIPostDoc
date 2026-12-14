# D56H Node 004: MH40 Cova0 Option Blocker

Date: 2026-06-21

## Node Classification

```text
FIXABLE_PLAN_BLOCKER_REPAIR
EXPAND_NOW_TO_COVA1_MH40
```

## Observation

The first D56H tiny mechanics variant used:

```text
mode_compute=0
mh_replic=40
cova_compute=0
```

Dynare parsed the model but exited before MCMC:

```text
check_posterior_sampler_options:: I cannot start the MCMC because the Hessian of the posterior kernel at the mode was not computed
check_posterior_sampler_options:: or there is no previous MCMC to load
```

The relevant local Dynare source witness is
`/usr/lib/dynare/matlab/check_posterior_sampler_options.m`: for the default
`MCMC_jumping_covariance='hessian'`, MCMC requires `cova_compute=1` unless a
previous MH covariance is loaded.

## Decision

This is a mechanical option blocker, not a scientific failure of the D56H
mode. The closest repair is a package-local one-line successor variant:

```text
d56h_w48_freeze_phi_y_lev_mh40_cova1.mod
```

using the same finite/PD mode file and changing only:

```text
cova_compute=0 -> cova_compute=1
```

## Non-Claims

The cova1 repair is still a tiny mechanics gate. It does not establish
posterior validity, convergence, final BGS truth, pydsge-Dynare equivalence,
shock extraction, counterfactual readiness, or production prior policy.
