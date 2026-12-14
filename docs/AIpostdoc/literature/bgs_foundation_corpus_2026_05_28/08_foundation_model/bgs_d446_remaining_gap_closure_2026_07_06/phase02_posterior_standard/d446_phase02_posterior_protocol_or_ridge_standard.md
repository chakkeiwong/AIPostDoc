# D446 Phase 02 Posterior Protocol Or Ridge Standard

Date: 2026-07-06 HKT

## Verdict

```text
D446_PHASE02_RIDGE_AWARE_POSTERIOR_FUNCTIONAL_STANDARD_ACCEPTED_WITH_PUBLICATION_GRADE_CONVERGENCE_TRUE_BLOCKED
```

## Standard Adopted For The Committee Report

For the restricted active-lambda paper-shadow surface, D446 adopts a
ridge-aware posterior-functional standard:

1. Bounded chains may support finite-movement, local posterior-region, and
   parameter-functional diagnostics.
2. Any result sensitive to the theta/shock-variance ridge must be labeled as
   ridge-conditioned or candidate-surface evidence.
3. Posterior summaries may be reported only together with the convergence
   limits and ridge diagnostics.
4. Publication-grade posterior convergence is not claimed unless separated
   chains collapse, split-chain diagnostics pass, and the ridge is either
   mathematically resolved or accepted as a reduced functional target with a
   predeclared invariant.

## Mathematical Reason For This Standard

The posterior target can be written schematically as

```text
p(theta, sigma_i, sigma_r, other parameters | data)
  proportional to likelihood(data | theta, sigma_i, sigma_r, other parameters)
  times prior(theta, sigma_i, sigma_r, other parameters).
```

D383-D386 show that a direction increasing theta while decreasing relevant
shock variances can preserve comparable posterior density over the bounded
diagnostic region. In that case, ordinary scalar summaries of the full
parameter vector can fail to mix even when local likelihood evaluations and
some model-implied functionals are finite and useful. A long sampler would not
by itself prove convergence; it could simply spend more time exploring or
failing to cross an identified ridge.

The ridge-aware standard therefore separates three objects:

1. implementation mechanics: whether the restricted surface can be evaluated
   consistently;
2. local posterior diagnostics: whether chains move and produce finite
   likelihood/posterior values in the declared surface;
3. publication-grade posterior convergence: whether the full target has been
   sampled well enough for final posterior claims.

Only the first two are supported under current D446 evidence.

## Required Future Upgrade To Publication Grade

Publication-grade posterior convergence would require all of the following on
the selected surface:

1. a source-authoritative or explicitly selected final surface, not an
   unresolved full active-CBL/full-54 candidate;
2. predeclared ridge coordinates and invariant functionals;
3. multiple long chains from separated ridge locations;
4. acceptable split-chain diagnostics for the full target or a justified
   reduced functional target;
5. effective sample size or integrated autocorrelation diagnostics that pass
   under both author-style and stricter diagnostics, or a reviewed reason why
   one diagnostic is inapplicable;
6. an explicit report statement of what is and is not posterior-certified.

## D446 Use Rule

D446 may use posterior evidence only as:

```text
bounded active-lambda posterior diagnostic evidence with a live ridge/weak-identification blocker
```

It must not describe the posterior lane as:

```text
publication-grade posterior convergence
```

or:

```text
final full-BGS posterior validation
```
