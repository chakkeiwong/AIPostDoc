# D385 Phase Result: Existing-Chain Ridge Posterior Diagnostic

Date: 2026-07-03 HKT

Verdict:

```text
D385_EXISTING_CHAIN_RIDGE_DIAGNOSTIC_SUPPORT_WITH_LIMITS
```

D385 audits the existing D282 posterior-mechanics chains against the D384 theta/sig_i/sig_r ridge coordinate. It does not run a new sampler and it does not certify publication-grade posterior convergence.

Main diagnostics:

- ridge unit vector: `[0.4040724395561578, -0.5316742625738918, -0.7443439676034486]`
- ridge standard deviations by seed: `{'28201': 0.05533984671885026, '28202': 0.06176941903830215}`
- ridge median separation in pooled SD units: `0.03731`
- rough split R-hat for ridge coordinate: `1.009`
- high-log-probability empirical ridge-edge shares by seed: `{'28201': 0.08972972972972973, '28202': 0.13326110509209102}`
- high-log-probability D302-ridge-box shares by seed: `{'28201': 0.16, '28202': 0.21451787648970747}`

Decision checks:

- ridge movement nondegenerate: `True`
- seed medians close enough for diagnostic use: `True`
- rough split diagnostic not alarming: `True`
- no high-probability empirical edge concentration: `True`
- D282 original pass gate preserved: `True`

Interpretation: D385 supports using D282 only as a restricted posterior mechanics diagnostic. It does not overcome the D383/D384 warning that a publication-grade posterior needs a dedicated ridge-aware runtime and stronger convergence evidence.

Remaining blockers:

- D385 does not provide publication-grade posterior convergence; a dedicated bounded ridge-aware runtime is still needed for stronger posterior claims.
- OBC/effect-size validation remains blocked unless a same-object official-mask comparator or accepted approximation certificate is constructed.
- Appendix I--L same-object replication remains unresolved under current public/local artifacts.
- Final full-BGS surface authority remains blocked; the restricted active-lambda package is still the honest surface of record.

Artifacts:

- result JSON: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d385_existing_chain_ridge_posterior_diagnostic_2026_07_03/run/d385_existing_chain_ridge_diagnostic_result.json`
- chain summary: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d385_existing_chain_ridge_posterior_diagnostic_2026_07_03/run/d385_ridge_chain_summary.tsv`
- split diagnostics: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d385_existing_chain_ridge_posterior_diagnostic_2026_07_03/run/d385_ridge_split_diagnostics.tsv`
- high-log-probability diagnostics: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d385_existing_chain_ridge_posterior_diagnostic_2026_07_03/run/d385_ridge_high_logprob_boundary.tsv`
