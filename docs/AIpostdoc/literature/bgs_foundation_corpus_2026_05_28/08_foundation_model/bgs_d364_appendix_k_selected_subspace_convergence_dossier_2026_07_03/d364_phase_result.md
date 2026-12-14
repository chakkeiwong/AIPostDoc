# D364 Phase Result: Appendix K Selected-Subspace Convergence Dossier

Date: 2026-07-03 HKT

Verdict: `D364_APPENDIX_K_SELECTED_SUBSPACE_POSTERIOR_MECHANICS_SUPPORT`

D364 ran a bounded selected-subspace posterior-mechanics diagnostic using the D361 candidate and D362 regularized SVD proposal. It did not edit source YAML/data/model files and does not certify the full 54-parameter posterior.

## Chain Summary

- seed `36401`: acceptance `0.5308333333333334`, finite proposal `0.9225`, best gain `0.0`
- seed `36402`: acceptance `0.5258333333333334`, finite proposal `0.88`, best gain `0.0`
- seed `36403`: acceptance `0.5133333333333333`, finite proposal `0.905`, best gain `0.0`
- seed `36404`: acceptance `0.515`, finite proposal `0.9008333333333334`, best gain `0.002192790614230944`

## Split-Chain Proxy

- selected dimensions: `18`
- pass fraction at R-hat proxy <= 1.25: `0.9444444444444444`
- worst finite R-hat proxy: `1.3885084510782044`

## Route Decision

- Route: `appendix_k_selected_subspace_posterior_mechanics_support`
- Status: `selected_subspace_support`
- Evidence: chains=4 finite=True moving=True acceptance=[0.5308, 0.5258, 0.5133, 0.515] finite_prop=[0.9225, 0.88, 0.905, 0.9008] best_gain=0.002192790614230944 rhat_pass_fraction=0.9444444444444444 boundary_collapse=False base_lprob=-598.7725069859783
- Next action: plan full-54 feasibility/proposal or integrate selected-subspace caveat into Appendix K report

## Artifacts

- Result JSON: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d364_appendix_k_selected_subspace_convergence_dossier_2026_07_03/run/d364_appendix_k_selected_subspace_convergence_dossier_result.json`
- Chain summary: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d364_appendix_k_selected_subspace_convergence_dossier_2026_07_03/run/d364_chain_summary.tsv`
- R-hat proxy: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d364_appendix_k_selected_subspace_convergence_dossier_2026_07_03/run/d364_selected_parameter_rhat_proxy.tsv`
- Watched ranges: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d364_appendix_k_selected_subspace_convergence_dossier_2026_07_03/run/d364_watched_parameter_ranges.tsv`

## Nonclaims

D364 is selected-subspace posterior-mechanics evidence only. It is not full-54 posterior convergence, production MCMC, Appendix K replication, Dynare agreement, final BGS truth, paper-error proof, or committee submission readiness.
