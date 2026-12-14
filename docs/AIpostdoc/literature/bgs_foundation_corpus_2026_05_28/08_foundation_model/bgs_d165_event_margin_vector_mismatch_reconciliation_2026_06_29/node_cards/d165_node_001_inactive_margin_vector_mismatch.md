# D165 Node 001: Inactive Margin-Vector Mismatch

Verdict: `D165_EVENT_BINDING_AND_NO_EXACT_CANDIDATE_ACCEPTED_WITH_NONBINDING_VECTOR_MISMATCH_NOTE`

Question:

Does the D164 full five-family margin-vector mismatch change the event-level OBC conclusion?

Finding:

- Events checked: `74`.
- Events with any margin-vector mismatch: `2`.
- Events with active-condition mismatch: `0`.
- Binding-margin mismatches: `0`.
- Events with exact candidates under independent scan: `0`.

The observed mismatch is confined to `3` family-1 entries for best pairs with `l=0`. In pydsge's selector, family 1 is checked only when `l > 1`, so these entries are inactive for the relevant best-pair decision. The pydsge preprocessing allocates the full five-family margin arrays with `np.empty` and family 1 is not filled for `l=0`, so the inactive diagnostic values are not stable scientific objects. D165 therefore preserves the failed full-vector equality fact but accepts the narrower event-level binding/no-exact-candidate statement.

Boundary:

This node does not validate the full counterfactual path or the paper's quantitative effect sizes.
