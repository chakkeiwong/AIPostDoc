# D398 Appendix L Single-Root Closure Result

Date: 2026-07-04 HKT

Verdict:

```text
D398_APPENDIX_L_SINGLE_ROOT_REMAINS_BLOCKED
```

D398 tested borrower-debt/private-loan stock closures against the D397 one-root
Appendix L family. The closure table is in
`run/d398_borrower_stock_closure_table.tsv`, the variant matrix is in
`run/d398_variant_matrix.tsv`, and bounded pydsge parse/setup diagnostics are
in `run/d398_parse_setup_table.tsv`.

Baseline setup status: pass.

Passing repair variants: none.

Best absolute BK gap: 1.

Best BK-gap candidates: d398_v0_d397_v1_replay, d398_v1_dynamic_borrower_budget, d398_v2_bbp_lag_market_clearing, d398_v3_dynamic_budget_bbp_lag, d398_v4_bm_timing_in_bank_laws, d398_v5_dynamic_budget_bm_timing, d398_v9_asset_budget_identity, d398_v10_mu_scaling_dynamic_budget, d398_v11_baa_long_bond_dynamic_budget.

Next frontier: audit source/YAML lead-lag incidence and pydsge state classification before more variants.

Nonclaims: D398 is parser/setup mechanics only. It does not establish exact
Appendix L code, likelihood validity, posterior convergence, Table L/Figure
L.21 replication, paper error, or final BGS completion.
