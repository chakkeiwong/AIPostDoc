# Senior PI Readout: D81

Date: 2026-06-23

## Bottom Line

D81 did not choose between `lambda_CBL=0` and `lambda_CBL=0.149`. That choice
should wait for a fair two-candidate posterior and economic comparison.

What D81 did accomplish is useful: blockers 2-6 are no longer vague. The eight
non-`lamb_cbl` fixed rows have provenance; the D76 objective residual is
preserved and bounded; the D80 profile replay `-11` issue is quarantined; the
existing MH200 chain is confirmed as finite plumbing only; and shock/
counterfactual work now has a clear gate.

## What I Would Trust Today

| item | trust level |
| --- | --- |
| D75-D as current runnable restricted candidate | usable with restrictions |
| D76 pydsge-Dynare objective accounting | near match, not exact equivalence |
| D77 MH200 | mechanics/plumbing only |
| D80 profile logs | sensitivity evidence only |
| `lambda_CBL=0` vs `0.149` decision | not yet decided |

## Remaining Work Before Economic Claims

1. Build matched package-local candidates for `lambda_CBL=0` and `0.149`.
2. Apply the same fixed-row policy, data, observables, mode/covariance checks,
   chain budget, and diagnostics to both.
3. Run posterior diagnostics before any economic analysis.
4. Name exact BGS target figures, shocks, and comparison metrics before shock or
   counterfactual runtime.
5. Report either a candidate ranking or a blocked/nonidentified conclusion,
   without calling either result full BGS truth unless all gates pass.

## Current Readable Artifacts

| artifact | path |
| --- | --- |
| D81 phase result | `d81_phase_result.md` |
| D81 gap ledger | `d81_gap_ledger.md` |
| D81 final report | `final_report_d81.md` |
| D81 run manifest | `d81_run_manifest.md` |

## Recommended Next Frontier

```text
D82_TWO_CANDIDATE_LAMBDA_CBL_POSTERIOR_AND_ECONOMIC_COMPARISON
```

This should not be a one-candidate D75-D posterior. It should test both
`lambda_CBL=0` and `lambda_CBL=0.149`, then decide using posterior diagnostics
and economic implications.
