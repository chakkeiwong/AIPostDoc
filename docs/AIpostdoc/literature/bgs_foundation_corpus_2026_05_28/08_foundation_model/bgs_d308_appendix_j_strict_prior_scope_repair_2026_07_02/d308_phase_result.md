# D308 Phase Result: Appendix J Strict Prior-Scope Repair

Date: 2026-07-02

Verdict: `D308_APPENDIX_J_STRICT_PRIOR_SCOPE_REPAIR_PASS`

D308 repairs the D306 caveat by removing the intended Appendix-J-excluded
prior rows from the estimation block while retaining calibration values needed
to parse the local YAML. The strict seeds still remove the three Fed
balance-sheet observables from the data and observable list.

## Seed Results

- `appendix_j_strict_1983q1_2008q2`: setup `OK`, finite `OK`, priors `45`, removed-prior gate `True`, rows `102`.
- `appendix_j_strict_1983q1_2008q3`: setup `OK`, finite `OK`, priors `45`, removed-prior gate `True`, rows `103`.

## Data Windows

- `appendix_j_strict_1983q1_2008q2` data: `1983Q1`--`2008Q2`, rows `102`, dropped `CB_Bonds_10Y,CBL,CB_Loans`.
- `appendix_j_strict_1983q1_2008q3` data: `1983Q1`--`2008Q3`, rows `103`, dropped `CB_Bonds_10Y,CBL,CB_Loans`.

## Route Matrix

| gate | status | evidence | nonclaim | next action |
| --- | --- | --- | --- | --- |
| appendix_j_strict_1983q1_2008q2 | pass | rows=102 priors=45 remaining_removed_priors=[] lprob=-11468.649597922258 error= | finite strict seed is not Appendix J posterior/table/figure replication | if pass, remove D306 prior-scope caution and plan bounded mode/posterior frontier separately |
| appendix_j_strict_1983q1_2008q3 | pass | rows=103 priors=45 remaining_removed_priors=[] lprob=-11525.097466859736 error= | finite strict seed is not Appendix J posterior/table/figure replication | if pass, remove D306 prior-scope caution and plan bounded mode/posterior frontier separately |

These are still only seeds. They do not reproduce Appendix J posterior tables,
IRFs, or figures.
