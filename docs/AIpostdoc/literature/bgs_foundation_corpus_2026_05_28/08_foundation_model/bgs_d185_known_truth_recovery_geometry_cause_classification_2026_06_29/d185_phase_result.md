# D185 Known-Truth Recovery Geometry Cause Classification Phase Result

Date: 2026-06-29

Verdict: `model_surface_or_identification_recovery_blocker_likely`

The recovery failure is cross-implementation, likelihood-dominated, persistent per observation across the low-amplitude and longer-sample checks, and not confined to shock-standard-deviation moves. This points to a model-surface or identification geometry problem on the current B16 candidate surface, not a pydsge-only bug or a prior-only artifact.

Key evidence:
- D177: mean log-posterior gap per observation `0.196155`, mean likelihood gap per observation `0.187275`, mean absolute prior share `0.04526`.
- D178: mean log-posterior gap per observation `0.160096`, mean likelihood gap per observation `0.158431`, mean absolute prior share `0.01035`.
- D183: mean log-posterior gap per observation `0.14524`, mean likelihood gap per observation `0.137127`, mean absolute prior share `0.05584`.

Active non-shock directions: mean_Pi, phi_pi, trend
Active shock-scale directions: sig_i, sig_r, sig_z

D185 is a classifier for the independent synthetic-data blocker. It does not close publication-grade recovery, posterior validity, committee submission readiness, final BGS truth, or any paper-error claim.
