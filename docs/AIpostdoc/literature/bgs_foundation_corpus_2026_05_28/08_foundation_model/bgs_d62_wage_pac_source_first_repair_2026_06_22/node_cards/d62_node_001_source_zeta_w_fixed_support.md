# D62 Node 001: Source `zeta_w` Wage-Stickiness Support

Date: 2026-06-22

## Node Decision

```text
EXPAND_NOW
```

## Rationale

D61 `LEV` and `lamb_cbl` variants failed through full `zeta_w` Hessian rows
after source `rho_w/rho_z` support. The BGS source calibration sets
`zeta_w=0.7`, while the estimation prior centers `zeta_w` at `0.5`; the failing
D61 modes push `zeta_w` close to `0.953`. Since `zeta_w` enters the SW-inherited
wage Phillips slope, this is a legitimate source/predecessor-supported
diagnostic.

## Approved Package-Local Variants

| variant | base | active rows | fixed source rows |
| --- | --- | --- | --- |
| `d62w_lev_zwsrc` | `d61c_lev_sb_phiy_rw_rzfix` | `LEV` | `zeta_w=0.7`, `rho_w=0.7`, `rho_z=0.7`, `phi_y=0.125`, `theta=0.95`, `pac=1` |
| `d62w_lcbl_zwsrc` | `d61c_lcbl_sb_phiy_rw_rzfix` | `lamb_cbl` | same source wage/persistence support |
| `d62w_joint_lev_lcbl_zwsrc` | `d61c_lcbl_sb_phiy_rw_rzfix` | `LEV`, `lamb_cbl` | same source wage/persistence support |
| `d62w_lev_lcblsrc_zwsrc` | `d61c_lev_sb_phiy_rw_rzfix` | `LEV` | same source wage/persistence support plus source `lamb_cbl=2` |

## Stop Rule

If the one-at-a-time variants fail through a new full row, inspect that row
before adding another fixed parameter. If both one-at-a-time variants pass but
the joint variant fails, classify the joint interaction rather than declaring
overall success.

If `d62w_lev_zwsrc` passes but still inherits low-fixed `lamb_cbl`, run
`d62w_lev_lcblsrc_zwsrc` before treating the active-`LEV` result as a
source-calibrated candidate-family result.

## Nonclaim

This node does not prove `zeta_w=0.7` is the empirical estimate. It only tests a
source-calibrated support restriction.
