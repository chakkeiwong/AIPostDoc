# D306 Phase Result: Appendix J/K Sample-Variant Seeds

Date: 2026-07-02

Verdict: `D306_APPENDIX_J_K_SEED_PREFLIGHT_PASS`

D306 tests the next locally constructible Appendix I--L routes after Appendix
I's endogenous-QE source seed. Appendix J is treated as a stricter source
variant than the older no-CBL robustness branch: the official appendix says the
Fed balance-sheet shock processes and their observables are removed from the
estimation, while the purchase-process roots are fixed for later IRF work.
The pre-crisis end-date ambiguity is preserved by testing both the table-label
endpoint, 1983Q1--2008Q2, and the prose endpoint, 1983Q1--2008Q3. Appendix K
is tested as the benchmark model on the extended 1983Q1--2019Q4 sample.

## Seed Results

- `appendix_j_1983q1_2008q2`: setup `OK`, finite `OK`, rows `102`, priors `54`, observables `GDP,Cons,Inv,Lab,Infl,Wage,FFR,GZSpread`.
- `appendix_j_1983q1_2008q3`: setup `OK`, finite `OK`, rows `103`, priors `54`, observables `GDP,Cons,Inv,Lab,Infl,Wage,FFR,GZSpread`.
- `appendix_k_1983q1_2019q4`: setup `OK`, finite `OK`, rows `148`, priors `54`, observables `GDP,Cons,Inv,Lab,Infl,Wage,FFR,CB_Bonds_10Y,CBL,CB_Loans,GZSpread`.

## Data Windows

- `appendix_j_1983q1_2008q2` data: `1983Q1`--`2008Q2`, rows `102`, dropped columns `CB_Bonds_10Y,CBL,CB_Loans`.
- `appendix_j_1983q1_2008q3` data: `1983Q1`--`2008Q3`, rows `103`, dropped columns `CB_Bonds_10Y,CBL,CB_Loans`.
- `appendix_k_1983q1_2019q4` data: `1983Q1`--`2019Q4`, rows `148`, dropped columns `none`.

## Route Matrix

| gate | status | evidence | nonclaim | next action |
| --- | --- | --- | --- | --- |
| official_appendix_j_k_source_anchor | pass | official appendix text contains Appendix J/K prose, table anchors, and sample windows | source anchors do not provide posterior/output objects | use source anchors only to justify local seed construction |
| appendix_j_2008q2_seed | OK | rows=102 priors=54 lprob=-11444.086744736202 error= | finite setup is not Appendix J posterior/table/figure replication | if accepted, preserve as table-label endpoint seed before posterior frontier |
| appendix_j_2008q3_seed | OK | rows=103 priors=54 lprob=-11500.400138151566 error= | finite setup is not Appendix J posterior/table/figure replication | if accepted, preserve as prose endpoint seed before posterior frontier |
| appendix_k_extended_seed | OK | rows=148 priors=54 lprob=-35436.45157897981 error= | finite setup is not Appendix K posterior/table/figure replication | if accepted, plan bounded mode/posterior frontier separately |

These are not posterior results. They do not reproduce Appendix J/K parameter
tables, IRFs, or counterfactual figures. They only determine whether the J/K
routes have package-local pydsge seeds that can support a later bounded
mode/posterior plan.
