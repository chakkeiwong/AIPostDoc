# D208 Phase Result: Dynare Teardown Return-Code Localizer

Verdict: `D208_DYNARE_OBJECTIVE_USABLE_BUT_TEARDOWN_ABORT_PERSISTS`

D208 reproduced the D198 objective exactly in package-local variants, but every tested Dynare call returned -11 before the post-Dynare Octave marker. The objective is extractable and numerically stable, but the selected-point Dynare path is not a clean independent automation pipeline. This keeps the D207 Dynare row partial.

Variant matrix:

| variant | return code | objective | marker after Dynare | interpretation |
| --- | ---: | ---: | --- | --- |
| base_copy | -11 | 5902.2236 | False | objective_printed_then_dynare_call_aborted_before_octave_marker |
| no_nodiagnostic | -11 | 5902.2236 | False | objective_printed_then_dynare_call_aborted_before_octave_marker |
| no_nodisplay | -11 | 5902.2236 | False | objective_printed_then_dynare_call_aborted_before_octave_marker |
| no_sub_draws | -11 | 5902.2236 | False | objective_printed_then_dynare_call_aborted_before_octave_marker |

Nonclaims: no posterior validity, no final BGS truth, no committee readiness, no publication-grade synthetic recovery.

Matrix: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d208_dynare_teardown_returncode_localizer_2026_06_29/run/d208_dynare_teardown_variant_matrix.tsv`.
Result JSON: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d208_dynare_teardown_returncode_localizer_2026_06_29/run/d208_dynare_teardown_returncode_localizer_result.json`.
