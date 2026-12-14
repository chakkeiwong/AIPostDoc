# D14 Input Manifest

Date: 2026-06-18

| input | role |
| --- | --- |
| `../bgs_cand_l64a_l68a_eq8a_d13_financial_block_scale_sign_source_audit_2026_06_18/d13_financial_block_scale_sign_source_audit_result.md` | D13 source/scale classification |
| `../bgs_cand_l64a_l68a_eq8a_d10_occbin_shock_size_regime_sanity_ladder_2026_06_18/run/*/Output/*_results.mat` | D10 saved shock ladder results |
| `../bgs_cand_l64a_l68a_eq8a_d10_occbin_shock_size_regime_sanity_ladder_2026_06_18/run/ladder_results.tsv` | D10 regime/binding summary |
| `../bgs_cand_l64a_l68a_eq8a_d11_occbin_horizon_near_threshold_robustness_2026_06_18/run/*h32/Output/*_results.mat` | D11 horizon-32 near-threshold saved results |
| `../bgs_cand_l64a_l68a_eq8a_d11_occbin_horizon_near_threshold_robustness_2026_06_18/run/near_threshold_horizon_results.tsv` | D11 regime/binding summary |
| `../../../03_code_and_replication_sources/bgs_rnk_exo.yaml` | `sig_r=0.3` source witness |

## Extracted Variables

```text
mu
nu_k
lamb_k
n
nn
lev
rd
rk
q
rn
r
```

## Shock Scale

D14 reports `sigma_multiple = abs(shock) / 0.3`, using YAML `sig_r=0.3`.

