# D400 Appendix L Hybrid Jump-Companion Result

Date: 2026-07-04 HKT

Verdict:

```text
D400_APPENDIX_L_HYBRID_COMPANION_SETUP_PASS_NOMINATED
```

D400 tested source-led hybrid jump companions after D399 localized the BK sign
flip to the introduction of `bm(-1)`. The companion rationale table is in
`run/d400_jump_companion_rationale.tsv`, the variant matrix is in
`run/d400_variant_matrix.tsv`, and bounded pydsge parse/setup diagnostics are
in `run/d400_parse_setup_table.tsv`.

Baseline setup status: pass.

Passing repair variants: d400_v2_forward_rp_qp, d400_v5_forward_bbp.

Best absolute BK gap: 1.

Best BK-gap candidates: d400_v0_dynamic_replay, d400_v1_forward_qp_return, d400_v3_forward_nup, d400_v6_current_spread, d400_v7_private_over_long_bond, d400_v8_current_rp_borrower_euler.

Next frontier: D401 bounded finite loglike/mechanics preflight for first passing D400 variant.

Nonclaims: D400 is parser/setup mechanics only. It does not establish exact
Appendix L code, likelihood validity, posterior convergence, Table L/Figure
L.21 replication, paper error, or final BGS completion.
