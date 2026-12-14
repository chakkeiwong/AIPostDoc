# D167 Node 001: Q-Vector Timing

Verdict: `D167_Q_VECTOR_TIMING_SOURCE_AUDIT_PASS`

Question:

Does D163 export the same event vector that pydsge's OBC selector uses?

Finding:

- Events checked: `74`.
- Q reconstructions matching: `74`.
- Runtime `(l,k,flag)` tuples matching: `74`.
- Family-4 binding margins matching: `74`.

Boundary:

This passes the source-timing audit for the event-level comparator. It still does not validate the full official-mask counterfactual path or the paper's quantitative effect sizes.
