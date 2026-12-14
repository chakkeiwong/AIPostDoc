# D127 Final Claim Gate Table

Date: 2026-06-27

## Claim-Class Decision

| possible final-report claim | current evidence | gate status | decision |
| --- | --- | --- | --- |
| Runnable restricted candidate exists | D75-D/D76 restricted candidate plus D74 matched finite-family Dynare artifacts | pass | may report |
| Restricted posterior has reportable diagnostics | D125 two independent `64 x 8192` restricted posterior replicates, finite, moving, tau-reportable, compatible | pass | may report |
| Restricted posterior has strong/convergence evidence | D125 tau-strong fails; no broad convergence proof | blocked | do not claim; optional future strong protocol |
| Active `lamb_cbl` is repaired | D118/D120 reject active `lamb_cbl` as ordinary main-lane parameter; five-object CBL contract unresolved | blocked | do not claim |
| Fully active 54-row BGS model exists | D125 is 45-dimensional restricted evidence | blocked | do not claim |
| Exact pydsge-Dynare identity is proven | D74/D76 matching residuals are small/accounted but exact identity remains unproven | limited | report bounded matching only |
| Shock extraction/counterfactual replication is ready | no authorization or posterior standard for shock/counterfactual runtime | blocked | do not claim |
| QE/CBL headline replication is established | active-CBL/full-54/shock/counterfactual gates blocked | blocked | do not claim |
| Unique final BGS truth | source paper ambiguity and active-CBL/full-54 blockers remain | blocked | do not claim |
| Honest restricted resolved-or-blocked final report | D74/D75-D/D76 code, D125 posterior evidence, D118/D120 blockers, D126 current-status consolidation | pass | draft now |

## Decision

```text
D127_FINAL_RESTRICTED_REPORT_AUTHORIZED_AND_DRAFTED_WITH_NONCLAIMS
```

The final report may be an honest restricted-candidate resolved-or-blocked
report. A stronger posterior/convergence protocol is not required for that
claim class. It would be required only if the report wants posterior moment,
economic, shock, counterfactual, QE/CBL headline, or unique-truth claims.

## Nonclaims

```text
No posterior strong/convergence claim.
No active lamb_cbl repair.
No fully active 54-row model.
No shock extraction.
No counterfactual readiness.
No QE/CBL headline replication.
No unique final BGS truth.
```
