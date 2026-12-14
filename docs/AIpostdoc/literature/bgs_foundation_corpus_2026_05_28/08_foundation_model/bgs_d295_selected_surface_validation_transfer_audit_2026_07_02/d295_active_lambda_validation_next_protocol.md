# D295 Active-Lambda Validation Next Protocol

Date: 2026-07-02

Verdict: `D295_SELECTED_SURFACE_VALIDATION_REMAINS_PARTIAL_RESTRICTED`

The live active-lambda paper-shadow surface currently has a four-point
pydsge--Dynare likelihood bridge, not an accepted synthetic or known-truth
validation certificate. D246 synthetic evidence does not transfer because it
belongs to a different restricted surface and D255 explicitly scopes the
accepted-equivalent standard to D246 at the 0.15-amplitude bridge lane.

The next validation object must be active-lambda same-surface evidence:

1. use the D285 active-lambda pydsge YAML, data CSV, mode file, and Dynare
   runtime `.mod`;
2. declare a synthetic DGP scale and shock-to-sigma mapping before running;
3. generate package-local active-lambda synthetic data;
4. evaluate the same synthetic likelihood in pydsge and Dynare at the truth
   and selected nearby points;
5. if posterior recovery is claimed, run a reviewed generated-data posterior
   or accepted-equivalent ladder on the active-lambda surface;
6. keep all exact-OBC, structural effect-size, and publication-grade posterior
   nonclaims separate.

The D285 bridge remains useful validation preparation. It is not a substitute
for active-lambda synthetic/known-truth validation.
