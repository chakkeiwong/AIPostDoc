# Parameter Finiteness Precheck

Date: 2026-06-13

## Scope

This precheck evaluates the 124 parsed `param_init` statements from Dynare's parse JSON in their
existing order using a local arithmetic evaluator. It is a pre-runtime hygiene check only.

It does not run Dynare, Octave, residuals, steady state, solver, simulation, estimation, likelihood,
posterior, MCMC/HMC, or empirical code.

## Result

```text
PARAMETER_ASSIGNMENT_FINITE_PRECHECK_PASS_WITH_LIMITS
```

| item | result |
| --- | ---: |
| parsed assignment statements | 124 |
| finite evaluated assignments | 124 |
| nonfinite assignments | 0 |
| evaluation-order failures | 0 |

## Selected Values

| parameter | evaluated value |
| --- | ---: |
| `gamma` | 1.004123 |
| `beta` | 0.9975062344139651 |
| `PI` | 1.005475 |
| `betabar` | 0.9913687987616909 |
| `R` | 1.00870634747542 |
| `RB` | 1.0106813474754202 |
| `RK` | 1.01642034747542 |
| `MPK` | 0.041420347475420116 |
| `K_Y` | 4.5895317539962734 |
| `I_Y` | 0.13366093327163397 |
| `C_Y` | 0.6863390667283661 |
| `QB` | 1.1210338967034474 |
| `N_Y` | 1.5890702938002268 |
| `N_N` | 0.05416451839119185 |
| `omega` | 0.017113100318064414 |
| `OM` | 1.4488467655213344 |
| `LAMB_K` | 0.9243600413738225 |
| `lamb_b` | 0.2366620536314954 |
| `MU` | 0.012132026219126124 |
| `NU_CBL` | 1.3367324072529754 |
| `Y` | 0.22837800918817242 |
| `K` | 1.04814812508357 |
| `B` | 0.7198474849611195 |
| `KB` | 0.524074062541785 |
| `BB` | 0.17996187124027987 |
| `BH` | 0.5398856137208395 |
| `KH` | 0.524074062541785 |

## Denominator Watchlist

| expression | evaluated value | status |
| --- | ---: | --- |
| `1-psi` | 0.19999999999999996 | nonzero |
| `1+h/gamma` | 1.6971257505305624 | nonzero |
| `1-h/gamma` | 0.30287424946943764 | nonzero |
| `1+betabar*gamma` | 1.9954562123189854 | nonzero |
| `1+betabar*gamma*i_p` | 1.3981824849275943 | nonzero |
| `LAMB_K-NU_K` | 0.9132801032161975 | nonzero |
| `RK-R` | 0.007713999999999999 | nonzero but small |
| `RB-R` | 0.00197500000000006 | nonzero but small |
| `1-betabar*theta*asset_growth` | 0.0345102057649338 | nonzero but small |
| `1-betabar*theta*rho_cbl*(1+MU)` | 0.5233868472649816 | nonzero |
| `1-phi_qeb` | 1 | nonzero |
| `1-phi_qek` | 1 | nonzero |
| `1-rho` | 0.19999999999999996 | nonzero |

## Interpretation

The parameter assignment layer is not an immediate mechanical blocker for a first runtime gate.
The small denominators in financial-spread and banker-continuation expressions should be preserved
as explanatory diagnostics if a later residual/runtime attempt is numerically fragile.

## Non-Claims

This precheck does not certify:

```text
correct calibration
source-truth of the YAML witness
steady state
residual validity
dynamic stability
branch truth
BGS correctness
runtime readiness
```
