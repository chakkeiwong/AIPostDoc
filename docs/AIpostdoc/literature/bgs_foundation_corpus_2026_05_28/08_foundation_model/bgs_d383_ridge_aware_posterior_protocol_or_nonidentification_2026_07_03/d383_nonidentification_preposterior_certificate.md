# D383 Preposterior Nonidentification Certificate

Date: 2026-07-03 HKT

Verdict:

```text
D383_NONIDENTIFICATION_CERTIFICATE_REQUIRED_BEFORE_POSTERIOR_RUNTIME
```

The restricted active-lambda surface is mechanically matched across pydsge and
Dynare on the declared generated-data likelihood object: D296 reports worst
likelihood residual `3.8259173607002595e-11`. That prevents a
simple implementation-mismatch explanation for the recovery failure.

The posterior-validation blocker is the theta/sig_i/sig_r ridge. In the source
model, theta controls banker continuation and old-bank net-worth amplification;
sig_i and sig_r are the investment- and monetary-policy-shock standard
deviations. The empirical ridge direction raises theta and lowers shock scales.
This is economically coherent: stronger endogenous propagation can partially
substitute for larger primitive shocks in finite samples.

The ridge is not harmless. D298 finds material one-dimensional profile winners
in `8/8` accepted synthetic paths.
D299 classifies `7/8` paths as combined
theta/sigma ridges, with mean two-dimensional likelihood gap
`13.7401` and mean increment over the
one-dimensional winner `7.83418`. D301 shows
holdout transfer in `3/4` paths.

The ridge is also not enough to revise the surface by itself. D302 actual-data
alignment is only `2/4` anchors. Therefore a
new posterior run would be premature unless it is explicitly ridge-aware and
bounded. It must not be marketed as publication-grade convergence.

Required before any posterior runtime:

1. a ridge-aware posterior protocol that conditions on or reparameterizes the
   theta/shock-scale direction;
2. profile-conditional diagnostics showing whether chains explore the ridge or
   collapse to arbitrary points;
3. convergence diagnostics that are vetoes, not just explanatory metrics;
4. a nonclaim that even a bounded pass is not full-BGS posterior replication.
