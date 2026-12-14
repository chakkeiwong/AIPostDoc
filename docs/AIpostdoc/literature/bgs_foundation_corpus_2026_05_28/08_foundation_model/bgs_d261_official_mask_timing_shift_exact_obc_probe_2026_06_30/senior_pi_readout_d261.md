# Senior PI Readout: D261

Small official-mask timing shifts slightly reduce some exact-OBC failures, mainly in the e_r mask, but no individual mask is rescued and the full official-mask set remains flagged. The timing-offset hypothesis is therefore only a narrow clue, not a repair path or validation result.

Aggregate shift-0 official-mask flagged events: `56`.
Best aggregate shifted official-mask flagged events: `54`.
Best aggregate shifted official-mask zero-exact-candidate events: `54`.
Improved individual masks: `1` of `4`.
Rescued individual masks: `0` of `4`.

If this probe does not rescue exactness, the OBC blocker is less likely to be a simple one-quarter bookkeeping offset. The next OBC lane should then be either a real timing-aware comparator or a written approximation/impossibility certificate, not another mechanical regeneration replay.
