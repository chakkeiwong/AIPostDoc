# D304 Appendix I--L Same-Object Constructibility Certificate

Date: 2026-07-02

Verdict:

```text
D304_APPENDIX_I_L_PARTIAL_CONSTRUCTIBILITY_WITH_POSTERIOR_BLOCKERS
```

D304 changes the Appendix I--L gate from a coarse public-route block into a
constructibility map. Appendix I, J, and K have source-backed package-local
model or data-window seeds, but none has the same-variant posterior/output
objects required for published table or figure replication. Appendix L is
larger: the official appendix supplies equations L.1--L.23, but no captured
borrower-household executable model or posterior route exists.

## Source And Code Witnesses

- Official appendix text: `/home/chakwong/python/DynareMCP/docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d266_published_results_graph_table_replication_dossier_2026_06_30/extracted_official_text/res_appendix_published_text.txt`
- Captured baseline YAML: `/home/chakwong/python/DynareMCP/docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/bgs_rnk_exo.yaml`
- Captured estimation data: `/home/chakwong/python/DynareMCP/docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/BGS_est_data.csv`
- D274 route matrix: `/home/chakwong/python/DynareMCP/docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d274_appendix_i_l_robustness_source_route_audit_2026_07_01/appendix_i_l_route_matrix.tsv`
- D292 freshness result: `/home/chakwong/python/DynareMCP/docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d292_appendix_i_l_public_route_freshness_2026_07_02/run/d292_appendix_i_l_public_route_freshness_result.json`

## Mechanical Checks

- Data coverage: `1973Q2` to `2019Q4`, `187` rows.
- Appendix J candidate rows: 1983Q1--2008Q3 `103`, 1983Q1--2008Q2 `102`.
- Appendix K candidate rows: 1983Q1--2019Q4 `148`.
- YAML endogenous-QE equations present: `True`.
- YAML phi_qeb/phi_qek priors present: `False`.

## Same-Object Boundary

No Appendix I--L object may be counted as same-object replication from the
baseline sampler alone. A valid same-object route requires the same model
variant, sample window, posterior or extracted-shock object, and output script
class required by the published appendix object.

## Blocked Objects

- Appendix I Tables I.2-I.3
- Appendix I Figure I.9
- Appendix I Figure I.10
- Appendix J Tables J.4-J.5
- Appendix J Figures J.11-J.12
- Appendix K Tables K.6-K.7
- Appendix K Figure K.13
- Appendix K Figures K.14-K.15
- Appendix L Table L.8
- Appendix L Figures L.16-L.17

## Nonclaims

- D304 does not claim the Appendix I--L published results are false.
- D304 does not claim private author artifacts do not exist.
- D304 does not supply publication-grade posterior evidence.
- D304 does not close the OBC or structural effect-size gates.

Detailed rows are in `d304_appendix_i_l_constructibility_matrix.tsv` and
`d304_source_to_code_delta_matrix.tsv`.
