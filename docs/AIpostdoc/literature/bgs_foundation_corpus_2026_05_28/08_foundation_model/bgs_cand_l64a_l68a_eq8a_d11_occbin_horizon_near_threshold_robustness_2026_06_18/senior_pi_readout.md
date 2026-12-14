# Senior PI Readout: D11 Horizon And Near-Threshold Robustness

Date: 2026-06-18

D11 sharpened the D10 result and made it more stable.

The diagnostic ZLB threshold is not just a short-horizon artifact. Across horizons/check-ahead
values 8, 16, and 32, the result is the same: shocks through `e_r=-1.40` do not bind, while
`e_r=-1.45` and `e_r=-1.50` bind for one period. When binding occurs, the constrained rate is
clamped at `x_bar` up to numerical precision.

This tells us the OccBin adapter itself is behaving coherently for the ZLB surface. It still does
not tell us that the full BGS dynamics are economically plausible. The next useful debug block is a
dynamic path and observable/helper guard audit.

