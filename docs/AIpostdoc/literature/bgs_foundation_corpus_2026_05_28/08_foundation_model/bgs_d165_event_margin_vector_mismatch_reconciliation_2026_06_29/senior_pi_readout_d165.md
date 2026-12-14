# Senior PI Readout: D165

Bottom line:

D164 did not fail on the scientifically relevant event-level claim. It failed because it also required every inactive diagnostic margin to match. D165 finds that the only mismatches are `3` family-1 margins at best pairs with `l=0`; pydsge only checks family 1 when `l > 1`, and the preprocessing leaves those inactive diagnostic entries unfilled.

What survives:

- all 74 family-4 binding margins match D163 within `1e-09`;
- all 74 binding signs match;
- the independent scan finds zero exact `(l,k)` candidates for all 74 events;
- all active margins for the D163 best pairs match.

What does not survive:

The stronger claim that every stored five-family diagnostic margin is identical across D163 and D164. That claim is false and should not be used.

Implication:

The official-mask exact-OBC blocker is stronger, but still event-level only. The remaining scientific gap is full-path validation or a defensible approximation-only report boundary; this does not validate the published effect sizes.
