# D288 Phase Result: Full-Draw Figure 4--5 Sampler Evidence

Date: 2026-07-01

## Verdict

```text
D288_FULL_DRAW_FIGURE45_SAMPLER_EVIDENCE_PASS
```

D288 reran the author-style Figure 4--5 impulse-response diagnostics using
the captured D270 author sampler at the draw counts stated in the official RES
main-paper captions.

## Evidence

- Figure 4 target: 2,000 prior draws and 2,000 posterior draws.
- Figure 4 result: generated, with arrays `2000x40x85` and finite fractions
  equal to `1.0` for both prior and posterior IRFs.
- Figure 5 target: 2,000 posterior draws.
- Figure 5 result: generated, with posterior array `2000x30x85` and finite
  fraction equal to `1.0`.
- Captured sampler:
  `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d270_final_scientific_replication_8h_goal_2026_07_01/output/bgs_final0_sampler.h5`
- Sampler SHA256:
  `a268773968d8d9c013d88853bcbf33e850ad9ac67b640c83560a474730352ee5`
- Run time: `3942.448` seconds.
- Run manifest and hashes:
  `run/d288_artifact_manifest.tsv`

The full Figure 4 prior block also reported:

```text
Sampling done. 33.55% of the prior is either indetermined or explosive.
```

This is useful evidence about the breadth of the published prior-draw route.
It does not veto D288 because the generated finite IRF arrays used in the
figure artifacts pass the stated finite-array criterion.

## Main Artifacts

- `run/d288_full_draw_figure45_result.json`
- `run/d288_figure45_full_draw_status.tsv`
- `run/figure4_full_draw_prior_irfs_checkpoint.npz`
- `run/figure4_full_draw_sampler_irf_arrays.npz`
- `run/figure5_full_draw_sampler_irf_arrays.npz`
- `generated_figures/figure4_full_draw_sampler_irfs_prior_qek.pdf`
- `generated_figures/figure4_full_draw_sampler_irfs_prior_qek.png`
- `generated_figures/figure5_full_draw_sampler_sigma_c_irf.pdf`
- `generated_figures/figure5_full_draw_sampler_sigma_c_irf.png`

## Claim Change

D288 closes the specific draw-count gap that remained after D270 for
main-paper Figures 4 and 5. The correct current claim is now:

```text
full published-draw-count author-style sampler evidence for Figures 4--5
```

The correct current claim is not:

```text
final published-figure identity
```

## Remaining Nonclaims

D288 does not establish pixel identity with the journal figures,
coordinate-level overlay identity, independent Dynare IRF validation, exact
OBC validation, publication-grade posterior convergence, Appendix I--L
same-object replication, or final BGS truth.
