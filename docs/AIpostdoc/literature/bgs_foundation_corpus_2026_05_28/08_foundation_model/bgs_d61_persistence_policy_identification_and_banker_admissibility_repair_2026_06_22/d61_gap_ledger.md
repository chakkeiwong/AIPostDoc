# D61 Gap Ledger

Date: 2026-06-22

## Final-Code Gate Status

| gate item | D61 status |
| --- | --- |
| runnable package-local Dynare or pydsge/Dynare matching code | package-local Dynare variants run; one active-`phi_y` source-supported candidate passes finite/PD |
| finite/PD mode/covariance or justified alternative gate | partial pass: `d61c_phiy_active_sbri_rw_rzfix` passes; `LEV`, `lamb_cbl`, and `pac` remain blocked |
| bounded mechanics diagnostic | not reached for final code because not all required fronts pass |
| parameter/observable/data mapping documented | source witnesses and node cards document current parameter support; full final mapping remains pending |
| exact remaining nonclaims stated | yes |

## Remaining Blockers

| blocker | D61 evidence | next justified action |
| --- | --- | --- |
| `LEV` | source `phi_y` -> `rho_w`; source `rho_w` -> `rho_z`; joint source `rho_w/rho_z` -> full `zeta_w` row | inspect wage Phillips/wage stickiness block and SW/BGS wage-prior evidence before any `zeta_w` runtime |
| `lamb_cbl` | same migration as `LEV`; CBL row itself not leading under D61-C | treat as coupled to wage/persistence support until wage block is resolved |
| `pac` | with source `rho_w`, `rho_i`, `rootb2`, source banker, and source `phi_y`, active `pac` collapses to lower bound and full `pac` Hessian row | inspect PAC equation, household asset-holding equations, and GK/BGS portfolio-adjustment source before any support change |
| `theta` | active theta had negative `N_N`/`OM_den` in D60; D61 derived admissibility cap but did not author transformed theta support | requires explicit admissible-parameterization or support decision before active-theta runtime |
| support/default choice | repeated source support can produce partial passes but does not justify final defaults | senior PI decision needed: source-calibrated supports vs estimated persistence/stickiness parameters for final candidate family |

## Stopped Runtime Cascade

D61 stopped after joint source `rho_z/rho_w` support moved `LEV` and `lamb_cbl`
to `zeta_w`. Further fixing `zeta_w` would be a new wage-block support decision,
not an automatic debugging continuation.

## Current Best Positive Artifact

```text
local_inputs/d61c_phiy_active_sbri_rw_rzfix.mod
local_inputs/d61c_phiy_active_sbri_rw_rzfix/Output/d61c_phiy_active_sbri_rw_rzfix_mode.mat
```

This artifact is useful because it proves the source-supported active-`phi_y`
front can pass finite/PD. It is not final BGS code because LEV, CBL, PAC, and
active theta remain unresolved.
