# Senior PI Readout: D157

Bottom line:

The official BGS-style counterfactual code path is runnable, but the counterfactual effect sizes should be reported only as author-code approximation outputs. They are not validated structural OBC counterfactual effects under the current evidence.

What was checked:

D157 reused the accepted B16 pydsge setup and the official cumulative masks. It then reran the OBC regime search at the source-default horizon and at stronger bounded horizons. It also checked whether the local Dynare assets include an accepted BGS Dynare/OccBin counterfactual comparator.

Why this matters:

A finite simulated array is not enough for a structural OBC counterfactual. The regime selector must either find an exact regime path, or we need an independent accepted comparator. If neither exists, the scientifically honest report language is approximation-only.

Current status:

- accepted BGS Dynare/OccBin counterfactual comparator found: `False`
- strongest horizon tested: `stronger_l6_k64`
- official masked rows still flagged at strongest horizon: `16`
- maximum source-vs-stronger plotted-variable delta: `99.46808934573954`
- D155 maximum forced-regime all-state delta: `645.7162202379069`

Report wording to use unless a future exact comparator succeeds:

> We can reproduce the author-code counterfactual runtime path, but the official cumulative counterfactual effect sizes remain approximation outputs rather than validated structural OBC counterfactual effects. The reason is that the pydsge regime search reports no exact regime pair at the affected dates, and the nearest-regime diagnostics are not innocuous.
