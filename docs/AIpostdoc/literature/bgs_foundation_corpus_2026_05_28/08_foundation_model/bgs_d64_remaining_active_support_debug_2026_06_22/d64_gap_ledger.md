# D64 Gap Ledger

Date: 2026-06-22

## Best Current Candidate Families

| family | active dimensions | fixed dimensions | status |
| --- | --- | --- | --- |
| D63 source-calibrated candidate | `phi_y`, `LEV` | `lamb_cbl`, `pac`, `theta`, `zeta_w`, `rho_i`, `rho_w`, `rho_z` | finite/PD and bounded mechanics pass |
| D64 integrated candidate | `pac`, `theta` | `phi_y`, `LEV`, `lamb_cbl`, `zeta_w`, `rho_i`, `rho_w`, `rho_z` | finite/PD and bounded mechanics pass |

## Remaining Scientific/Engineering Gaps

| gap | evidence | next justified action |
| --- | --- | --- |
| `lamb_cbl` active estimation | D64-A collapsed to lower support `~1e-6` with full nonfinite `lamb_cbl` Hessian row/column | do not run more blind `lamb_cbl`; inspect CBL observable, zero-effect limit, and possible transformed or spike-near-zero treatment |
| `pac` and `LEV` joint identification | D64-B failed through full `LEV` row; D64-E passes when `LEV` fixed | decide whether `LEV` should be fixed/source-supported, transformed, or jointly restricted before broader candidate integration |
| `theta` and `phi_y` joint identification | D64-C failed through full `phi_y` row; D64-F passes when `phi_y` fixed | inspect policy-rule/output-gap identification and whether `phi_y` should remain active in theta-active family |
| candidate family choice | D63 and D64 pass different active/fixed frontiers | final report should present both families unless a source-backed dominance criterion is added |
| pydsge-Dynare equivalence | D64 is Dynare-side only | refresh matching harness only after choosing candidate family |
| posterior validity | D64-I is mechanics-only 40 draws | needs separate posterior/convergence protocol if required |

## Exact Next Nodes

1. Write/update the senior-PI candidate-family report comparing D63 and D64.
2. If more debugging is authorized, run a source-backed `lamb_cbl` identification/measurement review before any runtime.
3. Decide whether final report should present D63 and D64 as finite candidate families or pursue joint `pac`/`LEV` and `theta`/`phi_y` support derivations.

## Nonclaims

```text
D64 did not produce final BGS truth.
D64 did not certify pydsge-Dynare equivalence.
D64 did not certify posterior convergence.
D64 did not authorize shock/counterfactual extraction.
```
