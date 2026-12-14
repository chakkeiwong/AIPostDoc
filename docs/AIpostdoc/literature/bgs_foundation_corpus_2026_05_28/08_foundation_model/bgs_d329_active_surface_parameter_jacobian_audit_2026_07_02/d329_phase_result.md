# D329 Phase Result: Active-Surface Parameter/Jacobian Audit

Verdict: `D329_CROSS_SURFACE_PARAMETER_JACOBIAN_BLOCKER`

D329 finds that the pydsge active-lambda surface and the D319 Dynare artifacts are not on the same numerical parameter surface. The pydsge-Dynare coefficient mismatch cannot be interpreted as a solver disagreement until Dynare is regenerated on the same parameter vector.

Primitive parameters: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d329_active_surface_parameter_jacobian_audit_2026_07_02/run/d329_primitive_parameter_comparison.tsv`.
Derived bank constants: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d329_active_surface_parameter_jacobian_audit_2026_07_02/run/d329_derived_bank_constant_comparison.tsv`.
Bank structural coefficients: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d329_active_surface_parameter_jacobian_audit_2026_07_02/run/d329_bank_structural_coefficient_comparison.tsv`.
Classification: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d329_active_surface_parameter_jacobian_audit_2026_07_02/run/d329_parameter_surface_classification.tsv`.

Nonclaims: no final BGS replication, no exact OBC validation, no paper-error claim, no source-code edit, no structural effect-size validation, and no posterior/convergence claim.
