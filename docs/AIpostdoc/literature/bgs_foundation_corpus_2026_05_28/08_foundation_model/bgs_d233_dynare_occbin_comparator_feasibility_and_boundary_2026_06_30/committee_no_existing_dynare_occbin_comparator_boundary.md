# Committee Boundary: Existing Dynare/OccBin Work Is Not Yet An Official-Mask Comparator

Verdict: `D233_NO_EXISTING_TIMING_AWARE_COMPARATOR_BOUNDARY_RECORDED`

The existing Dynare/OccBin work should be described as useful method evidence,
not as structural validation of the official BGS cumulative-mask
counterfactuals.

D8 and D9 matter because they show that the Dynare OccBin adapter can be made
to run and can bind when it is given a deliberately large monetary-policy
shock. D21 matters because the BGS-specific lambda-k, QE-bond, QE-capital, and
CBL shock channels can be exercised in Dynare/OccBin copies and extracted
successfully. But these diagnostics do not replay the official cumulative
policy masks. D21 is especially important for the boundary: all of its
mechanism shocks are nonbinding, so it is not an exact lower-bound
counterfactual comparator.

The official-mask evidence points in the other direction. D174 reports that
164/164 full-path flag events have zero exact candidate in D157.
For official masks specifically, D174 reports that
145/145 official-mask flag events have zero exact candidate in D157.
D199 then mechanically regenerates the official quantity paths, but
16 of 16 official mask rows carry
OBC flags. D229 records that the available materiality rows have no accepted
approximation-error bound for the headline effects.

Therefore the committee report should not say that Dynare has validated the
official QE/CBL counterfactual effects. The accurate statement is narrower:
we have a runnable Dynare/OccBin diagnostic adapter and a separate pydsge
official-mask regeneration pipeline, but we do not yet have a timing-aware
Dynare/OccBin comparator that accepts the official regime path or bounds the
fallback approximation error. Closing this blocker requires either that exact
comparator or a reviewed approximation-error standard tied directly to the
headline dates and quantities.
