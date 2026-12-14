# D354 Phase Result: Appendix K Source-Compatible Projection Repair

Date: 2026-07-02

Verdict: `D354_APPENDIX_K_SOURCE_COMPATIBLE_REPAIR_ACCEPTED`

D354 repairs D353's Appendix K false blocker by using a root-gap guard of
`0.003`, below the official Appendix K bond-root gap
of `0.004`. It reuses the D353/D349/D309 pydsge evaluation path. It does not
edit source YAML/data/model files and does not run covariance, posterior
sampling, MCMC, counterfactuals, or Appendix-output replication.

## Route Matrix

| seed | route | status | evidence | next action |
| --- | --- | --- | --- | --- |
| appendix_k_extended_1983q1_2019q4 | source_anchor_projection_blocked_no_finite_variant | blocked | no finite source-guard variant | preserve source/model blocker and integrate into committee report |

## Cloud Diagnostics

- No complete cloud diagnostics were produced.

## Artifacts

- Variant screen: `run/d354_k_projection_variant_screen.tsv`
- Cloud summary: `run/d354_k_projection_cloud_summary.tsv`
- Cloud rows: `run/d354_k_projection_cloud.tsv`
- Route matrix: `run/d354_k_route_matrix.tsv`
- JSON result: `run/d354_appendix_k_source_compatible_projection_result.json`

## Nonclaims

- No Appendix K posterior mode, covariance, sampler readiness, table/figure
  replication, final BGS replication, paper-error proof, or committee
  submission readiness is certified.
