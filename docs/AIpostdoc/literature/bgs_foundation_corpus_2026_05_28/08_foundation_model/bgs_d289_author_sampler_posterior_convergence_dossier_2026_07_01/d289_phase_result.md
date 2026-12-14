# D289 Phase Result: Author Sampler Posterior/Convergence Dossier

Date: 2026-07-02

## Verdict

```text
D289_AUTHOR_SAMPLER_POSTERIOR_CONVERGENCE_BLOCKED_BY_STRUCTURE_OR_DIAGNOSTICS
```

D289 mined the captured author sampler without running new MCMC. It supports
sampler-backed posterior/convergence diagnostics with limits, but it does not
certify publication-grade posterior convergence.

## Evidence

- Captured sampler:
  `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d270_final_scientific_replication_8h_goal_2026_07_01/output/bgs_final0_sampler.h5`
- Sampler SHA256:
  `a268773968d8d9c013d88853bcbf33e850ad9ac67b640c83560a474730352ee5`
- HDF shape: chain `4500x199x54`, log probability `4500x199`,
  acceptance `199`.
- Official Appendix N description: `5000` total samples, `200` chains, last
  `500` retained samples.
- Captured last-500 retained window: `99500` draws, not `100000`.
- Mean acceptance fraction: `0.0663819095477387`; range:
  `0.03955555555555555` to `0.08555555555555555`.
- Finite chain fraction: `1.0`; finite log-probability fraction:
  `0.9999966499162479`.
- Last-500 author-style `emcee.integrated_time(c=50,tol=0)` diagnostic:
  maximum `8.298853582493113`; no parameter exceeds the `window/50`
  threshold under this convention.
- Last-500 split-chain diagnostic: all 54 parameters exceed `1.1`; all 54
  exceed `1.5`; maximum `13.219795541337811` for `pac`.
- Last-500 stricter positive-sequence autocorrelation diagnostic: maximum
  `100.51137470842389`; all 54 parameters exceed `window/50` under this
  convention.

## Claim Change

The right current claim is:

```text
Appendix N has sampler-backed convergence diagnostics with explicit limits:
the appendix-style IAT convention is supported in spirit by the captured
author sampler, but exact Appendix N sampler-structure identity and
publication-grade convergence certification remain blocked.
```

The right current claim is not:

```text
publication-grade posterior convergence has been certified
```

## Main Artifacts

- `run/d289_author_sampler_posterior_convergence_result.json`
- `run/d289_structure_reconciliation.tsv`
- `run/d289_acceptance_summary.tsv`
- `run/d289_parameter_diagnostics.tsv`
- `run/d289_window_summary.tsv`
- `run/d289_log_prob_windows.tsv`
- `run/d289_worst_diagnostics.tsv`
- `run/d289_artifact_manifest.tsv`
- `generated_figures/d289_author_sampler_convergence_diagnostics.png`
- `generated_figures/d289_author_sampler_convergence_diagnostics.pdf`

## Remaining Nonclaims

D289 does not run independent posterior estimation, does not reproduce the
published Appendix N pages pixel-for-pixel, does not close exact OBC
validation, does not select the final full-BGS surface, and does not close
Appendix I--L same-object robustness replication.
