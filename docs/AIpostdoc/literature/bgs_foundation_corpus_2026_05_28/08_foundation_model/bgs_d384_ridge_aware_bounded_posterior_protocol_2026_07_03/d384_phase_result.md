# D384 Phase Result: Ridge-Aware Bounded Posterior Protocol

Date: 2026-07-03 HKT

Verdict:

```text
D384_RIDGE_AWARE_BOUNDED_POSTERIOR_PROTOCOL_READY_WITH_NONCLAIMS
```

D384 converts the D383 nonidentification warning into an executable protocol.
The ridge coordinate is theta up, sig_i down, sig_r down, with unit vector
`(0.4041, -0.5317, -0.7443)`.

Future posterior runtime is not started here. It is only allowed as a bounded
ridge-aware diagnostic that reports mixing and posterior behavior along this
coordinate. Ordinary MCMC without ridge-coordinate diagnostics remains
scientifically uninformative for the committee claim.

Remaining blockers after D384: OBC/effect-size validation, actual posterior
runtime under the new protocol, Appendix I--L same-object replication, and
final full-BGS surface authority.
