# Senior PI Readout: D17

Date: 2026-06-18

D17 finally gives us a useful branch diagnostic.

All four candidates run under the same tiny OccBin test. They all bind for the
same number of periods, so the lower-bound machinery is not the discriminating
issue here.

The branch signal is:

- EQ8-B is identical to the lead under monetary shocks, so this test says
  nothing about the capital-law ambiguity.
- L68-B changes magnitudes a little.
- L64-B changes the financial block a lot: `mu/abs(shock)` jumps from about
  `75` to about `190`, while `n/abs(shock)` falls from about `13` to about `7`.

So the next scientific move is clear: explain the L64 sign/timing branch using
source algebra and the D17 paths. We still do not have a final BGS model, but
we now know where the debugging pressure is concentrated.
