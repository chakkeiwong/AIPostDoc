# D62 Gap Ledger

Date: 2026-06-22

## Final-Code Gate Status

| gate item | D62 status |
| --- | --- |
| runnable package-local Dynare or pydsge/Dynare matching code | package-local Dynare variants run; best D62 candidate is `d62i_phiy_lev_lcblsrc_zwsrc` |
| finite/PD mode/covariance or justified alternative gate | partial pass: active `phi_y` and active `LEV` pass on the same source-calibrated surface; active `lamb_cbl`, active `pac`, and active `theta` remain unresolved |
| bounded mechanics diagnostic | not yet run for the D62 best candidate |
| parameter/observable/data mapping documented | source notes and manifests document D62 support choices; final mapping still pending |
| exact remaining nonclaims stated | yes |

## Remaining Blockers

| blocker | D62 evidence | next justified action |
| --- | --- | --- |
| active `lamb_cbl` | `d62w_lcbl_zwsrc` and `d62w_joint_lev_lcbl_zwsrc` fail with full `lamb_cbl` row and `lamb_cbl` at lower bound near `0.1` | decide whether final candidate fixes source `lamb_cbl=2` or create a transformed/admissible active-CBL support plan; no blind optimizer branch |
| active `pac` | `d62p_pac_active_source_stress` fails with full `pac` row and `pac` at lower bound near `0.1` | keep source-calibrated `pac=1` for planning-leading candidate unless a new PAC identification/support derivation is accepted |
| active `theta` | D60/D61 showed active theta violates banker admissibility (`N_N`/`OM_den` can turn negative); D62 kept source `theta=0.95` fixed | derive transformed/admissible theta support before any active-theta runtime |
| final code mechanics | D62 has finite/PD mode but no bounded MH/mechanics confirmation for the best candidate | create D63 final-candidate mechanics and report-assembly plan |
| pydsge-Dynare matching | D62 is Dynare-side only | keep non-certificate unless a matching harness is refreshed for the D62 candidate |

## Current Best Positive Artifact

```text
local_inputs/d62i_phiy_lev_lcblsrc_zwsrc.mod
local_inputs/d62i_phiy_lev_lcblsrc_zwsrc/Output/d62i_phiy_lev_lcblsrc_zwsrc_mode.mat
```

## Nonclaims

```text
No final BGS model has been produced.
No full active 54-parameter surface has passed.
No posterior validity or convergence is claimed.
No pydsge-Dynare equivalence is established.
No shock extraction or counterfactual readiness is established.
No QE/CBL headline claim follows from D62.
D62 is a phase close only, not overall project completion.
```

