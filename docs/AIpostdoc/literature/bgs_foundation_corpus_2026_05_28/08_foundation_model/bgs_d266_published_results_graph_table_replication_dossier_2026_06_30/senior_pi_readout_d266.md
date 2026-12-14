# D266 Senior-PI Readout

Date: 2026-06-30

## Bottom Line

We now have author-path regeneration of the main-paper Figure 1, Figure 2, and
Figure 3 graph files. We also have a stored-draw comparison for Tables 1--2.

This is meaningful progress, but it is not yet full published graph/table
replication. Figure 4, Figure 5, appendix figures/tables, exact sampler-backed
table regeneration, and visual overlays remain open.

## Main Result

The regenerated Figure 2--3 counterfactual path reproduces the three headline
numbers:

- inflation: `-0.8965292266711302`;
- investment: `7.944702638945252`;
- consumption: `-1.1551950065782763`.

The graph files are here:

- `generated_figures/figure1_author_path_balance_sheet.pdf`
- `generated_figures/figure2_author_path_counterfactuals.pdf`
- `generated_figures/figure3_author_path_counterfactuals.pdf`

## Important Caveat

The exact author table script requires `bgs_final0_sampler.h5`, which is not in
the current package. Therefore Tables 1--2 are not exact `mcmc_summary()`
regenerations. They are comparisons against the 2,000 stored parameter draws in
`bgs_final0_res.npz`.

## Unexpected Finding

The official rendered RES Table 2 appears internally inconsistent for the
portfolio adjustment cost row: posterior mean `0.572`, but printed 5%--95%
interval `0.027`--`0.152`. The stored draws instead give mean about `0.534` and
95% quantile about `0.975`.

This is a table-consistency issue to document carefully. It is not by itself a
paper-level replication failure or model-error claim.

## Remaining Committee Blockers

1. Overlay or otherwise compare regenerated Figures 1--3 against the official
   rendered figures.
2. Obtain or certify absence of `bgs_final0_sampler.h5` for exact Tables 1--2
   and Appendix N traceplot reproduction.
3. Regenerate Figure 4 and Figure 5 from the author IRF scripts.
4. Extend the same row-level method to the appendix figures and tables.
5. Only after those are done, update the committee monograph's published-results
   replication chapter.

