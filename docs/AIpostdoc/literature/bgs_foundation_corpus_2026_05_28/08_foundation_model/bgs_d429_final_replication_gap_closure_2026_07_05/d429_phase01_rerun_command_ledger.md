# D429 Phase 01 Rerun Command Ledger

Date: 2026-07-05 HKT

Scope: inspection/documentation only. These commands are the known rerun
routes for the frozen evidence. Phase 01 did not run them.

| evidence lane | command or route | environment | expected artifact | claim boundary |
| --- | --- | --- | --- | --- |
| D285 restricted pydsge-Dynare bridge | from `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d285_active_lambda_multipoint_pydsge_dynare_bridge_2026_07_01/`, run `/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python run/d285_active_lambda_multipoint_pydsge_dynare_bridge.py` | `bgs-pydsge-py38` plus local MATLAB/Octave/Dynare route used by the script | `run/d285_multipoint_likelihood_bridge.tsv` | restricted active-lambda point-likelihood parity only |
| D296 same-surface synthetic validation | from `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d296_active_lambda_same_surface_synthetic_validation_2026_07_02/`, run `/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python run/d296_active_lambda_same_surface_synthetic_validation.py` | `bgs-pydsge-py38` plus local MATLAB/Octave/Dynare route used by the script | `run/d296_synthetic_parity_summary.tsv` | generated-data parity only; no posterior recovery |
| D386 bounded ridge posterior diagnostic | from `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d386_ridge_spread_bounded_posterior_runtime_2026_07_03/`, run the bounded command recorded in `run/d386_ridge_spread_bounded_runtime.py` and `d386_phase_result.md` | historical pydsge Python environment | `run/d386_ridge_spread_bounded_runtime_result.json` | diagnostic evidence for a ridge/nonconvergence blocker |
| D266 published-results main figures 1--3 and table dossier | from `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d266_published_results_graph_table_replication_dossier_2026_06_30/`, run the Python script `run/d266_author_path_graph_table_dossier.py` using the environment recorded by that phase | historical pydsge/plotting environment | generated figures, `run/d266_main_paper_claim_status.tsv` | author-path replay with limits; not full paper replication |
| D270 exact sampler tables and appendix D/N route | from `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d270_final_scientific_replication_8h_goal_2026_07_01/`, run the scripts in `run/` after confirming the captured sampler exists | historical Python 3.8 pydsge environment with package-local compatibility shim | exact MCMC summary, Tables 1--2 comparison, Appendix D.1/N dossiers | author-route summary and diagnostics; not independent convergence |
| D288 full-draw Figure 4--5 route | from `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d288_full_draw_figure45_sampler_evidence_2026_07_01/`, run `run/d288_full_draw_figure45_sampler_evidence.py` | historical pydsge/plotting environment | `run/d288_full_draw_figure45_result.json`, figure arrays and PDFs/PNGs | full stated draw counts; not pixel identity |
| Current report rebuild | from `docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/`, run `latexmk -pdf -interaction=nonstopmode -halt-on-error bgs_human_derivation_monograph_d176.tex` then `pdftotext -layout bgs_human_derivation_monograph_d176.pdf bgs_human_derivation_monograph_d176_pdf_text.txt` | local TeX toolchain | report PDF and text extract | restricted committee report unless D429 final gates pass |

Runtime authorization: not granted by Phase 01. Later phases may run bounded
diagnostics only after their own evidence contract and gate pass.
