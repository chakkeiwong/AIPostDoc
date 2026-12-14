# D352 Phase Result: Appendix I/K Source-Plausibility Classifier

Date: 2026-07-02

Verdict: `D352_SOURCE_PLAUSIBILITY_CLASSIFIER_ACCEPTED`

D352 classifies the D350 Appendix I/K remaining blockers against D344 published
root anchors and the D305/D306 YAML priors/calibrations. It does not edit source
YAML/data/model files and does not run optimizers, covariance construction,
posterior sampling, MCMC, counterfactuals, or Appendix-output replication.

## Route Matrix

| seed | route | material flags | committee effect | next action |
| --- | --- | --- | --- | --- |
| appendix_i_endogenous_qe_source_seed | source_anchor_projection_required_before_more_runtime | sig_l_floor;root_conflict;persistence_risk;material_cbl | Appendix I remains a source/model blocker unless an anchored finite candidate clears the pre-sampler cloud gate. | D353 should run a source-anchor projection screen for Appendix I roots plus sig_l floor and CBL guards; generic continuation is not legitimate. |
| appendix_k_extended_1983q1_2019q4 | continue_only_with_tight_source_guards | root_gap_guard;persistence_risk;material_cbl | Appendix K is not yet a final blocker; it has a plausible source-backed continuation route but remains pre-covariance. | D353 may run targeted K continuation only with published-root anchor bands, root-gap guard, persistence guard, and CBL/QE source ledger. |

## Root-Anchor Check

| seed | root family | D350 roots | published anchor | sorted L1 distance | classification |
| --- | --- | --- | --- | --- | --- |
| appendix_i_endogenous_qe_source_seed | bond | 0.992555, 0.603588 | 0.883, 0.899 | 0.372967 | far_from_published_anchor_and_near_unit_guard |
| appendix_i_endogenous_qe_source_seed | capital | 0.986867, 0.636558 | 0.891, 0.872 | 0.331309 | far_from_published_anchor_and_near_unit_guard |
| appendix_k_extended_1983q1_2019q4 | bond | 0.873332, 0.869801 | 0.896, 0.892 | 0.0448667 | near_anchor_but_nearly_repeated_roots |
| appendix_k_extended_1983q1_2019q4 | capital | 0.878325, 0.865566 | 0.899, 0.886 | 0.0411096 | near_published_anchor |

## Material Active Dimensions

- `appendix_i_endogenous_qe_source_seed` `sig_cbl`: `material_cbl_qe_source_sensitive`; value `0.18452335990690177`; cloud `plus` gain `2.4404928345657027`; issues `cbl_qe_source_sensitive_dimension;material_cloud_gain`.
- `appendix_k_extended_1983q1_2019q4` `sig_cbl`: `material_cbl_qe_source_sensitive`; value `0.1820690589780275`; cloud `plus` gain `2.473508425157206`; issues `cbl_qe_source_sensitive_dimension;material_cloud_gain`.
- `appendix_k_extended_1983q1_2019q4` `rho_i`: `persistence_boundary_risk`; value `0.9070080874881061`; cloud `plus` gain `2.28952306467977`; issues `far_from_yaml_prior_center;high_persistence;improving_direction_pushes_persistence_up`.
- `appendix_k_extended_1983q1_2019q4` `rho_u`: `ordinary_unresolved_interior_dimension`; value `0.8174999999999941`; cloud `plus` gain `1.2649118891047237`; issues ``.

## Artifacts

- Parameter classifier: `run/d352_parameter_plausibility.tsv`
- Root-anchor distances: `run/d352_root_anchor_distance.tsv`
- Route matrix: `run/d352_route_matrix.tsv`
- JSON result: `run/d352_appendix_ik_source_plausibility_result.json`

## Nonclaims

- No Appendix I/K posterior mode, covariance, sampler readiness, table/figure
  replication, final BGS replication, paper-error claim, or committee
  submission readiness is certified.
