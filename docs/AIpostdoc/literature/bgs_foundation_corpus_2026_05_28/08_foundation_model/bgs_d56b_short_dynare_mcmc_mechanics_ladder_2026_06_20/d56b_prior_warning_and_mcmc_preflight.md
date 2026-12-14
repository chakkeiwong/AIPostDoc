# D56-B Prior-Warning And MCMC Preflight

Date: 2026-06-20

Work order ID: `BGS-D56B-SHORT-DYNARE-MCMC-MECHANICS`

## Parent Evidence

| item | value |
| --- | --- |
| D56-A close verdict | `CLOSED_PASS_WITH_LIMITS_D56A_DYNARE_LIKELIHOOD_SMOKE` |
| D56-A initial log posterior/likelihood | `-75647.9258` |
| D56-A Dynare equations | 90 |
| D56-A warnings requiring review | `theta` and `pac` prior distributions have unbounded density |

## Warning Quarantine

| parameter | D56-A active prior row | D56-B action | rationale | non-claim |
| --- | --- | --- | --- | --- |
| `theta` | `theta,0.95,0.01,0.999,BETA_PDF,0.95,0.05;` | frozen at inherited calibration `theta = 0.95` | removes the known unbounded-prior warning before mechanics MCMC | not a production prior decision |
| `pac` | `pac,2.0,0.1,20,GAMMA_PDF,2.0,4.0;` | frozen at inherited calibration `pac = 1` | removes the known unbounded-prior warning and exposes that the D56-A prior mean differed from calibration | not a production prior decision |

## Mechanics Proposal Policy

| option | value | reason | status |
| --- | --- | --- | --- |
| `mode_compute` | 0 | avoid mode-search runtime class in D56-B | mechanics-only |
| `MCMC_jumping_covariance` | `prior_variance` | Dynare-supported route that avoids missing Hessian/mode-file blocker | convenience mechanics proposal |
| `mh_replic` | 120 | bounded short rung, large enough to avoid a deliberately tiny post-summary sample | not convergence |
| `mh_nblocks` | 1 | startup/artifact test only | no between-chain evidence |
| `mh_drop` | 0 | preserve all short-run mechanics draws | not production |
| `mh_jscale` | 0.05 | conservative short-run proposal scale | not tuned |
| `sub_draws` | 0 | skip posterior computations not needed for mechanics | not posterior analysis |
| `nodiagnostic`, `nograph`, `nodisplay` | enabled | avoid graphics/diagnostics not meaningful at this rung | not convergence |

## Preflight Verdict

```text
D56B_PREFLIGHT_PASS_FOR_PARSER_AND_BOUNDED_MCMC_MECHANICS
```

This preflight authorizes only parser and one bounded short Dynare MCMC
mechanics run. It does not authorize production posterior inference,
shock extraction, counterfactuals, QE headlines, final model claims, or
pydsge-Dynare equivalence claims.

