# D76 Gap Ledger

Date: 2026-06-23

## Closed Or Narrowed In D76

| gap | D76 status | evidence |
| --- | --- | --- |
| D75-D might be Dynare-only | closed | restricted pydsge YAML has 45 priors and complete projected-mode vector |
| D75-D row mapping unclear | closed | 54 source priors minus exact 9 fixed/deferred rows equals 45 active rows |
| D75-D pydsge setup unknown | closed | pydsge setup, 187-row data, 11 observables, finite components, and 4/4 finite prior draws |
| D75-D objective bridge unknown | narrowed strongly | matched-H Dynare no-MCMC objective differs from pydsge `lprob` by about 2.01; likelihood residual about 0.24 |
| D75-D matched code package missing | narrowed | package-local `d76_d75d_matchedH_replay.mod` runs with 45 estimated dimensions |

## Remaining Blockers

| blocker | status after D76 | next legitimate action |
| --- | --- | --- |
| active `lamb_cbl` | still blocked | keep as boundary/identification blocker unless a new source/code parameterization is derived |
| full 54-row surface | still blocked | D75-D is a 45-row restricted surface; any 54-row restoration must be source-backed and not blind optimizer branching |
| posterior convergence | still blocked | needs a separate bounded posterior protocol starting from D75-D, with explicit stop rules and no overclaiming |
| shock/counterfactual replication | still blocked | needs posterior/convergence evidence plus exact target figure/variable definitions and authorization |
| unique final BGS truth | still unsupported | report D75-D as leading restricted candidate, not the unique true BGS model |

## Next Frontier

```text
D77_LEADING_D75D_CANDIDATE_CONSOLIDATION_AND_POSTERIOR_PREFLIGHT_BOUNDARY
```

D77 should consolidate D75-D as the current leading restricted matched
candidate, compare it against D63/D64/D74 in a single candidate table, and
design/run only bounded posterior-readiness diagnostics that do not cross into
unbounded MCMC or shock/counterfactual work.
