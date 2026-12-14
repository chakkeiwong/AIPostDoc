# Senior PI Readout: D154

We have a useful but conservative result.

The B16 pydsge counterfactual code path is now runnable and finite for the
tested official cumulative masks, but the official counterfactual effect sizes
are still not committee-grade evidence. D153 found 41 source-default pydsge OBC
flag events across the official masked rows. All are flag code `1`; none are the
hard `k_max reached` code `2`; and every flagged event has zero exact `(l,k)`
candidate pairs under the pydsge regime-search inequalities.

The author script ignores the flag return by binding it to `_`, so we can
reproduce the author-code behavior. But Boehl/Boehl-Strobel and OccBin-style OBC
methods treat regime-duration verification as part of the solution. Therefore,
finite flagged arrays are not enough for final structural counterfactual claims.

Recommended next step: D155 should either validate the official masked paths
with an exact-regime/comparator OBC route, or we should write the final report
with a narrow label: "author-code approximation reproduction, not validated
counterfactual replication."
