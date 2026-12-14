# D149 Gap Ledger Update

| gap | D149 status | next action |
| --- | --- | --- |
| parameter-state correctness | audited; legacy no-set-par paths demoted if they diverge from explicit-set-par paths | rerun any retained finite candidate under explicit parameter state |
| extraction reproducibility | see D149 Kalman reproducibility table | exact blocker or reproducible branch determines next extraction policy |
| source-faithful extraction | TEnKF/default preflight attempted | if blocked, localize TEnKF/NPAS error; if finite, expand ranked-draw sample |
| counterfactual replication | still blocked unless source-faithful extraction plus corrected simulation pass | no final mask results yet |
