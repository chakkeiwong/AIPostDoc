# BGS D266 Published Results Graph/Table Replication Dossier Result

Date: 2026-06-30

Verdict:

```text
D266_MAIN_FIGURES_1_TO_3_AUTHOR_PATH_REGENERATED_WITH_LIMITS
```

## What Changed

D266 moved the published-results blocker from a pure inventory into an
executable dossier for the main RES paper's central objects.

The run regenerated:

- Figure 1 using the author `fed_bs_data.py` plotting semantics and the local
  BGS estimation-data witness.
- Figure 2 and Figure 3 using the author `counterfactuals.py` simulation and
  plotting semantics, with `bgs_final0_meta.npz` and `bgs_final0_res.npz`.
- A Tables 1--2 stored-draw comparison using the 2,000 parameter draws stored in
  `bgs_final0_res.npz`.

The run did not regenerate Figure 4, Figure 5, appendix figures/tables, trace
plots, or the exact `estimation_summary.py` tables.

## Main Evidence

Runtime artifact:

`run/d266_author_path_graph_table_dossier_result.json`

Generated graph artifacts:

- `generated_figures/figure1_author_path_balance_sheet.pdf`
- `generated_figures/figure1_author_path_balance_sheet.png`
- `generated_figures/figure2_author_path_counterfactuals.pdf`
- `generated_figures/figure2_author_path_counterfactuals.png`
- `generated_figures/figure3_author_path_counterfactuals.pdf`
- `generated_figures/figure3_author_path_counterfactuals.png`

Generated table and data artifacts:

- `generated_tables/table1_table2_stored_draw_comparison.tsv`
- `run/figure2_figure3_counterfactual_series_summary.tsv`
- `run/figure2_figure3_author_path_arrays.npz`
- `run/d266_main_paper_claim_status.tsv`
- `run/d266_artifact_manifest.tsv`

The regenerated counterfactual summaries reproduce the headline values:

| published headline | regenerated author-path value | date |
| --- | ---: | --- |
| annualized inflation effect about `-0.9` | `-0.8965292266711302` | 2014Q1 |
| investment effect nearly `8` | `7.944702638945252` | 2014Q3 |
| consumption effect about `-1.2` | `-1.1551950065782763` | 2014Q1 |

The D266 runtime used 2,000 stored draws. Simulation flags were:

| path | flag count |
| --- | ---: |
| baseline | 0 |
| no monetary shock after 2007Q4 | 8 |
| no CBL | 8 |
| no CBL, no QE bond | 0 |
| no CBL, no QE bond, no QE capital | 0 |

## Tables 1--2

The local package does not contain `bgs_final0_sampler.h5`. The author
`estimation_summary.py` script calls `mod0.mcmc_summary()`, which requires that
large sampler file. Therefore D266 does not claim exact author-table
regeneration.

D266 instead compares the official printed values in Tables 1--2 against the
2,000 stored parameter draws in `bgs_final0_res.npz`. This is a useful
stored-draw comparison, not a replacement for the exact sampler-backed summary.

The comparison is close for the main rows. One official-published table issue
was confirmed in the rendered RES PDF: in Table 2, the portfolio-adjustment-cost
row has posterior mean `0.572` while the printed 5%--95% interval is
`0.027`--`0.152`. The mean is outside the printed interval. The stored 2,000
draws give mean `0.5339955045123531` and 95% quantile `0.974935887446399`.

This should be treated as a published-table consistency issue, not as a model
truth claim or full replication failure by itself.

## Remaining Blockers

The committee blocker remains open as:

```text
published_results_graph_table_replication_dossier_incomplete
```

Remaining work:

- visual or plotted-array overlay against the official rendered Figures 1--3;
- exact Tables 1--2 `mcmc_summary()` regeneration, which requires
  `bgs_final0_sampler.h5`, or a precise no-sampler certificate;
- Figure 4 regeneration from `irfs1.py`;
- Figure 5 regeneration from `irfs2.py`;
- appendix figure/table replication rows and generated artifacts;
- traceplot replication or a precise missing-sampler blocker for Appendix N.

## Nonclaims

D266 does not claim:

- independent Dynare validation of the author figures;
- exact OBC validation;
- full RES paper replication;
- appendix-wide replication;
- exact MCMC convergence or traceplot reproduction;
- final BGS truth;
- that a published-result challenge is justified.

