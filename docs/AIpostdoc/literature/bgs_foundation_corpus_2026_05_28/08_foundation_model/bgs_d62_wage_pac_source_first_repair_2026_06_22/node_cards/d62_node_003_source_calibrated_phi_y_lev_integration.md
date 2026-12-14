# D62 Node 003: Source-Calibrated Active `phi_y`/`LEV` Integration

Date: 2026-06-22

## Node Decision

```text
EXPAND_NOW_WITH_LIMITS
```

## Rationale

D61 repaired active `phi_y`, and D62 repaired active `LEV`, but both one-front
passes must be checked against the same source-calibrated support surface:
`zeta_w=0.7`, `lamb_cbl=2`, `pac=1`, `theta=0.95`, `rho_w=0.7`, `rho_z=0.7`,
and `rho_i=0.5`.

## Approved Variants

| variant | active rows | purpose |
| --- | --- | --- |
| `d62i_phiy_lcblsrc_zwsrc` | `phi_y` | verify D61 active-`phi_y` pass survives source `lamb_cbl` and source wage support |
| `d62i_phiy_lev_lcblsrc_zwsrc` | `phi_y`, `LEV` | test whether the two repaired fronts coexist on the same source-calibrated surface |

## Stop Rule

If either variant fails, classify the new leading row and do not claim an
integrated candidate. If both pass, D62 may name a source-calibrated partial
candidate with active `phi_y` and active `LEV`, while still blocking active
`lamb_cbl`, active `pac`, active `theta`, posterior, equivalence, and final
report gates.

## Nonclaim

No final BGS model, posterior validity, convergence, or pydsge-Dynare
equivalence is claimed.

