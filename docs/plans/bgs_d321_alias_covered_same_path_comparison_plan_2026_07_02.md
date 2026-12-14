# BGS D321 Alias-Covered Same-Path Comparison Plan

Date: 2026-07-02

## Phase Objective

Use D320's source/timing evidence to test whether D319's remaining six
`_lag` states can be treated as alias-covered pydsge memory states for the
purpose of comparing pydsge simulated paths with D319 Dynare/OccBin paths on
the selected active-lambda surface.

This is still a comparator diagnostic. It does not certify final BGS truth,
paper-error claims, structural QE/CBL effects, or posterior-grade replication.

## Entry Conditions

- D319 repaired the zero branch and produced finite zero, exact-name nonzero,
  and lag-aware nonzero Dynare/OccBin paths.
- D320 classified the unresolved `_lag` states as pydsge-generated state-space
  memory for variables with both leads and lags, all in `svv` and the transition
  input slice.
- D320 showed that each unresolved `_lag` initial value is numerically equal to
  its parent variable at the D286 initial state.

## Evidence Contract

Question: After alias-covering the six pydsge-generated `_lag` states, do the
D286 pydsge simulated paths and D319 Dynare/OccBin nonzero-init paths agree on
common variables closely enough to reopen an exact or accepted-approximation
same-object comparator?

Baseline/comparator:

- pydsge simulation from D286 `init`, `resid`, and `pars`;
- D319 `nonzero_exact_name` and `nonzero_lag_aware` Dynare/OccBin result files;
- D319 zero-init branch retained only as explanatory context.

Primary pass criterion:

- all six unresolved `_lag` states pass the alias coverage rule;
- pydsge simulation with D286 inputs is finite and flag-free or flags are
  explicitly recorded;
- at least 70 common pydsge/Dynare non-aux variables are compared;
- max and RMS absolute path differences are recorded for all common variables
  and headline variables;
- if a strict match is not achieved, write the exact remaining route:
  unit/scaling mismatch, timing mismatch, OBC algorithm mismatch, or source
  model mismatch.

Veto diagnostics:

- alias coverage fails for any unresolved `_lag` state;
- pydsge simulation fails or is nonfinite;
- D319 result files cannot be read;
- fewer than 70 common variables can be compared.

Explanatory diagnostics:

- pydsge vs Dynare common-variable coverage;
- largest variable-level max/RMS differences;
- headline differences for `y`, `c`, `i`, `Pi`, `rn`, `r`, `GDP`, `Cons`,
  `Inv`, `Infl`, `GZSpread`, and `CBL`;
- D319 zero versus nonzero binding counts and D321 pydsge flags.

Nonclaims even if this passes:

- no final BGS replication;
- no paper-error claim;
- no structural QE/CBL effect-size validation;
- no proof of identical pydsge and Dynare OBC algorithms beyond the tested
  surface/path;
- no posterior/convergence claim.

Artifacts:

- this plan;
- D321 runner;
- alias coverage table;
- pydsge simulation summary;
- path comparison table;
- headline comparison table;
- result JSON;
- phase result and senior-PI readout.

## Skeptical Plan Audit

Wrong-baseline risk: D286/D319 are restricted active-lambda artifacts, not the
full final BGS surface. Repair: D321 labels all results as selected-surface
diagnostics and preserves the final-surface authority blocker.

Proxy-metric risk: good path agreement on common variables would not prove the
published paper is correct or wrong. Repair: the pass criterion only reopens a
same-object comparator path; it does not close final scientific replication.

Hidden assumption: alias-equal initialization may not imply identical future
history treatment. Repair: D321 compares full pydsge simulated paths against
Dynare paths and records timing/algorithm mismatch if differences remain.

Environment mismatch: pydsge requires the historical Python 3.8 environment and
package-local numba cache directories. Repair: the runner sets those dirs and
records the interpreter.

Artifact risk: D319 result `.mat` files can be overwritten if branch identities
are wrong. Repair: D321 reads the branch-specific output directories created by
the repaired D319 runner.

Audit verdict: passed. The plan works backward from the exact-OBC comparator
gate and tests the next smallest discriminating artifact.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| D286 active-lambda NPZ | D286/D319/D320 | same selected extraction path | restricted, not full final surface | preserve final-surface blocker | restricted baseline |
| alias coverage rule | D320 source and one-step evidence | explains generated `_lag` states without duplicating Dynare vars | alias equality may only hold at t0 | full path comparison | hypothesis under test |
| common-variable comparison | pydsge `vv` and Dynare `M_.endo_names` | safest shared surface without generated aux mapping | scaling/observable differences remain | variable-level table | diagnostic |
| strict tolerance 1e-6 and explanatory tolerance 1e-2 | numerical comparator convention | separates exact from approximate agreement | too strict for different solvers/scales | report both strict and loose counts | diagnostic |
| D319 nonzero branches | D319 repaired runner | branch-specific finite Dynare paths already available | not exact if state history incomplete | compare both exact-name and lag-aware | comparator candidates |

## Command

```bash
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d321_alias_covered_same_path_comparison_2026_07_02/run/d321_alias_covered_same_path_comparison.py
```

## Stop Conditions

- Stop with blocker if alias coverage fails.
- Stop with blocker if pydsge simulation or D319 result reading fails.
- Stop with blocker if common-variable coverage is too thin.
- Otherwise write a resolved-or-blocked D321 result and carry the next exact
  comparator target forward.
