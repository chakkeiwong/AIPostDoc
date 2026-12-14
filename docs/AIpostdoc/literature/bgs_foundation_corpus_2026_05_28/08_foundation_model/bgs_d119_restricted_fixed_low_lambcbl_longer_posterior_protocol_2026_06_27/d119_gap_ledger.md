# D119 Gap Ledger

Date: 2026-06-27

| gap | D119 status | evidence | next action |
| --- | --- | --- | --- |
| restricted surface runtime coherence | narrowed | both `64 x 2048 x 45` runs finite/moving with acceptance `0.2313` and `0.2151` | preserve current restricted lane as main runtime candidate |
| posterior diagnostic tau budget | open blocker | min `nsteps/(50*tau)` is `0.1635` and `0.1362`, below `0.50` | D121 continuation or mixing repair |
| replicate compatibility | narrowed | worst watched spread/sd is `0.4400`, below `2.5` | keep as diagnostic in D121 |
| log-probability neighborhood | narrowed | best log-prob spread is `1.3725`, below `10.0` | keep as diagnostic in D121 |
| active `lamb_cbl` | open separate blocker | D120 found no source-backed active runtime branch yet | keep separate from main posterior lane |
| full 54-row surface | open blocker | D119 is restricted 45-dimensional lane only | do not claim full-BGS until separate restoration gate passes |
| shock/counterfactual replication | open blocker | no posterior validity gate passed | do not run until posterior/report gate and explicit authorization |
| final code/doc | open blocker | D119 blocked at tau report gate | D121 must either pass report gate or write exact blocked report |
