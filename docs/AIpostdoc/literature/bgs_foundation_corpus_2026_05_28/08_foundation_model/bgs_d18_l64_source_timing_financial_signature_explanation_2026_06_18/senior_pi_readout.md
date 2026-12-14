# Senior PI Readout: D18

Date: 2026-06-18

D18 explains why D17 pointed at L64.

The planning-leading L64-A branch has a coherent timing story: the deposit
Euler reconstruction makes the lagged deposit-rate term enter the banker SDF
with a negative sign. When shifted forward, that term complements the explicit
`rd` in `nu_n = omeg(+1)+rd`.

The L64-B branch keeps the printed positive-sign C.75 witness alive, but it
breaks that complement. In D17, that shows up as a large financial split:
`mu/abs(shock)` jumps from roughly `75` to roughly `190`, while
`n/abs(shock)` falls from roughly `13` to roughly `7`.

This strengthens L64-A as the debugging lead, but it does not certify branch
truth. The next strong move is an all-eight bounded OccBin interaction ladder
to see whether this L64 hotspot persists across the L68/EQ8 corners.
