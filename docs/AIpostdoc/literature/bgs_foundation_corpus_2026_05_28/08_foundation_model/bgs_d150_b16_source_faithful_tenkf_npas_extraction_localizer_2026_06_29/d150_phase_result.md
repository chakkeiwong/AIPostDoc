# D150 Phase Result: TEnKF/NPAS Extraction Localizer

Verdict: `D150_TENKF_NPAS_EXTRACTION_PREFLIGHT_NOMINATED_WITH_NONCLAIMS`

The default nonlinear TEnKF/NPAS extraction lane completed with valid CMA-ES controls and survived corrected explicit-parameter simulation. This nominates a source-faithful extraction lane for broader testing, but it is not final counterfactual replication.

Evidence:
- Lane summary: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d150_b16_source_faithful_tenkf_npas_extraction_localizer_2026_06_29/run/d150_tenkf_npas_lane_summary.tsv`.
- Exceedances: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d150_b16_source_faithful_tenkf_npas_extraction_localizer_2026_06_29/run/d150_tenkf_npas_exceedances.tsv`.

Nonclaims:
- no final shock-extraction policy
- no independent counterfactual replication
- no posterior validity claim
- no committee readiness
- no paper-error claim

Next nodes:
- expand default TEnKF/NPAS extraction to a bounded ranked-draw sample
- compare source-faithful extracted shocks with Kalman residual domains
- run source-style mask preflights only after multi-draw extraction stability is documented
