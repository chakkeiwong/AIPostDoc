# D150 Node 001: TEnKF/NPAS Extraction Localizer

Verdict: `D150_TENKF_NPAS_EXTRACTION_PREFLIGHT_NOMINATED_WITH_NONCLAIMS`

The default nonlinear TEnKF/NPAS extraction lane completed with valid CMA-ES controls and survived corrected explicit-parameter simulation. This nominates a source-faithful extraction lane for broader testing, but it is not final counterfactual replication.

Next nodes:
- expand default TEnKF/NPAS extraction to a bounded ranked-draw sample
- compare source-faithful extracted shocks with Kalman residual domains
- run source-style mask preflights only after multi-draw extraction stability is documented
