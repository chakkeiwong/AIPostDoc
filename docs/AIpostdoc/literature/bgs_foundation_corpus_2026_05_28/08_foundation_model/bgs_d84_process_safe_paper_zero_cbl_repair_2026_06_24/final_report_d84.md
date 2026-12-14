# BGS D84 Process-Safe Paper-Zero CBL Repair Report

Date: 2026-06-24

Verdict:

```text
D84_PAPER_ZERO_MODE_PASS_REPLAY_BLOCKED_EXACT
D84B_REPLAY_SAVE_PROBE_BLOCKED
```

## Senior-PI Summary

D84 fixed the D83-D86 failure that made H2/H3 look unrunnable. The earlier
generated `.mod` files accidentally put `x_bar` on the same commented line as
`NU_CBL = 0`, and the runtime wrapper did not cleanly control Octave child
processes. D84 used newline-safe package-local generation plus a process-group
safe runner.

Result: both paper-zero candidates now parse and write finite/positive-definite
mode/covariance artifacts.

- H2: `lamb_cbl=0`, `NU_CBL=0`, lagged CBL net-worth cashflow retained.
- H3: `lamb_cbl=0`, `NU_CBL=0`, lagged CBL net-worth cashflow removed.

The remaining blocker is narrower. H2 and H3 matched replay both print posterior
tables and Laplace log data density, then exit with return code `-11` before
writing a standard `*_results.mat`. A D84B manual-save probe also fails to reach
the post-estimation marker, so the phase cannot honestly promote either variant
to the posterior/economic comparison gate yet.

## Why This Matters

D83-D86 left open whether the paper-zero candidates were substantive model
failures or generated-code/runtime failures. D84 shows that they are not blocked
at the mode/covariance level. The paper-zero CBL variants are viable enough to
produce finite 45-parameter modes with Cholesky-pass covariance. The comparison
against the D75-D/D76/D77 `lamb_cbl=0.149` candidate is now blocked specifically
by replay artifact finalization, not by lack of a candidate mode.

## Source And Comparator

Positive anchor from D76:

| quantity | value |
| --- | ---: |
| `lamb_cbl` | `0.149` |
| `NU_CBL` | `0.74106106027890639` |
| `lamb_cbl + NU_CBL` | `0.89006106027890641` |
| lagged CBL net-worth coefficient | `0.061965401676048734` |

Source-backed D84 variants:

| node | CBL interpretation | generated preflight |
| --- | --- | --- |
| H2 | zero contemporaneous incentive coefficient by setting `lamb_cbl=0`, `NU_CBL=0`; retain lagged CBL net-worth cashflow | pass |
| H3 | zero contemporaneous incentive coefficient and remove lagged CBL net-worth cashflow | pass |

The preflight verified `NU_CBL` and `x_bar` are on separate lines, `#DYN_NU_CBL`
and `#DYN_x_bar` are on separate lines, and the H2/H3 lagged-cashflow status
matches the declared node.

## Runtime Results

| variant | mode artifact | finite/PD covariance | mode `fval` | replay result | MH |
| --- | --- | --- | ---: | --- | --- |
| H2 total incentive zero | yes | pass, `2025/2025`, Cholesky pass | `1040.3984062147467` | prints Laplace `-1147.041462`, exits `-11`, no `results.mat` | skipped |
| H3 full bank dynamics zero | yes | pass, `2025/2025`, Cholesky pass | `1040.67110328379` | prints Laplace `-1147.313441`, exits `-11`, no `results.mat` | skipped |

D84B appended a manual save after replay estimation. Neither H2 nor H3 reached
the post-estimation marker or manual save marker. This implies the crash/exit
occurs during or immediately after Dynare's `estimation` command and before
ordinary post-estimation `.mod` commands can run.

## Current Best Code Artifacts

| role | path |
| --- | --- |
| D84 plan | `docs/plans/bgs_d84_process_safe_paper_zero_cbl_repair_plan_2026_06_24.md` |
| D84 package | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d84_process_safe_paper_zero_cbl_repair_2026_06_24/` |
| process-safe runner | `run/d84_process_safe_paper_zero_cbl_repair.py` |
| replay-save probe | `run/d84b_replay_save_probe.py` |
| H2 mode `.mod` | `local_inputs/d84h2zincentm.mod` |
| H2 finite mode | `local_inputs/d84h2zincentm/Output/d84h2zincentm_mode.mat` |
| H3 mode `.mod` | `local_inputs/d84h3zfullm.mod` |
| H3 finite mode | `local_inputs/d84h3zfullm/Output/d84h3zfullm_mode.mat` |
| variant summary | `run/d84_process_safe_variant_summary.tsv` |
| D84B summary | `run/d84b_replay_save_probe_summary.tsv` |

## Remaining Blocker

The live blocker is:

```text
D84_REPLAY_RESULTS_MAT_SAVE_EXIT_MINUS_11_AFTER_LAPLACE_OUTPUT
```

It is not a senior-PI decision blocker yet. The next technical node should
investigate why D76 positive-anchor replay writes `results.mat` cleanly while
the D84 paper-zero replay variants print the same class of posterior/Laplace
output but exit `-11` before saving standard replay artifacts.

Concrete next checks:

1. Diff the D76 replay and D84 H2/H3 replay generated `.mod` files after
   normalizing names, data paths, mode paths, and CBL deltas.
2. Probe whether Dynare's results-save failure is tied to `M_.H`, output
   structure size, `oo_`, zero CBL parameters, or Octave save behavior.
3. Try a package-local replay variant that exactly mirrors D76's naming and
   mode-file convention while preserving H2/H3 CBL deltas.
4. Only if replay artifact gates pass, run bounded short MH mechanics.

## Nonclaims

D84 does not establish posterior convergence, economic comparison, shock or
counterfactual readiness, a QE headline, a full 54-row BGS model, final BGS
truth, or overall project completion.
