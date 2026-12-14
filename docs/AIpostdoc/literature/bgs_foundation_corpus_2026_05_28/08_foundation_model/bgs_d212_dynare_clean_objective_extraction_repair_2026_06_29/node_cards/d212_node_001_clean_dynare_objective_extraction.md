# D212 Node 001: Clean Dynare Objective Extraction

Hypothesis: the D208 `-11` return code is caused by full-estimation
reporting or teardown after the selected objective is available, so a
lower-level Dynare initialization plus likelihood call can preserve the
same objective and return cleanly.

Verdict: `D212_DYNARE_CLEAN_OBJECTIVE_EXTRACTION_REPAIRED_SELECTED_POINT`.

Evidence: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d212_dynare_clean_objective_extraction_repair_2026_06_29/run/d212_dynare_objective_routes.tsv` and `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d212_dynare_clean_objective_extraction_repair_2026_06_29/run/d212_dynare_clean_objective_extraction_repair_result.json`.
