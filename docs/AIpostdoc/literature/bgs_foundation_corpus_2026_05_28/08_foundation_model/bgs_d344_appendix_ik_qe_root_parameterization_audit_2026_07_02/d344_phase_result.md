# D344 Phase Result: Appendix I/K QE Root Parameterization Audit

Date: 2026-07-02

Verdict: `D344_ROOT_PARAMETERIZATION_AUDIT_ACCEPTED`

D344 audited the D343/D341 Appendix I and Appendix K root-pair signal before
any further optimizer branching. It did not edit source YAML/data/model files
and did not run MCMC, covariance construction, counterfactuals, or Appendix
replication commands.

## Main Finding

The Appendix I/K root-pair problem is not a source formula error and not a
published-paper instruction to tie the roots. The YAML uses the standard AR(2)
root-to-coefficient mapping:

- `rho_qe_b1 : rootb1 + rootb2`;
- `rho_qe_b2 : -rootb1*rootb2`;
- `rho_qe_k1 : rootk1 + rootk2`;
- `rho_qe_k2 : -rootk1*rootk2`.

The issue is that the current package-local D341 Appendix I and K candidates
have collapsed onto repeated-root points near 0.59, where the root-to-coefficient
Jacobian determinant is zero. The official published tables instead report
high and distinct root means near 0.87--0.93.

## Evidence Table

| Seed | Pair | D341 center | Jacobian determinant | Published means | D344 classification |
| --- | --- | --- | --- | --- | --- |
| Appendix I | government-bond QE roots | `0.588859739912`, `0.588859739912` | `0` | `0.883`, `0.899` | `package_local_repeated_root_search_geometry_not_source_tie` |
| Appendix I | capital-QE roots | `0.589690550343`, `0.589690550343` | `0` | `0.891`, `0.872` | `package_local_repeated_root_search_geometry_not_source_tie` |
| Appendix K | government-bond QE roots | `0.587441247292`, `0.587441247292` | `0` | `0.896`, `0.892` | `package_local_repeated_root_search_geometry_not_source_tie` |
| Appendix K | capital-QE roots | `0.588508050131`, `0.588508050131` | `0` | `0.899`, `0.886` | `package_local_repeated_root_search_geometry_not_source_tie` |

## Artifact Manifest

- Script:
  `run/d344_appendix_ik_qe_root_parameterization_audit.py`
- Root geometry table:
  `run/d344_root_geometry_audit.tsv`
- Source-anchor table:
  `run/d344_source_anchor_table.tsv`
- Route recommendation table:
  `run/d344_route_recommendation.tsv`
- JSON result:
  `run/d344_appendix_ik_qe_root_parameterization_result.json`
- Node card:
  `node_cards/d344_node_001_qe_root_geometry.md`

## Decision

D344 authorizes a successor package-local Appendix I/K test using ordered or
asymmetric root initializations, preferably near published-table or YAML
calibration root levels. It explicitly does not authorize tying roots, blind
mode search, source YAML edits, or posterior/sampler launch.

## Committee Meaning

Appendix I/K remain pre-sampler. The blocker is now more precise: current
package-local candidates are stuck at repeated-root search geometry despite
source and published evidence for distinct high roots.

## Nonclaims

- No Appendix I/K posterior mode, covariance, or sampler readiness is certified.
- No Appendix I/K table, figure, or same-object published-result replication is
  certified.
- No final BGS replication or paper-error claim is made.
- No OBC/effect-size boundary is changed.
