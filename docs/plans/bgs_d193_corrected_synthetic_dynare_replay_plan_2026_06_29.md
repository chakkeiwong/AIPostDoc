# BGS D193 Corrected Synthetic Dynare Replay Plan

Date: 2026-06-29

## Objective

D193 replays the D192 corrected synthetic truth and local-best points in Dynare
to determine whether the corrected-DGP recovery gap is cross-implementation or
pydsge-only.

## Skeptical Plan Audit

Wrong-baseline risk: using the old D183/D184 samples would reintroduce the
D182 shock-sigma mapping bug. D193 must use only D192 corrected arrays and
D192 local-best displacement rows.

Proxy-metric risk: Dynare point replay is a parity/blocker-classification
diagnostic only. It cannot certify posterior validity or committee readiness.

Artifact-answer risk: D193 must preserve package-local synthetic CSVs, mode
files, Dynare mods, pydsge point rows, Dynare rows, and a verdict.

Audit verdict: pass for bounded diagnostic execution.

## Evidence Contract

Question: Does Dynare confirm the D192 corrected-DGP local-best likelihood
improvement?

Baseline or comparator:

- D192 corrected synthetic truth vector;
- D192 corrected local-best vector from the bounded pydsge local search;
- D170/D183 fixed measurement-covariance Dynare bridge.

Primary diagnostic:

- pydsge and Dynare implied likelihood at truth and local-best points for each
  D192 corrected sample.

Diagnostics that can veto:

- missing D192 corrected arrays or recovery summary;
- Dynare parser failure for corrected package-local mods;
- missing finite Dynare prior/objective extraction;
- fixed-R likelihood residual above the declared same-object tolerance.

Diagnostics that are explanatory only:

- Dynare teardown warnings after objective extraction;
- prior normalization residuals;
- seed-level likelihood gaps.

Nonclaims:

- no posterior convergence;
- no publication-grade synthetic recovery;
- no committee submission readiness;
- no final BGS truth;
- no paper-error claim.

## Execution Shape

1. Create package-local Dynare CSVs from D192 corrected arrays.
2. Create truth and local-best mode files using the D139A mode writer.
3. Patch D170/D183 Dynare replay mods to each corrected CSV and mode.
4. Run bounded parser/objective/prior diagnostics.
5. Classify cross-implementation recovery geometry versus pydsge-only artifact.

## Stop Conditions

Stop on missing D192 evidence, Dynare parser/objective extraction failure,
same-object likelihood residual failure, source/model decision boundary, or
declared budget frontier. Do not run posterior/MCMC.
