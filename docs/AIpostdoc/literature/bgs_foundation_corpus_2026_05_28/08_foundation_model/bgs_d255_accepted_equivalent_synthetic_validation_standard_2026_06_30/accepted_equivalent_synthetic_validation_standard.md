# Accepted-Equivalent Synthetic Validation Standard For D246 Paper-Shadow

Date: 2026-06-30

## Decision

The D249-D254 evidence supports an accepted-equivalent synthetic validation
standard for the D246 paper-shadow candidate under a restricted scope.

The accepted statement is:

```text
For the package-local D246 paper-shadow candidate, at the accepted finite
0.15 shock-amplitude synthetic scale, with the fixed Dynare measurement
covariance contract, pydsge and Dynare evaluate the same synthetic likelihood
objects on zero-shock and nonzero-shock paths; the remaining local lower-sigma
profile winners are ordinary finite-sample/profile-likelihood behavior under a
bounded repeated-sample reference distribution, not evidence of a pydsge/Dynare
likelihood-object mismatch.
```

This provisionally closes the sixth committee blocker only for the restricted
D246 accepted-equivalent validation lane. It does not close the blocker for
final full-BGS or publication-grade known-truth validation.

## Required Evidence Components

1. Same-object pydsge/Dynare zero-shock synthetic parity.

   D248 shows that the apparent zero-shock discrepancy came from using a
   different measurement covariance. With the fixed Dynare measurement
   covariance contract, the absolute pydsge/Dynare likelihood residual is about
   `3.6556e-05`.

2. Same-object pydsge/Dynare nonzero synthetic parity.

   D249 accepts two nonzero synthetic paths at scale `0.15`. The worst
   pydsge/Dynare likelihood residual is about `1.6968e-05`.

3. Correct shock-scale semantics.

   D250 repairs the truth-vector comparison by using the same `0.15 *
   sigma_j` shock scale in the declared truth vector that was used in the
   generated residuals. Scale-consistent truth improves over the full-sigma
   truth by about `2123.1885` posterior units on the D249 paths.

4. Recovery/profile geometry localized.

   D251 shows that the remaining profile winners are lower `sig_i` or
   lower `sig_r`, and are likelihood-driven. D252 shows that this pattern does
   not disappear in a small longer-sample ladder. D253 shows that all nine
   audited winners are lower-sigma and likelihood-driven, with six direct
   realized-variance matches and three profile-likelihood interaction rows.

5. Reference-distribution support.

   D254 generates six additional known-truth reference samples, four with
   `372` observations and two with `744` observations. All six reference
   winners are lower-sigma and likelihood-driven. D253's mean winner gain per
   observation lies at percentile `1/6` of the D254 reference distribution, and
   D253's maximum winner gain per observation lies at percentile `4/6`. Thus
   the D251-D253 lower-sigma winners are inside the bounded repeated-sample
   reference distribution.

## Nonclaims

This standard does not claim:

1. D246 is the final BGS model.
2. Full-amplitude synthetic validation has passed.
3. Publication-grade posterior/MCMC validation has passed.
4. Exact OBC counterfactual validation has passed.
5. QE/CBL structural effect sizes have been independently validated.
6. The independent regeneration pipeline is committee-complete.
7. The published paper is wrong.
8. The current report is ready for committee submission by this result alone.

## Committee-Blocker Consequence

The sixth blocker should be relabeled from:

```text
independent pydsge/Dynare synthetic-data or known-truth validation: open
```

to:

```text
independent pydsge/Dynare synthetic-data or known-truth validation:
accepted-equivalent closed for restricted D246 0.15-amplitude synthetic code
bridge; still open for final full-BGS/publication-grade validation unless the
committee accepts the restricted D246 scope.
```

Within the restricted D246 `0.15`-amplitude accepted-equivalent lane, the
remaining committee blockers are therefore not a same-object pydsge/Dynare
synthetic-code-parity failure. For final full-BGS/publication-grade validation,
synthetic known-truth closure remains open alongside the final candidate
declaration, final-candidate posterior evidence, exact OBC or accepted
approximation, structural QE/CBL effect-size validation, and independent
regeneration.
