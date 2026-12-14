# D89 Node 002: CBL-Zero Algebra And Covariance Delta

Verdict: `D89_H2_H3_WEAK_IDENTIFICATION_OR_NONIDENTIFICATION_REPORTED_WITH_EVIDENCE`.

This node completes D89-HYP-01 by checking whether the H2/H3 paper-zero
variants create a source/model identification problem rather than a sampler
syntax problem.

## Core Finding

H2 and H3 make the current bank-effect coefficient zero, but they do not
remove the CBL data/measurement process. H2 also keeps the lagged CBL
old-bank net-worth cashflow. H3 removes that cashflow but still estimates
`rho_cbl` and `e_cbl` against the CBL observable.

## Evidence

| artifact | path |
| --- | --- |
| algebra audit | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d89_posterior_geometry_source_model_identification_repair_gate_2026_06_25/run/d89_cbl_zero_algebra_audit.tsv` |
| mode delta table | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d89_posterior_geometry_source_model_identification_repair_gate_2026_06_25/run/d89_mode_parameter_delta.tsv` |
| covariance small eigendirections | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d89_posterior_geometry_source_model_identification_repair_gate_2026_06_25/run/d89_covariance_small_eigendirections.tsv` |
| D75-D/H2/H3 eigendirection overlap | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d89_posterior_geometry_source_model_identification_repair_gate_2026_06_25/run/d89_covariance_eigendirection_overlap.tsv` |

## Reasons

- H2 keeps CBL state/process/observable active after zeroing the incentive coefficient.
- H2 keeps the lagged CBL net-worth cashflow channel.
- H3 removes bank-effect rows but still estimates and observes the CBL process.
- D88 still reports CBL-related offender/eigendirection hits after sampler variants.
- D88 falsifies a simple sampler-family rescue; no new source-backed runtime branch is nominated by this audit.

Next justified action: do not launch another blind sampler ladder for H2/H3.
Return to the D75-D restricted posterior protocol unless a new source-backed
paper-zero repair changes the CBL observation/state contract itself.

Nonclaims: no posterior convergence, no H2/H3 model choice, no economic
comparison, no full 54-row BGS, no shock/counterfactual readiness, and no
overall project completion.
