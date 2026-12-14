# CBL Unit Ledger

Date: 2026-06-13

## Purpose

Classify every liquidity-`cbl` occurrence carried by the first draft. This ledger does not solve
the level/GDP-ratio/parser-scaling convention.

## Token Ledger

| token/context | row | draft occurrence | current classification | reason | unresolved diagnostic |
| --- | --- | --- | --- | --- | --- |
| `cbl` liquidity variable in bank incentive row | `NRP-011` | `+(lamb_cbl+NU_CBL)*cbl` | `parser-scaled token with level/GDP-ratio ambiguity` | source role is liquidity support, but executable units remain unresolved | CBL level/GDP-ratio/parser-scaling diagnostic before runtime |
| `cbl(-1)` liquidity variable in old-bank net worth row | `NRP-016` | `(R-RCBL)/Y*cbl(-1)` | `level token scaled by Y in source-static draft` | YAML includes `/Y`; level versus GDP-ratio convention still needs executable check | CBL scaling diagnostic before residual/runtime |
| `cbl` liquidity shock process state | `NRP-024` | `cbl = rho_cbl*cbl(-1)+e_cbl` | `parser-scaled state token` | process is copied from YAML; no measurement unit certified | CBL state-unit diagnostic before runtime |
| `cbl` aggregate QE identity term | `NRP-025` | `qe_all = eps_qe_b_GDP + eps_qe_k_GDP + cbl` | `measurement-facing token with GDP-ratio ambiguity` | QE components are GDP-scaled; CBL unit must be checked before empirical use | QE/CBL measurement contract |
| `cbl` observable witness | `NRP-029` | comment `CBL = 0 + cbl` | `measurement-facing comment only` | no data, likelihood, posterior, or empirical claim | observable/data contract |
| `lamb_cbl` | parameter rows and `NRP-011` | liquidity-divertibility parameter | `parameter, not liquidity quantity` | not a CBL unit by itself | parameter-source review later |
| `rho_cbl` | parameter rows and `NRP-024` | CBL persistence parameter | `parameter, not liquidity quantity` | not a CBL unit by itself | parameter-source review later |
| `sig_cbl` | parameter rows | CBL shock scale parameter | `parameter, not liquidity quantity` | not a CBL unit by itself | shock-scale review later |
| `e_cbl` | `varexo`; `NRP-024` | CBL innovation | `shock innovation, not liquidity stock` | shock scale is not empirical evidence | shock-scale review later |
| `RCBL` | derived calibration and `NRP-016` | real rate on CBL | `rate parameter, not liquidity quantity` | no unit certification for CBL stock | rate/calibration review later |

## Ledger Verdict

```text
CBL_UNIT_LEDGER_CREATED
CBL_EXECUTABLE_CONVENTION_FLAG_RETAINS_BLOCKING_FORCE
NO_EXECUTABLE_CBL_SCALING_CLAIM
```
