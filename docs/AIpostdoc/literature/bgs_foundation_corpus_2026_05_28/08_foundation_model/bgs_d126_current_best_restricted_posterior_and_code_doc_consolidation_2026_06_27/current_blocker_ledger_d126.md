# D126 Current Blocker Ledger

Date: 2026-06-27

## Updated Blocker Status

| blocker | D114 status | D126 update | final-code/doc consequence | next legitimate action |
| --- | --- | --- | --- | --- |
| restricted posterior protocol | blocked by insufficient posterior diagnostics | closed for the restricted fixed-low-`lamb_cbl` lane by D125 two long replicates | restricted candidate can now be reported with posterior diagnostics | consolidate in current report; do not rerun same posterior protocol unless a stronger-tau claim is required |
| posterior strong-tau/convergence | not established | D125 clears reportable floor but not strong floor; no broad posterior-convergence claim | no unrestricted posterior-moment, shock, or counterfactual claim | decide whether reportable restricted posterior is enough, or run a separate strong/convergence protocol |
| active `lamb_cbl` estimation | hard blocker | unchanged by D125; D118/D120 keep active-CBL repair outside main posterior lane | no fully active QE/CBL BGS model claim | pursue five-object CBL contract only if final target requires active-CBL restoration |
| full 54-row pydsge/Dynare surface | blocked | unchanged by D125, which is 45-dimensional restricted evidence | no full-54 posterior claim | source-backed row restoration only; no blind optimizer branching |
| nominal-policy/labor residual geometry | diagnostic-only | D125 posterior lane moved coherently despite watched geometry, but D125 does not solve model-design ambiguity | keep as watched residual/mixing concern | document in report; examine joint geometry only if it blocks final use |
| `mean_l` measurement ambiguity | active/watched | unchanged; D112 rejected blind `mean_l=0` freeze | labor measurement contract remains ambiguous | keep active/watched and document |
| pydsge-Dynare exact objective equivalence | not proven exactly | D74/D76 residuals remain small/accounted; D125 posterior is pydsge-side restricted evidence | report implementation matching with limits | only reopen if final report requires exact identity rather than bounded matching |
| shock/counterfactual replication | not authorized | unchanged; D125 is posterior diagnostics, not shock extraction | no BGS figure/counterfactual replication | requires explicit separate shock/counterfactual gate after deciding target family |
| final BGS truth claim | blocked | unchanged; D125 improves restricted candidate evidence only | final report must be resolved-or-blocked, not unique truth | write current-status report with exact nonclaims |

## Current Final-Gate Status

| final gate | status |
| --- | --- |
| runnable package-local code | pass for restricted/matched candidate families |
| finite mechanics | pass for prior finite-family lanes; D125 posterior is pydsge restricted evidence |
| restricted posterior reportable diagnostics | pass by D125 |
| active `lamb_cbl` | blocked |
| full 54-row surface | blocked |
| shock/counterfactual readiness | blocked/not authorized |
| final senior-PI-readable current report | complete for current-status consolidation; not overall BGS completion |

## Ledger Verdict

```text
D126_POSTERIOR_RUNTIME_BLOCKER_CLOSED_FOR_RESTRICTED_LANE_REMAINING_FINAL_BLOCKERS_PRESERVED
```
