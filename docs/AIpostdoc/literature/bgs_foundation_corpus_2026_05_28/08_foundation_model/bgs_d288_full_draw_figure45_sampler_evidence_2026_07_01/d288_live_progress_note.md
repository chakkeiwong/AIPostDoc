# D288 Live Progress Note

Date: 2026-07-01

Purpose: preserve the live state of the D288 full published-draw Figure 4--5
sampler evidence run while the long process is still executing.

## Current State

Superseded by `d288_phase_result.md`. The D288 full run completed with:

```text
D288_FULL_DRAW_FIGURE45_SAMPLER_EVIDENCE_PASS
```

The D288 full run was launched with the runner defaults:

- Figure 4 prior draws: 2,000.
- Figure 4 posterior draws: 2,000.
- Figure 5 posterior draws: 2,000.

The old `d288_full_draw_figure45_result.json`,
`d288_figure45_full_draw_status.tsv`, and small Figure 4--5 arrays currently
record the earlier 2-draw smoke test until the full run reaches the end of the
script and overwrites them.

## Confirmed Live Evidence

The full Figure 4 prior block has completed and written:

`run/figure4_full_draw_prior_irfs_checkpoint.npz`

Observed file size at the live check:

`49,460,726` bytes.

The console reported during the full prior block:

`Sampling done. 33.55% of the prior is either indetermined or explosive.`

This is useful scientific evidence about the published prior-draw Figure 4
route. It should be preserved in the D288 result interpretation.

## Completion

The final result files were refreshed with the 2,000/2,000/2,000 draw counts:

- Figure 4: generated with 2,000 prior and 2,000 posterior draws.
- Figure 5: generated with 2,000 posterior draws.
- Final JSON: `run/d288_full_draw_figure45_result.json`.
- Final status: `run/d288_figure45_full_draw_status.tsv`.

## Claim Boundary

Even if D288 passes, it closes only the published draw-count author-style
sampler evidence gap for Figures 4--5. It does not prove:

- pixel identity with the journal figures;
- coordinate-level overlay identity;
- independent Dynare IRF validation;
- exact OBC validation;
- final BGS truth.
