# Senior PI Readout: D144

Date: 2026-06-29

## Bottom Line

We localized the independent-counterfactual blocker. B16-local extraction works
for the top draw, but baseline simulation fails before any counterfactual mask:
the first nonfinite state is `excess_return_b` at time index `141`, followed by
leverage and financial/flexible-price states.

The extracted initial state and residuals are finite. The residual episode just
before failure is large, especially `e_u`, `e_lk`, and `e_cbl`, so the next work
is a one-step transition/OBC financial-block stability repair around
`140 -> 141`.

## Decision

Do not run independent counterfactual masks yet. The right next goal is D145:
replay and inspect the transition from time `140` to `141` using the saved
rank-0 arrays and identify exactly which formula or branch produces the first
nonfinite financial-return/leverage values.

