# D82 Gap Ledger

Date: 2026-06-23

| gap | D82 evidence | status | next action |
| --- | --- | --- | --- |
| `lambda_CBL=0` runnable current-code candidate | `d82a0m` parser return `0`, Dynare return `-11`, no mode file; `d82a0r` warm-start replay also return `-11`, no `results.mat` | blocked | build a source-backed paper-zero-effect node around `NU_CBL` before more runtime |
| `lambda_CBL=0.149` restricted candidate | `d82b149m` mode/covariance finite/PD with 45 parameters, `hh=2025/2025`, Cholesky pass | open but runnable | keep as current runnable restricted candidate |
| posterior convergence | `d82b149mh` two MH400 chain files finite, but split R-hat max `4.1873`, all 45 parameters above 1.1 | not established | do not run economic analysis; tune/lengthen only after candidate set is comparable |
| fair two-candidate comparison | zero candidate fails before mode/covariance while 0.149 passes | blocked | decide whether to reject current-code zero or author a paper-zero-effect variant |
| clone return `-11` fragility | fresh clones return `-11` even when some artifacts are written; D76/D77 inherited runs are cleaner for 0.149 | unresolved engineering issue | debug only if needed for formal appendix or reproducible new-clone gate |
| economic analysis | posterior gate not passed and candidate symmetry absent | blocked | no shock/counterfactual/economic interpretation yet |

Current verdict:

```text
D82_CODE_MODE_COVARIANCE_GATE_BLOCKED
```
