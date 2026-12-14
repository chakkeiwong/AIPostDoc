# DYN-SG300-046: Iter07-b Source-Trace Required Symbols V2

Date: 2026-05-19
Operation id: `OP-046`
Selected node: `CH-DYN-SOURCE-VALUE-TRACE-EMISSION-01`
Primary node: `DYN-SG300-ITER07B`
Target chapter: Dynare diagnostic portfolio
Review target: `mod_candidate_promotion`

## Research Question

Which source-calibrated symbols must be traced before iter07-b can move beyond documented
diagnostic status?

## Required Symbols

| Family | Symbols |
| --- | --- |
| growth/discount/rates | `gamma`, `betabar`, `R`, `RB`, `RK`, `QB`, `RCBL` |
| banking steady objects | `N_Y`, `D_Y`, `N_N`, `omega`, `OM`, `LAMB_K`, `MU`, `NU_N`, `NU_B`, `NU_K`, `NU_CBL` |
| household/real scales | `KH`, `BH`, `K`, `B`, `C_Y`, `I_Y`, `kappa`, `kappa_w`, `k_1` |
| OBC/QE objects | `x_bar`, `phi_qeb`, `phi_qek`, `rho_qe_*` |
| data badge objects | observable rows, helper roles, solved-state mapping |

## Claim Delta

The Dynare source-trace child is now a concrete symbol-trace requirement, not a generic steady-vector
blocker.
