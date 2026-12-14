# DATA-SG300-168: Covariance Source Map

Date: 2026-05-20
Operation id: `OP-168`
Selected node: `DATA-SOLVED-STATE-MANIFEST-03`
Primary node: `DATA-SG300-OBS`
Operation type: `data_measurement_contract_operation`
Target chapter: Data, measurement, and likelihood boundary
Review target: `chapter_package`

## Research Question

What covariance information is locally present in the BGS YAML, and what does it certify?

## YAML Covariance Rows

The BGS YAML covariance block maps shocks to standard-deviation parameters
(`bgs_rnk_exo.yaml:296-307`):

| Shock | Parameter |
| --- | --- |
| `e_z` | `sig_z` |
| `e_u` | `sig_u` |
| `e_g` | `sig_g` |
| `e_i` | `sig_i` |
| `e_r` | `sig_r` |
| `e_p` | `sig_p` |
| `e_w` | `sig_w` |
| `e_lk` | `sig_lk` |
| `e_qe_b` | `sig_qe_b` |
| `e_qe_k` | `sig_qe_k` |
| `e_cbl` | `sig_cbl` |

## Claim Delta

The YAML supplies a shock covariance parameterization, not a measurement-error covariance or a
filter-ready covariance object. This distinction matters because pydsge `obs`/`o_func` accept
optional covariance inputs for intervals, while estimation/filter readiness needs a full state-space
and covariance contract.

## Blocked Promotion

`covariances:` rows can support a diagnostic shock-covariance inventory badge. They do not promote
likelihood readiness, measurement covariance readiness, or posterior/MCMC readiness.
