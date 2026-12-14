# D383 Phase Result: Ridge-Aware Posterior Protocol Decision

Date: 2026-07-03 HKT

Verdict:

```text
D383_NONIDENTIFICATION_CERTIFICATE_REQUIRED_BEFORE_POSTERIOR_RUNTIME
```

D383 inspected the theta/sig_i/sig_r ridge before any posterior runtime. The
ridge is source-coherent and likelihood-supported enough that unbounded MCMC
would be premature: it would likely sample or stick along an unresolved
identification direction rather than certify the restricted surface.

Board movement: the posterior/synthetic blocker is now sharper. The issue is
not pydsge-Dynare likelihood mismatch, because D296 parity passes. The issue is
not harmless finite-sample noise, because D298/D299/D301 show a coherent ridge
with holdout transfer. The issue is also not enough by itself to revise the
surface, because D302 aligns only `2/4`
actual-data anchors.

Next justified action: write a ridge-aware posterior protocol only if it starts
with pre-sampler ridge gates. Otherwise carry the D383 nonidentification
certificate into the committee report as the reason publication-grade posterior
validation remains blocked.

Nonclaims: no publication-grade posterior convergence, no clean known-DGP
recovery, no final surface authority, and no full BGS completion.
