# D314 Phase Result: Appendix I/J/K Stationarity Profile-Ridge Classifier

Date: 2026-07-02

Verdict: `D314_APPENDIX_I_J_K_PROFILE_RIDGE_CLASSIFIER_PASS`

D314 responds to the persistent D313 post-repair stationarity warnings. It
profiles the top remaining improving directions and a bounded set of 2D pairs.
It does not optimize, run MCMC, estimate a covariance matrix, certify a mode,
or replicate appendix tables or figures.

## Seed Results

- `appendix_i_endogenous_qe_source_seed`: `candidate_repair_insufficiency`, max full-profile gain `42.83247039641901`, max half-scale gain `21.447032678046526`, top profiles `rootb1:plus:42.83247@2.0;rootb2:plus:42.83247@2.0;rootk1:plus:40.455827@2.0;rootk2:plus:40.455827@2.0;sig_l:minus:36.21023@2.0`.
- `appendix_j_strict_1983q1_2008q2`: `candidate_repair_insufficiency`, max full-profile gain `32.68014609394277`, max half-scale gain `16.375291358206596`, top profiles `zeta_w:plus:32.680146@2.0;rho_u:plus:22.105553@2.0;rho_w:plus:21.266284@2.0;mu_w:minus:19.098034@2.0;sig_w:plus:16.278414@2.0`.
- `appendix_j_strict_1983q1_2008q3`: `candidate_repair_insufficiency`, max full-profile gain `48.89215926555744`, max half-scale gain `24.463002862495614`, top profiles `sig_l:minus:48.892159@2.0;rho_u:plus:41.677881@2.0;zeta_w:plus:30.746451@2.0;rho_w:plus:20.500002@2.0;mu_w:minus:18.543226@2.0`.
- `appendix_k_extended_1983q1_2019q4`: `candidate_repair_insufficiency`, max full-profile gain `67.68143952318314`, max half-scale gain `33.882090984263414`, top profiles `sig_l:minus:67.68144@2.0;rootb1:plus:42.319931@2.0;rootb2:plus:42.319931@2.0;rootk1:plus:40.067939@2.0;rootk2:plus:40.067939@2.0`.

## Route Matrix

| seed | status | classification | evidence | committee effect | nonclaim | next action |
| --- | --- | --- | --- | --- | --- | --- |
| appendix_i_endogenous_qe_source_seed | classified_candidate_repair_insufficiency | candidate_repair_insufficiency | max_full_gain=42.83247039641901 max_half_gain=21.447032678046526 max_pair_gain=85.13475106337864 material_profiles=8 climbs=8 two_sided=0 joint_pairs=4 joint_synergy_pairs=0 pair_climbs=4 scale_artifacts=0 top_profiles=rootb1:plus:42.83247@2.0;rootb2:plus:42.83247@2.0;rootk1:plus:40.455827@2.0;rootk2:plus:40.455827@2.0;sig_l:minus:36.21023@2.0 | MCMC remains blocked; next work is another bounded source-backed candidate repair or a mode protocol, not a sampler launch | bounded profile/ridge classifier only; not a certified mode, covariance, sampler, table, figure, or final BGS replication | continue bounded repair/mode construction using the named profile directions |
| appendix_j_strict_1983q1_2008q2 | classified_candidate_repair_insufficiency | candidate_repair_insufficiency | max_full_gain=32.68014609394277 max_half_gain=16.375291358206596 max_pair_gain=54.82264152697826 material_profiles=8 climbs=8 two_sided=0 joint_pairs=5 joint_synergy_pairs=0 pair_climbs=5 scale_artifacts=0 top_profiles=zeta_w:plus:32.680146@2.0;rho_u:plus:22.105553@2.0;rho_w:plus:21.266284@2.0;mu_w:minus:19.098034@2.0;sig_w:plus:16.278414@2.0 | MCMC remains blocked; next work is another bounded source-backed candidate repair or a mode protocol, not a sampler launch | bounded profile/ridge classifier only; not a certified mode, covariance, sampler, table, figure, or final BGS replication | continue bounded repair/mode construction using the named profile directions |
| appendix_j_strict_1983q1_2008q3 | classified_candidate_repair_insufficiency | candidate_repair_insufficiency | max_full_gain=48.89215926555744 max_half_gain=24.463002862495614 max_pair_gain=90.47657342462253 material_profiles=8 climbs=8 two_sided=0 joint_pairs=5 joint_synergy_pairs=0 pair_climbs=5 scale_artifacts=0 top_profiles=sig_l:minus:48.892159@2.0;rho_u:plus:41.677881@2.0;zeta_w:plus:30.746451@2.0;rho_w:plus:20.500002@2.0;mu_w:minus:18.543226@2.0 | MCMC remains blocked; next work is another bounded source-backed candidate repair or a mode protocol, not a sampler launch | bounded profile/ridge classifier only; not a certified mode, covariance, sampler, table, figure, or final BGS replication | continue bounded repair/mode construction using the named profile directions |
| appendix_k_extended_1983q1_2019q4 | classified_candidate_repair_insufficiency | candidate_repair_insufficiency | max_full_gain=67.68143952318314 max_half_gain=33.882090984263414 max_pair_gain=109.9974595556796 material_profiles=8 climbs=8 two_sided=0 joint_pairs=5 joint_synergy_pairs=0 pair_climbs=5 scale_artifacts=0 top_profiles=sig_l:minus:67.68144@2.0;rootb1:plus:42.319931@2.0;rootb2:plus:42.319931@2.0;rootk1:plus:40.067939@2.0;rootk2:plus:40.067939@2.0 | MCMC remains blocked; next work is another bounded source-backed candidate repair or a mode protocol, not a sampler launch | bounded profile/ridge classifier only; not a certified mode, covariance, sampler, table, figure, or final BGS replication | continue bounded repair/mode construction using the named profile directions |
