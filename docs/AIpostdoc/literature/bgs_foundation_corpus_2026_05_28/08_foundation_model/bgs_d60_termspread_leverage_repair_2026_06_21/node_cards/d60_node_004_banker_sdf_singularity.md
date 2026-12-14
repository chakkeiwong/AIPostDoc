# D60 Node 004: Banker SDF / New-Bank-Worth Singularity Diagnostic

Date: 2026-06-22

## Question

Are the remaining D60 failures primarily caused by the active estimation bridge
being attracted toward the banker SDF and new-bank-worth singularity frontier,
rather than by a single local typo or a single bad Hessian row?

The relevant source/code chain is:

```text
N_Y = (KB_Y + QB*BB_Y)/LEV
D_Y = (KB_Y + QB*BB_Y)*(1 - 1/LEV)
N_O = theta/gamma*(RK*KB_Y + RB*QB*BB_Y - R*D_Y)
N_N = N_Y - N_O
asset_growth = ((RK-R)*KB_Y + (RB-R)*QB*BB_Y + R*N_Y)/N_Y*gamma
OM = (1-theta)/(1 - betabar*theta*asset_growth)
NU_CBL = betabar*theta*rho_cbl*(MU*lamb_cbl + OM*R)/(1 - betabar*theta*rho_cbl*(1+MU))
```

## Evidence Trigger

The D60 chain diagnostic found:

| scenario | `OM_den` | `OM` | `N_N/N_Y` | interpretation |
| --- | ---: | ---: | ---: | --- |
| source calibration | about `0.03451` | about `1.45` | about `0.03409` | finite and away from singularity |
| D59F passing base | about `0.000109` | about `457` | about `0.000567` | finite/PD mode sits very near the singular frontier |
| D60 failed PAC mode | about `-0.0000109` | about `-4569` | about `0.000652` | failed mode crosses the singular frontier |

D60-N02/N03 also showed row migration: freezing the first nonfinite Hessian row
moved the bad row to another parameter instead of producing stable repair.

## Allowed Variants

| variant family | change | purpose |
| --- | --- | --- |
| active `LEV` with source banker support | restore active `LEV`, fix `mean_term_spread=0.1975` and `theta=0.95`; optionally hold `rho_z/rho_w` only if inherited from D60-N03 | test whether source banker support removes near-singularity pull |
| active `theta` with source term/leverage support | restore active `theta`, fix `mean_term_spread=0.1975` and `LEV=2.0` | test whether `theta` can move without forcing `OM_den` to the frontier |
| active `lamb_cbl` with source banker support | restore active `lamb_cbl`, fix `mean_term_spread=0.1975`, `LEV=2.0`, and `theta=0.95` | test whether CBL failure is independent or amplified by the banker-SDF frontier |
| no-runtime singularity ledger | compute `OM_den`, `N_N/N_Y`, `asset_growth`, `MU_den`, `NU_CBL_den`, and Hessian row localization for all completed modes | classify remaining blockers by mechanism |

## Forbidden

```text
source YAML/data/model edits
unbounded row-freeze cascades
posterior/MCMC
shock extraction or counterfactuals
final BGS truth claims
claiming a source-supported variant is the BGS model without final gates
```

## Stop/Continue Rule

Continue if a variant either produces a finite/PD candidate or localizes the
failure to the singularity chain. Stop expanding this node if source-supported
variants still migrate to unrelated persistence/root rows after two successive
bounded attempts; that classifies the bridge as broad covariance/surface
geometry rather than a repaired final model.
