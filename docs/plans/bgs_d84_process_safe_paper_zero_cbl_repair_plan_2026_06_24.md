# BGS D84 Process-Safe Paper-Zero CBL Repair Plan

Date: 2026-06-24

Status: authorized continuation after D83-D86. This is a phase plan for the
pending master-program row `0.859ET-W10`.

## Objective

Work backward from the current final endpoint:

```text
final endpoint = package-local runnable BGS candidate code plus a senior-PI-readable
audited report, or an exact resolved/blocked report with source-backed blockers.
```

D84's narrower objective is to repair the H2/H3 paper-zero CBL variants from
D83-D86 using process-group-safe Dynare execution and source-backed code deltas.
It must decide whether H2 or H3 can clear the comparable code gate against the
D75-D/D76/D77 `lamb_cbl=0.149` candidate.

## Entry Conditions

| condition | status |
| --- | --- |
| D75-D positive anchor | satisfied; finite/PD 45-row restricted candidate at `lamb_cbl=0.149` |
| D76 matched-H replay bridge | satisfied for the positive anchor with known objective-accounting residuals |
| D77 short mechanics | satisfied as mechanics only, not convergence |
| D82 current-code zero | blocked; mechanical `lamb_cbl=0` failed runnable/replay gates and is not paper-zero-effect |
| D83-D86 source/code audit | satisfied; H2 and H3 are the paper-zero candidates, H1 is sensitivity only |
| D83-D86 runtime diagnosis | active; H2/H3 logs show malformed `NU_CBL` patch left `x_bar` uninitialized and wrapper timeout/termination prevented reliable artifact closure |

## Evidence Contract

| field | contract |
| --- | --- |
| scientific/engineering question | Can the source-backed paper-zero H2 or H3 CBL interpretation be represented by package-local Dynare code that clears a comparable mode/replay/mechanics gate? |
| baseline/comparator | D75-D/D76/D77 restricted `lamb_cbl=0.149` candidate; D83 H2/H3 failed variants as negative runtime evidence |
| primary pass criterion | At least one H2/H3 variant parses, writes a mode artifact with finite parameters and positive-definite covariance, and either writes a matched replay `results.mat` or records a narrowly justified alternative replay blocker |
| veto diagnostics | malformed generated `.mod`; uninitialized steady-state parameter caused by patching; process timeout without clean kill; parser failure; no mode artifact; nonfinite or non-PD covariance; replay artifact absence without exact log diagnosis; source YAML/data/model edits |
| explanatory diagnostics | initial objective, optimizer termination, stderr warning classification, mode Hessian/cholesky status, replay `M_.H` dimensions and CBL coefficient accounting, short MH mechanics if replay passes |
| what will not be concluded | no final BGS truth, no posterior convergence, no economic comparison, no shock/counterfactual or QE headline, no overall project completion |
| preserving artifact | D84 package under the BGS foundation corpus, runtime JSON/TSV summaries, node cards, final report/PDF, and master-program update |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| H2/H3 only | D83-D86 source/code audit | these are the only source-backed paper-zero nodes; H1 is sensitivity only | missing a new legitimate node | inspect D83 node card and final report before runtime | reviewed default |
| D75-D/D76/D77 infrastructure | D75-D through D77 successful restricted code path | gives comparable fixed-row/data/observable baseline | inherited restrictions may not be full BGS | report all restrictions and nonclaims | baseline |
| newline-safe patching | D83 stderr and `.mod` inspection | D83 regex consumed newline and commented out `x_bar` | hidden uninitialized parameter or asymmetric variant | preflight grep for `NU_CBL` and `x_bar` on separate lines | required repair |
| process-group-safe timeout | D83 termination evidence | Python timeout did not robustly control Octave children | orphaned or prematurely killed child; artifact ambiguity | runner uses `start_new_session=True` and `os.killpg` on timeout | required repair |
| mode_compute=4 first | D75-D successful mode path | closest runnable mode procedure | expensive and may still timeout | bounded timeout plus log classification | baseline diagnostic |
| replay before MH | D76/D77 contract | MH mechanics requires a valid mode/replay artifact | running MH on bad mode wastes runtime | gate on mode finite/PD first | required gate |

## Skeptical Plan Audit

| risk | audit verdict |
| --- | --- |
| wrong baseline | D84 does not invent a new BGS model; it starts from D75-D/D76/D77 because that is the closest runnable restricted candidate. |
| proxy metric overclaiming | A mode or short MH chain can certify only code/mechanics readiness, not posterior or economic validity. |
| missing stop conditions | Stop only if all H2/H3 source-backed nodes reach exact blockers or a senior-PI boundary. A single failed run is not enough if the next source-backed diagnostic is obvious. |
| unfair comparison | H2/H3 inherit D75-D/D76/D77 data, restrictions, and estimation surface except for declared CBL deltas. |
| hidden assumption | The paper-zero claim has two channels: contemporaneous incentive and lagged CBL cashflow. D84 keeps H2/H3 separate. |
| stale context | D84 explicitly follows master row W10 and the D83-D86 report; it is not a fresh pydsge detour. |
| artifact not answering question | Governance-only artifacts do not count. The runtime summary must show mode/replay/mechanics gates or exact code-level blockers. |

Verdict:

```text
D84_PLAN_AUDITED_AUTHORIZED_FOR_PROCESS_SAFE_H2_H3_REPAIR
```

## Execution Ladder

1. Create D84 package-local copies and manifests.
2. Patch the H2/H3 `.mod` generation logic so `NU_CBL = 0` never consumes the
   following `x_bar` assignment and `#DYN_NU_CBL = 0` stays separate from
   `#DYN_x_bar`.
3. Run generated-mod preflight checks for `lamb_cbl`, `NU_CBL`, `x_bar`,
   `#DYN_NU_CBL`, and the lagged CBL net-worth term.
4. Run process-group-safe parser and bounded Dynare mode diagnostics for H2/H3.
5. If a variant clears finite/PD mode, run matched-H replay. If replay writes
   `results.mat`, inspect `M_.H`, CBL parameters, and coefficient accounting.
6. If replay passes, run short bounded MH mechanics only as a mechanics gate.
7. If a variant blocks, classify the exact blocker from logs and artifact state;
   continue to the other H2/H3 node and any direct source-backed repair node
   that does not cross a senior-PI boundary.
8. If replay prints posterior/Laplace output but exits before writing
   `results.mat`, run a D84B replay-save probe before closing:
   - append a package-local post-estimation marker and manual `save` command;
   - verify whether `M_`, `oo_`, `estim_params_`, `options_`, `M_.H`, and CBL
     coefficient accounting can be preserved;
   - if this alternative replay artifact passes, optionally run short bounded
     MH mechanics from the finite/PD mode;
   - if it fails, record replay-save as the exact blocker.
9. Write final D84 report/PDF and update the master-program row.

## D84B Replay-Save Probe Evidence Contract

| field | contract |
| --- | --- |
| engineering question | Does the D84 replay failure reflect missing scientific/model content, or a Dynare/Octave save/exit artifact after the replay has already printed posterior and Laplace evidence? |
| baseline/comparator | D76 positive-anchor replay writes `results.mat`; D84 H2/H3 replay prints posterior tables and Laplace log data density but exits `-11` and writes only `*_params.mat` |
| primary pass criterion | a package-local replay probe reaches a post-estimation marker and writes an inspectable manual state artifact containing `M_`, `oo_`, `estim_params_`, `options_`, `M_.H`, finite coefficient accounting, and declared H2/H3 CBL zero settings |
| veto diagnostics | no post-estimation marker; no manual state artifact; artifact missing core Dynare structs; `M_.H` missing/nonfinite; CBL coefficients do not match the declared H2/H3 variant; source YAML/data/model edits |
| explanatory diagnostics | Dynare return code, stdout/stderr tails, existence of standard `results.mat`, manual artifact fields, optional short MH chain presence and finite log posterior values |
| what will not be concluded | no posterior convergence, no economic comparison, no final BGS truth, and no claim that a manual replay artifact is equivalent to a clean Dynare `results.mat` unless explicitly justified |
| preserving artifact | D84B script, generated probe `.mod` files, manual state artifacts if created, TSV/JSON summaries, and final D84 report |

## Allowed

- Package-local copies, scripts, node cards, runtime logs, and reports.
- Bounded Dynare diagnostics and short mechanics only after gates pass.
- Claude read-only review if a material ambiguity remains.

## Forbidden

- Source YAML/data/model edits.
- Branch deletion or destructive cleanup of unrelated work.
- Blind optimizer branching without source/code rationale.
- Unbounded posterior/MCMC.
- Shock extraction, counterfactual runtime, QE headline, or final BGS truth claim.
- Treating a D84 phase close as overall project completion.

## Close Conditions

Close with exactly one of:

```text
D84_PAPER_ZERO_CODE_GATE_PASS_POSTERIOR_FRONTIER_READY
D84_PAPER_ZERO_MODE_PASS_REPLAY_BLOCKED_EXACT
D84_PAPER_ZERO_MODE_OR_COVARIANCE_BLOCKED_EXACT
D84_PROCESS_CONTROL_REPAIR_ONLY_MODEL_BLOCKER_REMAINS
D84_REQUIRES_SENIOR_PI_INTERVENTION
```

If D84 closes without a final posterior/economic/report gate, continue to the
next source-backed master-program node automatically when it is already in the
plan and no senior-PI boundary is crossed.
