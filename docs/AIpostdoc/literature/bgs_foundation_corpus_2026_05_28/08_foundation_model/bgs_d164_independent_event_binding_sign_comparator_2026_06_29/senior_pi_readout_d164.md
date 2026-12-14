# Senior PI Readout: D164

Bottom line:

The event-level exact-OBC blocker survives an independent NumPy sign comparator, but D164 itself is a mixed result because its stricter full five-family margin-vector equality check fails. For all 74 D163 binding events, the family-4 binding sign matches and an independent scan finds zero exact `(l,k)` candidates.

Result:
- Events checked: `74`.
- Max margin error vs D163: `4.809088786617118e+234`.
- All five-family margin vectors match D163: `False`.
- Events with exact candidates: `0`.
- Self-check pass: `False`.

Interpretation:

This does not prove the paper is wrong and does not validate effect sizes. It does show that the official-mask exact-OBC failure is not merely an artifact of the pydsge selector loop, while preserving the full-vector mismatch as a limitation for D165 reconciliation. A full-path comparator would need to change or independently justify the timing convention, not just rescan the same event vectors.
