# D148 Phase Result: B16 Kalman-Extracted Shock-Domain Audit

Verdict: `D148_KALMAN_SHOCK_DOMAIN_AUDIT_ACCEPTS_NONFINAL_PREFLIGHT_CANDIDATE_WITH_NONCLAIMS`

D148 corrects the D147 successor framing. The current B16 extraction path used by D144 is a linear Kalman inversion path, not an active NPAS optimization path. Therefore `bound_sigma=6` is not a hard extraction box for the live D144 residuals.

Main evidence:
- Extract branch evidence: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d148_b16_kalman_extracted_shock_domain_admissibility_audit_2026_06_29/run/d148_extract_branch_contract.tsv`.
- Rank-0 shock-domain exceedances: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d148_b16_kalman_extracted_shock_domain_admissibility_audit_2026_06_29/run/d148_rank0_shock_domain_exceedances.tsv`.
- Rank-0 candidate simulations: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d148_b16_kalman_extracted_shock_domain_admissibility_audit_2026_06_29/run/d148_rank0_variant_simulation_summary.tsv`.
- Ranked-draw probe: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d148_b16_kalman_extracted_shock_domain_admissibility_audit_2026_06_29/run/d148_ranked_draw_probe.tsv`.

Candidate status:
- Finite zero-flag diagnostic candidates: strict_clip_e_u_to_6_filter_sigma, strict_clip_transition_triplet_eu_elk_ecbl_to_6_filter_sigma, strict_clip_all_to_6_filter_sigma, npas_unit_clip_all_to_12_filter_sigma.
- Ranked probe original-path problematic rows: 6 of 6.

Interpretation:
The live B16 extraction branch is Kalman linear inversion. Rank-0 original residuals are not nonlinear/OBC-admissible, but strict shock-domain clipping yields finite zero-flag diagnostic candidates. This supports continued source-faithful extraction debugging, not final counterfactual replication.

Nonclaims:
- no final shock-extraction policy
- no independent counterfactual replication
- no posterior validity claim
- no committee readiness
- no claim that the published paper is wrong
- no source YAML/data/model/package edit

Next nodes:
- build or recover a nonlinear/source-faithful extraction path for B16 and compare against the Kalman residuals
- repeat extraction-domain audit on a larger bounded ranked-draw sample before trusting source-style masks
- repair or quarantine high-level pydsge simulate instability before final code packaging
- integrate the Kalman-branch correction into the human-readable report and keep D147 nonfinal
