# BGS D270 Final Scientific Replication Phase Result

Date: 2026-07-01

Verdict:

```text
D270_EXACT_SAMPLER_TABLES_D1_AND_APPENDIX_N_DOSSIER_PASS_WITH_FINAL_SCIENTIFIC_BLOCKERS_OPEN
```

## What D270 Closed

D270 captured the author-listed public sampler file
`bgs_final0_sampler.h5`, verified the expected size
`445401808` bytes, and recorded SHA256
`a268773968d8d9c013d88853bcbf33e850ad9ac67b640c83560a474730352ee5`.

The exact author `DSGE.load(...).mcmc_summary()` route now runs in the
historical Python 3.8 pydsge environment with a package-local compatibility
shim for the old `grgrlib.core` import surface. The exact summary has 54
parameters and 9 columns. It reports marginal data density `-521.8869` and
mean acceptance fraction `0.066`.

The exact sampler-backed Tables 1--2 comparison matches the printed RES main
paper values at three decimals for all 35 compared rows. The earlier
stored-draw table comparison is therefore superseded for the main table gate.
One row remains scientifically noteworthy: for `pac`, the posterior mean lies
outside the HPD interval because the posterior is highly skewed. D270 treats
this as a distribution-shape/table-interpretation note, not as a model-error
claim.

D270 also generated bounded sampler-backed author-style Figure 4 and Figure 5
diagnostics from the captured sampler. This used the same last-tune window
used by `mcmc_summary()` and bounded draw counts:

- Figure 4: 200 prior draws and 400 sampler posterior draws.
- Figure 5: 400 sampler posterior draws.

The sampler diagnostic records chain shape `4500 x 199 x 54`, log-probability
shape `4500 x 199`, tune window `500`, mean acceptance fraction about `0.0664`,
and maximum last-tune log probability `-409.22982636419056`.

D270 continuation closed the first appendix posterior-table lane. Appendix
Table D.1 matches the exact sampler summary at three decimals for all 19
printed shock-process rows.

D270 continuation also generated seven sampler-backed Appendix N.18--N.24
trace dossiers from the captured HDF backend. This is a sampler-backed
convergence dossier, not a pixel-identical reproduction of the published
traceplot pages and not a convergence certificate. The captured HDF backend
has `4500 x 199 x 54` chain shape, while the appendix text describes `5000`
total samples and `200` chains. The D270 diagnostic records IAT-style values
of about `7.6`--`8.3` using window size `c=50`, but a separate split-chain
diagnostic flags walker-geometry caution, with maximum split R-hat about
`13.22`, especially relevant for the highly skewed `pac` row.

The monograph was rebuilt after this continuation. The refreshed PDF has 258
pages and SHA256
`1923d527b1989fed9675e591f155a157f14ea709751e90e10b065ee02ffcaf62`.

## Main Artifacts

- `output/bgs_final0_sampler.h5`
- `run/d270_sampler_table_route_result.json`
- `run/d270_mcmc_summary.tsv`
- `generated_tables/table1_table2_exact_mcmc_summary_comparison.tsv`
- `generated_tables/table_d1_exact_sampler_comparison.tsv`
- `run/d270_exact_sampler_table_comparison_result.json`
- `run/d270_appendix_d1_n_sampler_dossier_result.json`
- `run/d270_appendix_n_convergence_diagnostics.tsv`
- `run/d270_appendix_n_traceplot_status.tsv`
- `run/d270_sampler_trace_diagnostics.tsv`
- `run/d270_sampler_backed_figure45_status.tsv`
- `generated_figures/figure4_sampler_backed_irfs_prior_qek.png`
- `generated_figures/figure5_sampler_backed_sigma_c_irf.png`
- `generated_figures/figure_n18_sampler_trace_dossier.png`
- `generated_figures/figure_n19_sampler_trace_dossier.png`
- `generated_figures/figure_n20_sampler_trace_dossier.png`
- `generated_figures/figure_n21_sampler_trace_dossier.png`
- `generated_figures/figure_n22_sampler_trace_dossier.png`
- `generated_figures/figure_n23_sampler_trace_dossier.png`
- `generated_figures/figure_n24_sampler_trace_dossier.png`

## What D270 Does Not Close

D270 is not a final scientific BGS replication. The following hard blockers
remain open:

1. Exact OBC validation or a defended approximation-error bound for the
   official policy masks.
2. Final full-BGS model-surface selection. D246 paper-shadow remains a
   restricted committee surface, not a final full-BGS surface.
3. A source-backed five-object active-CBL decision and rerun gates if the
   final estimand is full active-liquidity BGS.
4. Matched pydsge/Dynare code for any selected final full-BGS surface.
5. Appendix-wide replication beyond D.1 and bounded N.18--N.24 dossiers,
   including benchmark-mechanism appendix IRFs, historical decompositions, ZLB
   duration, robustness tables/figures, and borrowing-household extension
   objects.
6. Independent structural validation of the QE/CBL effect sizes.

## Next Frontier

The next scientifically useful continuation is no longer sampler capture or
Table D.1. The remaining final-scientific frontier is to choose the next hard
gate among:

1. exact OBC validation or accepted approximation-error bound for official
   policy masks;
2. final full-BGS active-CBL/five-object surface decision and matched
   pydsge/Dynare code;
3. remaining appendix mechanism and robustness object replication.

## Nonclaims

D270 does not claim that the paper is wrong, that the full BGS model has been
recovered, that OBC effect sizes are exact structural effects, that the D246
restricted surface is final full-BGS, or that the RES appendix has been fully
replicated. The Appendix N dossiers do not certify exact convergence by all
diagnostics and do not reproduce the missing 200th chain described in the
appendix text.
