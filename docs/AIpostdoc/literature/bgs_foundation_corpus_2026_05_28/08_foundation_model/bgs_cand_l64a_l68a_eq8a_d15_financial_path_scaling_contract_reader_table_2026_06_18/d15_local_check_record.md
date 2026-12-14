# D15 Local Check Record

Date: 2026-06-18

| check | status | evidence |
| --- | --- | --- |
| D15 plan exists | PASS | `docs/plans/bgs_cand_l64a_l68a_eq8a_d15_financial_path_scaling_contract_reader_table_plan_2026_06_18.md` |
| master row active before close | PASS | row `0.859DC` was active before D15 close. |
| scaling contract exists | PASS | `financial_path_scaling_contract.md` |
| D12 reader table exists | PASS | `run/d12_reader_scaled_path_table.tsv` |
| D12 reader table has four representative rows | PASS | rows `m140`, `m145`, `m150`, and `m175`. |
| shock sigma multiples included | PASS | table reports multiples relative to `sig_r=0.3`. |
| binding counts included | PASS | table reports `0`, `1`, `1`, and `3` for `m140`, `m145`, `m150`, and `m175`. |
| per-shock ratios included | PASS | `mu_per_abs_shock`, `n_per_abs_shock`, and `lev_per_abs_shock` present. |
| no new runtime | PASS | D15 only used saved D12-D14 tables. |
| no YAML/source `.mod` edit | PASS | D15 did not edit source YAML or source model files. |
| nonclaims preserved | PASS | D15 result and close record preserve required no-claim list. |

Verdict:

```text
LOCAL_CHECK_PASS_D15_FINANCIAL_PATH_SCALING_CONTRACT_READER_TABLE_WITH_LIMITS
```
