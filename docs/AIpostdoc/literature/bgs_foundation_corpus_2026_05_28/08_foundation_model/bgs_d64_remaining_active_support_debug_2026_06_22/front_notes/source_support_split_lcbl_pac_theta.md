# D64 Source Support Split: `lamb_cbl`, `pac`, `theta`

Date: 2026-06-22

## Source Evidence

The BGS YAML contains calibration assignments:

```text
theta = 0.95
lamb_cbl = 2
pac = 1
```

and also prior rows:

```text
pac     : [gamma,2.0,4.0]
theta   : [beta,0.95,0.05]
lamb_cbl: [gamma,3.0,3.0]
```

The BGS paper states that `theta` has a beta prior with mean `0.95`, chosen to
represent a five-year expected banker horizon, but says the data favor a
relatively small value. The same discussion says the `lambda_CBL` prior is wide
and agnostic, and that `lambda_CBL=0` makes liquidity injections ineffective.
The extracted Table 2 reports:

```text
theta posterior mean 0.823, 5 percent 0.751, 95 percent 0.898
lambda_cbl posterior mean 0.149, 5 percent 0.000, 95 percent 0.313
portfolio adjustment cost kappa posterior mean 0.572, 5 percent 0.027
```

The YAML model equations use:

```text
pac*KH*kh = (RK/R)*(rk(+1)-rd)
pac*BH*bh = (RB/R)*(rb(+1)-rd)
NU_CBL = betabar*theta*rho_cbl*(MU*lamb_cbl+OM*R)/(1-betabar*theta*rho_cbl*(1+MU))
OM = (1-theta)/(1-betabar*theta*asset_growth)
```

D61 found the source calibration `theta=0.95` admissible, with
`theta_admissible_cap ~= 0.9835` and `OM_den ~= 0.0345`, while an active
`theta` attempt crossed a smaller support cap and produced negative banker
objects.

## Debug Implications

- `lamb_cbl`: an active estimate near zero is source-consistent. A Dynare lower
  bound of `0.1` can artificially turn a plausible posterior lower-tail region
  into a boundary/Hessian failure. A package-local lower-support probe is
  admissible.
- `pac`: the paper reports a low posterior object and the YAML initializes the
  calibration at `1`. A package-local support probe below `0.1` is admissible,
  but any posterior claim remains forbidden.
- `theta`: active runtime is not admissible without respecting the banker
  support cap. A direct active-theta rerun without transformed support is
  forbidden.
- If a one-front support probe fails only by migrating the full Hessian row to
  a different dimension that already passed in D63, a package-local isolation
  probe may fix that different dimension at its D63 finite/PD mode value. This
  is diagnostic isolation only, not a final estimation policy.

## Nonclaims

This note does not certify final BGS truth, posterior validity, convergence,
pydsge-Dynare equivalence, or shock/counterfactual readiness.
