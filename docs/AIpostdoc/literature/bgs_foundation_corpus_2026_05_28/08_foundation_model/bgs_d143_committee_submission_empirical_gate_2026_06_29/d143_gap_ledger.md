# D143 Gap Ledger

Date: 2026-06-29

| gap | status after D143 | evidence | next action |
| --- | --- | --- | --- |
| restricted posterior moments | narrowed | D143 posterior audit passes moment-table diagnostics for 45 parameters | report as restricted B16 diagnostic table only |
| pydsge-Dynare broader bridge | blocked | `phi_y` posterior support violates Dynare lower bound for 12.85% of draws | reconcile prior bounds or bridge Dynare-admissible draws only |
| independent counterfactual | blocked but narrowed | extraction succeeds for one draw; baseline simulation nonfinite | D144 finite-location dump and simulation stability repair |
| synthetic correctness | missing | no known-truth recovery artifact found for B16 | design after finite simulation stability is repaired |
| active `lamb_cbl` | unresolved | D120 source-blocks ordinary interior active `lamb_cbl` | decide whether restricted target is enough or pursue H2/H6/H7 derivation |
| committee report | blocked | D142 lacks publication-grade empirical/code gates | integrate D143 only as gap/evidence update, not final submission |

