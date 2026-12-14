# D399 Appendix L Lead-Lag Incidence Audit Result

Date: 2026-07-04 HKT

Verdict:

```text
D399_BM_LAG_INTRODUCTION_FLIPS_BK_SIGN
```

D399 compared the D398 static one-root-short candidate with the dynamic
one-root-opposite candidate and related timing variants. The Appendix L
equation inventory is in `run/d399_appendix_l_equation_inventory.tsv`, the
variable lead-lag incidence table is in
`run/d399_variable_lead_lag_incidence.tsv`, the static/dynamic diff is in
`run/d399_static_dynamic_changed_rows.tsv`, and the BK summary is in
`run/d399_bk_gap_summary.tsv`.

Static lagged Appendix L variables: bbp, cm, qp.

Dynamic lagged Appendix L variables: bbp, bm, cm, qp.

Newly lagged variables in dynamic candidate: bm.

Static forward Appendix L variables: cm, lm, rp.

Dynamic forward Appendix L variables: cm, lm, rp.

Newly forward variables in dynamic candidate: none.

Next frontier: D400 test source-led hybrid closure preserving bm lag while adding one forward/private-loan jump companion.

Nonclaims: D399 is an incidence audit only. It does not establish exact Appendix
L code, likelihood validity, posterior convergence, Table L/Figure L.21
replication, paper error, or final BGS completion.
