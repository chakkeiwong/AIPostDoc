# D56F-NODE-002 Partial Optimizer Warm-Start Repair

Date: 2026-06-20

## Discovery Source

| field | value |
| --- | --- |
| artifact/source inspected | `run/logs/d56f_dynamic_mode5_dynare_stdout.log`, `run/logs/d56f_dynamic_freeze_both_mode5_dynare_stdout.log` |
| exact anchor | Both dynamic mode-5 runs timed out after real objective progress and before a completed `_mode.mat` was written. |
| plan rung | `D56F-G` in `docs/plans/bgs_d56f_parafunc_dynamic_recompute_and_full_surface_debug_plan_2026_06_20.md` |

## Node

| field | value |
| --- | --- |
| node title | Use partial optimizer vectors as package-local warm starts for bounded Dynare mode/covariance gates. |
| affected area | Dynare optimization completion and `_mode.mat` save boundary after dynamic parafunc bridge repair. |
| why it matters | D56F repaired dynamic recomputation enough for parser/likelihood execution, but both cold-start mode runs timed out before saving a mode file. The logs contain named optimizer parameter values, so restarting from those values is a legitimate completion repair rather than another blind run from prior means. |
| smallest diagnostic | Build full 52-parameter and reduced 50-parameter warm-start `.mat` files from the captured logs, parser-check warm-started `.mod` variants, then run the reduced dynamic `freeze_both` warm-start mode gate first. |
| success condition | A completed Dynare `_mode.mat` from the warm-started run has finite `xparam1`, finite `hh`, and Cholesky-positive `hh`. |
| failure condition | Warm-started mode still times out or produces nonfinite/non-PD covariance, in which case the blocker becomes optimization/identification rather than parser or missing-start-file mechanics. |

## Disposition

```text
APPROVE_EXPAND_NOW_WITHIN_D56F
```

This branch is within the user-authorized D56F debugging envelope. It is
package-local, does not edit source model/data/YAML files, and directly tests a
save-mode/completion repair after observed timeout evidence.

## Boundary

The generated warm-start files are not final mode/covariance artifacts. Their
diagonal `hh` entries are initialization scaffolding only. Full or reduced
surface success requires a newly written Dynare `_mode.mat` from a bounded
mode/covariance run.

## Non-Claims

This node does not authorize source edits, unbounded MCMC/posterior inference,
shock extraction, counterfactuals, pydsge-Dynare equivalence claims, branch
truth, or final BGS model claims.
