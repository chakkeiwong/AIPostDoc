# D397 Appendix L BK Source-Closure Localizer Result

Date: 2026-07-04 HKT

Verdict:

```text
D397_APPENDIX_L_SOURCE_CLOSURE_REMAINS_ONE_ROOT_SHORT
```

D397 reran the baseline comparator and source-led Appendix L closure variants.
The closure anchors are in `run/d397_source_closure_anchor_table.tsv`, the
variant matrix is in `run/d397_variant_matrix.tsv`, and bounded pydsge
parse/setup diagnostics are in `run/d397_parse_setup_table.tsv`.

Baseline setup status: pass.

Passing repair variants: none.

Best absolute BK gap: 1.

Best BK-gap candidates: d397_v1_bank_stock_closure, d397_v2_bank_stock_plus_lambda_order, d397_v3_bank_stock_mu_scaling, d397_v5_bank_stock_baa_over_long_bond, d397_v9_nup_definition.

Next frontier: create D398 focused single-root closure node from best D397 variants.

Nonclaims: D397 is parser/setup mechanics only. It does not establish exact
Appendix L code, likelihood validity, posterior convergence, Table L/Figure
L.21 replication, paper error, or final BGS completion.
