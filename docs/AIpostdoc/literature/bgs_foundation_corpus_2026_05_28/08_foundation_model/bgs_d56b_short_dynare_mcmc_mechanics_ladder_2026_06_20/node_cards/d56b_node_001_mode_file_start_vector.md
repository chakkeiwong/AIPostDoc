# D56B-NODE-001 Mode File Start Vector

Date: 2026-06-20

Work order ID: `BGS-D56B-SHORT-DYNARE-MCMC-MECHANICS`

## Discovery

The first D56-B runtime exited 0 and evaluated the likelihood, but did not create
a `metropolis/` folder or chain files. Dynare source inspection explains why:
for order-1 estimation with `mode_compute=0` and empty `mode_file`,
`dynare_estimation_1.m` returns after initial likelihood/smoother work before
the MCMC block.

## Proposed Disposition

```text
EXPAND_NOW
```

## Repair

Create a package-local synthetic mode/start file containing exactly the active
D56-B estimated-parameter initial values and parameter names, then rerun the same
short mechanics command with:

```text
mode_file='d56b_start_mode.mat'
MCMC_jumping_covariance=prior_variance
```

This does not estimate a posterior mode and does not supply a tuned Hessian.
It only lets Dynare enter the MCMC mechanics path instead of returning early.

## Boundary Check

| boundary | verdict |
| --- | --- |
| source YAML/data/model edit | no |
| economic equation edit | no |
| serious mode search | no |
| tuned posterior/covariance protocol | no |
| long MCMC | no |
| final-model or posterior-validity claim | no |

## Supervisor Decision

```text
APPROVE_EXPAND_NOW
```

Rationale: the repair directly targets the D56-B objective, is package-local,
and preserves the mechanics-only evidence contract.

