# Senior PI Readout: D10 Shock-Size Regime Sanity Ladder

Date: 2026-06-18

D10 gives a useful debug fact: after the D9 shock-interface repair, the OccBin ZLB surface behaves
coherently over a small diagnostic shock ladder.

The bound does not bind for `e_r` shocks from `0` through `-1.25`. It first binds at `-1.50`, and
it binds for three periods at `-1.75` and `-2.00`. When the bound binds, `r` is clamped at `x_bar`
up to numerical precision.

This is not yet a final model. The path magnitudes become large as the diagnostic shock grows, and
the horizon remains the short D8/D9 smoke horizon. The next real robustness check is a near-threshold
and longer-horizon pass, not policy IRF interpretation.

