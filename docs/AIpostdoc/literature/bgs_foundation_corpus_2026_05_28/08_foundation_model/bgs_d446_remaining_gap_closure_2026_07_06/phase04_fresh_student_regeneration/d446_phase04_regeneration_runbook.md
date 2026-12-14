# D446 Phase 04 Fresh-Student Regeneration Runbook

Date: 2026-07-06 HKT

## Goal

Give a fresh student a repeatable route from declared inputs to the
counterfactual and published-result quantities that the committee report uses,
while preserving the accepted-approximation and author-route boundaries.

## Environment Boundary

Use the historical environments recorded in the source phases. D446 Phase 04
does not install packages, edit source YAML/model/data files, or rerun long
draw-count figure jobs.

## Route A: Main-Paper Figures 1--3 And Stored-Draw Tables

Source packet:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d266_published_results_graph_table_replication_dossier_2026_06_30/
```

Rerun command from that directory:

```bash
python run/d266_author_path_graph_table_dossier.py
```

Expected outputs:

- `generated_figures/figure1_author_path_balance_sheet.png`
- `generated_figures/figure2_author_path_counterfactuals.png`
- `generated_figures/figure3_author_path_counterfactuals.png`
- `run/figure2_figure3_counterfactual_series_summary.tsv`
- `generated_tables/table1_table2_stored_draw_comparison.tsv`

Claim boundary: author-path regeneration with limits, not independent Dynare
structural validation and not exact OBC validation.

## Route B: Exact Sampler Tables And Appendix D/N Dossiers

Source packet:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d270_final_scientific_replication_8h_goal_2026_07_01/
```

Rerun commands from that directory:

```bash
python run/d270_sampler_table_route.py
python run/d270_exact_sampler_table_comparison.py
python run/d270_appendix_d1_n_sampler_dossier.py
```

Expected outputs:

- `run/d270_mcmc_summary.tsv`
- `generated_tables/table1_table2_exact_mcmc_summary_comparison.tsv`
- `generated_tables/table_d1_exact_sampler_comparison.tsv`
- `run/d270_appendix_n_convergence_diagnostics.tsv`
- `generated_figures/figure_n18_sampler_trace_dossier.png` through
  `generated_figures/figure_n24_sampler_trace_dossier.png`

Claim boundary: exact author-route sampler table regeneration and sampler
diagnostic dossiers; not publication-grade convergence by all diagnostics.

## Route C: Main-Paper Figures 4--5 Full Draw Counts

Source packet:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d288_full_draw_figure45_sampler_evidence_2026_07_01/
```

Rerun command from that directory:

```bash
python run/d288_full_draw_figure45_sampler_evidence.py
```

Expected outputs:

- `generated_figures/figure4_full_draw_sampler_irfs_prior_qek.png`
- `generated_figures/figure5_full_draw_sampler_sigma_c_irf.png`
- `run/figure4_full_draw_sampler_irf_arrays.npz`
- `run/figure5_full_draw_sampler_irf_arrays.npz`
- `run/d288_figure45_full_draw_status.tsv`

Claim boundary: full published draw-count author-style sampler evidence. This
is not pixel identity, coordinate-level overlay identity, independent Dynare
IRF validation, exact OBC validation, or publication-grade posterior
convergence. D446 also records that D288 artifacts are tracked but modified in
the current worktree, so committee use should cite the D288 manifest and the
dirty-worktree boundary until a diff review is run.

## Route D: Fresh Active-Lambda Extraction And OBC Gate

Source packet:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d286_active_lambda_fresh_extraction_obc_gate_2026_07_01/
```

Rerun command from that directory:

```bash
python run/d286_active_lambda_fresh_extraction_obc_gate.py
```

Expected outputs:

- `run/d286_fresh_extraction_summary.tsv`
- `run/d286_fresh_extraction_obc_summary.tsv`
- `run/d286_fresh_extraction_obc_events.tsv`
- `run/d286_fresh_extraction_source_vs_stronger_path_delta.tsv`

Claim boundary: fresh active-lambda extraction evidence and OBC-boundary
diagnostic. It does not clear exact OBC validation.

## Route E: OBC Boundary Certificate

Source packet:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d290_post_d286_obc_boundary_certificate_2026_07_02/
```

Rerun command from that directory:

```bash
python run/d290_post_d286_obc_boundary_certificate.py
```

Expected outputs:

- `run/d290_obc_boundary_decision_matrix.tsv`
- `run/d290_obc_reopening_conditions.tsv`
- `committee_obc_boundary_certificate_post_d286.md`

Claim boundary: accepted-approximation or no-go boundary for exact OBC
validation, not a structural effect-size validation pass.

## D446 Phase 04 Decision

The fresh-student route is positive-closed for author-path regeneration and
accepted-approximation documentation. It is true-blocked for independent
structural regeneration of exact OBC/QE/CBL effect sizes because the exact OBC
gate remains blocked.
