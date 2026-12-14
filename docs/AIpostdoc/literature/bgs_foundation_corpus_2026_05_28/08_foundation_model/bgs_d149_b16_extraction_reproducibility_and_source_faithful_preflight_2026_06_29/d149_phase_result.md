# D149 Phase Result: Extraction Reproducibility And Parameter-State Audit

Verdict: `D149_EXTRACTION_REPRODUCIBILITY_OR_SOURCE_FAITHFUL_PREFLIGHT_BLOCKED_WITH_EXACT_NEXT_NODES`

D149 did not establish a publication-grade source-faithful extraction lane. The corrected parameter-state audit and TEnKF preflight must govern the next debugging step; legacy finite clipped paths remain diagnostic only.

Evidence:
- Parameter-state simulation audit: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d149_b16_extraction_reproducibility_and_source_faithful_preflight_2026_06_29/run/d149_parameter_state_simulation_audit.tsv`.
- Kalman reproducibility audit: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d149_b16_extraction_reproducibility_and_source_faithful_preflight_2026_06_29/run/d149_kalman_reproducibility_audit.tsv`.
- Source-faithful TEnKF preflight: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d149_b16_extraction_reproducibility_and_source_faithful_preflight_2026_06_29/run/d149_source_faithful_tenkf_preflight.tsv`.

Nonclaims:
- no final shock-extraction policy
- no independent counterfactual replication
- no posterior validity claim
- no committee readiness
- no paper-error claim

Next nodes:
- localize the TEnKF/NPAS source-faithful extraction failure or nonfinite simulation
- rerun any retained Kalman clipped candidate under explicit set_par before reporting it
- do not proceed to final counterfactual claims until extraction branch and parameter-state gates pass
