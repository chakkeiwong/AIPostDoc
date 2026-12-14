# D34 CBL Financial-Channel Proxy Contract

Date: 2026-06-18

## Purpose

D34 can only reuse D21 CBL-shock rows as local mechanism evidence if the
measurement and financial-channel proxy expectations are declared before
scoring. The proxy variables are not treated as CBL policy validation.

## Measurement Expectations

For a direct positive `e_cbl = +0.25` shock:

| variable | expected local movement |
| --- | --- |
| `cbl_p1` | positive |
| `qe_all_p1` | positive, one-for-one with `cbl_p1` because `qe_all = eps_qe_b_GDP + eps_qe_k_GDP + cbl` |
| `eps_qe_b_GDP_p1` | numerically zero |
| `eps_qe_k_GDP_p1` | numerically zero |

For a direct negative `e_cbl = -0.25` shock, the signs reverse for `cbl_p1`
and `qe_all_p1`, while both QE variables remain numerically zero.

The numerical-zero tolerance for this reuse audit is `1e-12`, because the D21
table reports exact zeros for the CBL/QE cross-contamination fields.

## Internal Financial-Channel Proxy Expectations

For a direct positive `e_cbl = +0.25` shock:

| proxy | expected local sign | status |
| --- | --- | --- |
| `mu_p1` | negative | internal financial-channel proxy only |
| `n_p1` | positive | internal financial-channel proxy only |
| `lev_p1` | positive | internal financial-channel proxy only |

For a direct negative `e_cbl = -0.25` shock, the signs reverse:

| proxy | expected local sign | status |
| --- | --- | --- |
| `mu_p1` | positive | internal financial-channel proxy only |
| `n_p1` | negative | internal financial-channel proxy only |
| `lev_p1` | negative | internal financial-channel proxy only |

## Non-Claims

Passing this contract supports only:

```text
COVERED_LOCAL_SIGN_MEASUREMENT_CHECK_PASSES
```

It does not validate the paper's CBL policy claims, macro effects, posterior
counterfactuals, pydsge semantics, branch truth, or final BGS model.

