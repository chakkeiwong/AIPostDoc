# Senior PI Readout: D167

Bottom line:

The event-level OBC comparator is inspecting the same timing object that pydsge sends to the lower-bound selector. D163's exported `q` vector equals the pre-transition state tail plus the current masked shock, and replaying pydsge on the exported pre-state and shock reproduces all 74 runtime `(l,k,flag)` tuples.

What this strengthens:

The D164--D165 zero-exact-candidate result is not based on a shifted or ad hoc event vector. It uses the source-timing vector that pydsge itself uses for the OBC selector.

What it does not prove:

It still does not validate official effect sizes or provide a full-path Dynare/OccBin counterfactual comparator.
