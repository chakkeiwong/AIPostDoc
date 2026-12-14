# D164 Next Full-Path Comparator Gate

D164 verdict: `D164_INDEPENDENT_EVENT_BINDING_SIGN_COMPARATOR_FAILED_OR_MIXED`

Event-level result:
- Events checked: `74`.
- Events with exact candidates: `0`.
- Binding signs reproduced within tolerance: `True`.
- Full five-family diagnostic margin vectors reproduced within tolerance: `False`.

Implication:

The official-mask event-level blocker is not an artifact of pydsge's compiled regime-selector loop for these events: a plain NumPy scan over the exported `q` vectors and OBC matrices also finds no exact candidate. The full diagnostic margin-vector equality check is intentionally stricter than the event-level sign contract and remains false until reconciled by D165.

Nonclaim:

This still does not validate or refute the paper's counterfactual effect sizes. It only makes the exact-OBC blocker stronger at the event level.
