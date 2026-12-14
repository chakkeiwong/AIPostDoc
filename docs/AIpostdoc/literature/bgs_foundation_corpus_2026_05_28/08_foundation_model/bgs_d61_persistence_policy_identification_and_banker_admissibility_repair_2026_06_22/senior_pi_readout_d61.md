# Senior PI Readout: D61

Date: 2026-06-22

D61 made real progress but did not finish the BGS model.

The important positive result is that the active policy-output coefficient
`phi_y` is no longer blocked. When I used source support for the banker block
and source support for `rho_i`, `rho_w`, and `rho_z`, the variant
`d61c_phiy_active_sbri_rw_rzfix` passed the Dynare finite/PD covariance gate.

The remaining hard blockers are now clearer:

| blocker | current diagnosis |
| --- | --- |
| `LEV` | source `phi_y` and source persistence support do not repair it; it migrates to a wage-stickiness boundary, full `zeta_w` row |
| `lamb_cbl` | same pattern as `LEV`; it is not currently an independent CBL row blocker |
| `pac` | with source support it collapses to the lower bound and gives a full `pac` row |
| active `theta` | D60 showed negative new-bank net worth and negative banker SDF denominator when active; D61 did not authorize a transformed/admissible theta support |

So the next decision is not “run one more optimizer.” The next decision is
whether to authorize a wage-block support investigation for `zeta_w` and a
separate PAC support/derivation investigation. Those need source inspection
before runtime.

Nonclaim: this is a D61 phase close only. It is not final BGS code, not a final
report, not posterior evidence, and not pydsge-Dynare equivalence.
