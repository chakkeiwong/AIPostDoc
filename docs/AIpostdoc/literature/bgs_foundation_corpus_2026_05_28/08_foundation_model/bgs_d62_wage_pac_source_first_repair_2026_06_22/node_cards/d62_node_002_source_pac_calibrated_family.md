# D62 Node 002: Source-Calibrated PAC Candidate Family

Date: 2026-06-22

## Node Decision

```text
EXPAND_NOW_WITH_LIMITS
```

## Rationale

BGS YAML says `pac=1` is calibrated by GK. The GK2013 foundation notes derive
household direct-holding demands with convex transaction costs and map those
rows to BGS direct household holdings. D61 showed active `pac` collapses to the
lower bound under source support. Therefore the planning-leading candidate
family should keep PAC fixed at its source calibration while final code is
debugged.

## Approved Package-Local Variant

| variant | base | active rows | fixed source rows |
| --- | --- | --- | --- |
| `d62p_pac_active_source_stress` | `d61b_pac_sb_rirb2_phiy_rwfix` | `pac` | `zeta_w=0.7`, `rho_z=0.7`, `rho_w=0.7`, `rho_i=0.5`, `rootb2=0.55`, `LEV=2`, `theta=0.95`, `lamb_cbl=2`, `phi_y=0.125` |

## Scope Limit

This active-PAC variant is a stress test only. It is not the planning-leading
candidate unless it passes and its estimate is interpretable. The
planning-leading PAC treatment remains source-calibrated `pac=1`.

## Nonclaim

No estimated PAC posterior or final household-arbitrage estimate is claimed.

