# BGS D83-D86 Report: CBL Zero-Effect Repair Node

Date: 2026-06-23

## Executive Verdict

D83-D86 does not produce a final debugged BGS model.

It does resolve the immediate D82 question more sharply:

```text
verdict: D83_D86_ZERO_EFFECT_VARIANT_CODE_GATE_BLOCKED
```

The BGS paper's prose statement that `lambda_CBL=0` means liquidity injections
have no effect is not implemented by merely setting `lamb_cbl=0` in the current
code. The implemented model still has:

```text
(lamb_cbl + NU_CBL) * cbl
```

and the current positive-anchor D76 replay has:

```text
lamb_cbl = 0.149
NU_CBL = 0.74106106027890639
lamb_cbl + NU_CBL = 0.89006106027890641
lagged CBL net-worth coefficient = 0.061965401676048734
```

So the current code has two CBL channels:

1. contemporaneous incentive/loan-supply relaxation through
   `lamb_cbl + NU_CBL`;
2. lagged bank net-worth cashflow through `(R - RCBL) / Y * cbl(-1)`.

The source-faithful paper-zero candidates that actually remove the residual
liquidity effect do not clear the runnable code gate yet.

## What Was Tested

The D83 plan defined three zero-effect hypotheses.

| node | interpretation | D83 result |
| --- | --- | --- |
| H1 current-code zero | set `lamb_cbl=0`, retain `NU_CBL`, retain lagged CBL net-worth cashflow | parser passes; mode/covariance artifact exists and is finite/PD in this run; replay and fast replay still fail to write `results.mat`; not paper-zero-effect |
| H2 total incentive zero | set `lamb_cbl=0` and `NU_CBL=0`, retain lagged CBL net-worth cashflow | parser passes; finite initial objective prints; no mode file; fast replay writes no `results.mat` |
| H3 full bank-dynamics zero | set `lamb_cbl=0`, `NU_CBL=0`, and remove lagged CBL net-worth cashflow | parser passes; finite initial objective prints; no mode file; fast replay writes no `results.mat` |

## Main Scientific Interpretation

H1 is not the paper-zero-effect model.

It is mechanically interesting because this run found a finite/PD mode artifact:

```text
mode parameter count = 45
mode fval = 1051.5439719442645
Hessian finite count = 2025/2025
Cholesky = pass
MH200 mechanics values finite
```

But H1 leaves `NU_CBL` and the lagged CBL cashflow channel in place. It also
fails the replay/results artifact gate. Therefore H1 can be treated only as a
current-code zero sensitivity, not as the paper's "liquidity injections have no
effect" candidate.

H2 and H3 are the source-backed paper-zero candidates:

- H2 removes the residual contemporaneous incentive coefficient by setting
  `NU_CBL=0`.
- H3 additionally removes the lagged CBL bank net-worth cashflow.

Both currently block before a usable mode/replay artifact. That is the key
remaining blocker to a fair posterior/economic comparison between zero and the
positive `0.149` anchor.

## Runtime Evidence

Main bounded diagnostic:

```text
run/d83_d86_cbl_variant_diagnostics.py
run/d83_d86_cbl_variant_summary.tsv
run/d83_d86_cbl_variant_diagnostics_result.json
```

Fast replay diagnostic:

```text
run/d83_fast_replay_probe.py
run/d83_fast_replay_probe_summary.tsv
run/d83_fast_replay_probe_result.json
```

### Main Diagnostic Table

| variant | parser | Dynare | mode file | finite/PD | replay result |
| --- | ---: | ---: | --- | --- | --- |
| H1 current-code zero | 0 | -11 | yes | pass | no `results.mat` |
| H2 total incentive zero | 0 | 1 | no | fail | skipped by mode gate |
| H3 full bank-dynamics zero | 0 | 1 | no | fail | skipped by mode gate |

### Fast Replay Table

All three variants were replayed from the D75-D mode with no optimization.

| variant | parser | Dynare | `results.mat` |
| --- | ---: | ---: | --- |
| H1 current-code zero | 0 | -11 | missing |
| H2 total incentive zero | 0 | -11 | missing |
| H3 full bank-dynamics zero | 0 | -11 | missing |

This means the paper-zero variants do not yet have a clean code artifact even
when warm-started from the D75-D mode.

## Runtime-Control Note

The first D83 runner revealed an engineering issue: the Python timeout around
the Octave/Dynare child process did not reliably bound the child. H2 and H3
mode searches made real optimizer progress but needed manual termination after
they exceeded the intended supervision bound. This is not a scientific blocker
by itself, but the next debugging phase should use a process-group-safe runner,
for example `timeout` around the whole Octave command or a Python process-group
kill, before spending more long optimization time.

## Current Best Code State

The current best runnable restricted positive-anchor candidate remains the
D75-D/D76/D77 family:

| role | path |
| --- | --- |
| positive-anchor `.mod` | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d75_remaining_blocker_resolution_2026_06_23/local_inputs/d75d_joint.mod` |
| positive-anchor mode | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d75_remaining_blocker_resolution_2026_06_23/local_inputs/d75d_joint/Output/d75d_joint_mode.mat` |
| restricted pydsge mapping | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/local_inputs/bgs_rnk_exo_l68a_d75d_restricted.yaml` |
| D83 current-code zero mode sensitivity | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d83_d86_cbl_zero_effect_repair_and_final_audit_2026_06_23/local_inputs/d83h1zerom/Output/d83h1zerom_mode.mat` |
| D83 paper-zero H2 `.mod` | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d83_d86_cbl_zero_effect_repair_and_final_audit_2026_06_23/local_inputs/d83h2zincentm.mod` |
| D83 paper-zero H3 `.mod` | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d83_d86_cbl_zero_effect_repair_and_final_audit_2026_06_23/local_inputs/d83h3zfullm.mod` |

## Remaining Blockers

| blocker | status | next source-backed action |
| --- | --- | --- |
| paper-zero CBL runnable candidate | blocked | build a process-group-safe D84 runner and continue H2/H3 mode/replay repair |
| H1 current-code zero | sensitivity only | decide whether to keep as a non-paper-zero robustness node |
| `-11`/missing `results.mat` replay fragility | unresolved | inspect generated Dynare logs and wrapper behavior; avoid treating mode-only artifacts as posterior-ready |
| posterior comparison | blocked | no posterior comparison until at least one paper-zero candidate and `0.149` have comparable code gates |
| economic analysis and shock/counterfactuals | blocked | no economic analysis until posterior gates pass |
| final BGS truth | unsupported | still no full 54-row or unique BGS model claim |

## Recommended Next Step

Run a D84 process-control and paper-zero repair phase:

1. Replace the fragile runtime launcher with a process-group-safe bounded
   runner.
2. Start from H2 and H3, not blind new branches.
3. Diagnose why the paper-zero variants parse and print finite initial
   objectives but fail to write mode/replay artifacts.
4. If one paper-zero variant clears finite/PD mode plus replay, only then return
   to a symmetric posterior/economic comparison against the positive `0.149`
   anchor.

## Nonclaims

```text
No final debugged BGS model.
No full 54-parameter BGS model.
No active lamb_cbl estimation repair.
No posterior convergence.
No fair posterior/economic comparison between paper-zero and 0.149.
No shock extraction or counterfactual readiness.
No QE/CBL headline replication.
No source YAML/data/model edit.
```
