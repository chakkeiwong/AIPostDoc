# D386 Phase Result: Ridge-Spread Bounded Posterior Runtime

Date: 2026-07-03 HKT

Verdict:

```text
D386_RIDGE_SPREAD_RUNTIME_SUPPORTS_LIVE_RIDGE_BLOCKER
```

D386 ran bounded active-lambda chains from separated locations along the D384 theta/sig_i/sig_r ridge. It is a diagnostic runtime only; it does not certify publication-grade posterior convergence.

Main diagnostics:

- successful chains: `3`
- start labels: `['ridge_negative', 'ridge_zero', 'ridge_positive']`
- final ridge median separation in pooled SD units: `8.282621577383495`
- rough split R-hat for ridge coordinate: `3.8152699210792784`
- top log-posterior spread: `4.832488863489289`
- max high-log-probability ridge-edge share: `0.0`

Decision checks:

- finite moving chains: `True`
- acceptance ok: `True`
- rough split R-hat ok: `False`
- high-probability edge ok: `True`
- ridge-separated starts collapsed enough: `False`
- comparable top posterior values: `True`

Remaining blockers:

- D386 is bounded posterior-mechanics evidence only; it is not publication-grade posterior convergence.
- OBC/effect-size validation remains blocked unless a same-object official-mask comparator or accepted approximation certificate is constructed.
- Appendix I--L same-object replication remains unresolved under current public/local artifacts.
- Final committee report/PDF must be rebuilt and audited after integrating D386 and remaining blocker statements.
- Final full-BGS surface authority remains blocked; restricted active-lambda is still the honest surface of record unless stronger gates pass.

Artifacts:

- result JSON: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d386_ridge_spread_bounded_posterior_runtime_2026_07_03/run/d386_ridge_spread_bounded_runtime_result.json`
- chain summary: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d386_ridge_spread_bounded_posterior_runtime_2026_07_03/run/d386_ridge_chain_summary.tsv`
- split diagnostics: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d386_ridge_spread_bounded_posterior_runtime_2026_07_03/run/d386_ridge_split_diagnostics.tsv`
- live progress: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d386_ridge_spread_bounded_posterior_runtime_2026_07_03/d386_live_progress.md`
