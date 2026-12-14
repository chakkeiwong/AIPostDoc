# D212 Phase Result: Dynare Clean Objective Extraction Repair

Verdict: `D212_DYNARE_CLEAN_OBJECTIVE_EXTRACTION_REPAIRED_SELECTED_POINT`

D212 found a package-local lower-level Dynare objective path that returns cleanly and reproduces the D208/D198 selected-point log posterior within the declared tolerance. The repair uses Dynare's generated model structures, `dynare_estimation_init`, `initial_estimation_checks`, and `dsge_likelihood`, but bypasses the full `estimation(...)` reporting tail that returned -11 in D208.

Route matrix:

| route | return code | direct log posterior | residual | info0 | marker | classification |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| lower_level_dsge_likelihood | 0 | 5902.22360137325 | 1.3732496881857514e-06 | 0.0 | True | clean_exit_same_objective |

Nonclaims: no posterior validity, no final BGS candidate selection, no full independent Dynare replication, no publication-grade synthetic recovery, no committee-submission readiness.

Plan: `docs/plans/bgs_d212_dynare_clean_objective_extraction_repair_plan_2026_06_29.md`.
Matrix: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d212_dynare_clean_objective_extraction_repair_2026_06_29/run/d212_dynare_objective_routes.tsv`.
Result JSON: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d212_dynare_clean_objective_extraction_repair_2026_06_29/run/d212_dynare_clean_objective_extraction_repair_result.json`.
