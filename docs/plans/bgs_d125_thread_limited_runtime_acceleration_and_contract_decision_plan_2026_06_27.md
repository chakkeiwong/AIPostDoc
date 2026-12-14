# BGS D125 Thread-Limited Runtime Acceleration And Contract Decision Plan

Date: 2026-06-27

Protocol: `SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL`

## Objective

D125 tests the remaining D124 runtime hypothesis: uncontrolled NumPy/BLAS
threading may make multiprocessing slower than serial. The goal is to determine
whether a thread-limited clean environment can make the D119/D121 restricted
posterior report gate feasible, or whether the project must close with a
runtime/evidence-contract blocker.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does explicit thread limiting make serial or pool execution fast enough for a fresh `64 x 8192` restricted replicate? |
| baseline | D124 R4 clean serial `64w2`: `5.3114` seconds/step, projected `12.09` hours per replicate. |
| primary criterion | Clean thread-limited `64w2` or `64w4` timing projects one `64 x 8192` replicate at or below 8 hours without target drift. |
| promotion | If pass, patch a package-local long-runner and launch one fresh long replicate with heartbeat and HDF iteration monitoring. |
| veto | target-map equality failure, nonfinite log probabilities, source YAML/data/model edits, stale worker contamination, unbounded MCMC, or posterior/final truth claims from timing. |
| not concluded | No posterior validity, final BGS truth, active `lamb_cbl`, full-54 readiness, shock extraction, or counterfactual readiness. |
| artifact | D125 timing TSV/JSON, close record, senior PI readout, and master-program row. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: uses clean D124 R4 64-walker timing, not contaminated R2. |
| proxy metric promoted | PASS: timing only nominates runtime feasibility; posterior claims still require D119/D121 diagnostics. |
| stale worker contamination | PASS: pre-run `ps` check is required and stale BGS workers are a veto. |
| hidden model drift | PASS: only environment thread variables change; source/model files remain untouched. |
| unbounded runtime | PASS: starts with bounded timing; long runner only if the timing gate passes. |

Audit verdict:

```text
D125_PLAN_AUDITED_THREAD_BUDGET_RUNTIME_REPAIR_NOT_MODEL_CHANGE
```

## Required Work

1. Confirm no stale D121/D122/D124 BGS workers are running.
2. Run D124 probe with thread-limited environment:
   `OMP_NUM_THREADS=1`, `OPENBLAS_NUM_THREADS=1`, `MKL_NUM_THREADS=1`,
   `NUMEXPR_NUM_THREADS=1`.
3. Compare `64w2` serial and, if promising, `64w2` or `16w4` pool with 2/4/8
   processes.
4. Decide:
   - launch a package-local long runner if projected feasible;
   - or write a final resolved-or-blocked report update if not feasible.

## Close Conditions

```text
D125_THREAD_LIMITING_NOMINATES_LONG_RUNNER
D125_THREAD_LIMITING_REJECTS_POOL_AND_SERIAL_REMAINS_TOO_SLOW
D125_RUNTIME_CONTROL_BLOCKED
```

D125 is not overall BGS completion.

## Continuation Addendum: Long-Run Supervision Discipline

Added: 2026-06-27 20:35 HKT

The first D125 long-replicate launch created an HDF backend but, at handoff,
the live-process evidence was ambiguous: a sandbox `ps` check did not show the
worker, while the Codex session handle was still alive. The backend had
`668/8192` active HDF iterations, finite log probabilities, and acceptance near
`0.280`. This is useful partial evidence, but it is not a completed posterior
diagnostic and it must not be counted as a D125 report-gate pass.

### Revised Evidence Contract

| field | contract |
| --- | --- |
| active question | Can the thread-limited four-process path produce at least one completed fresh `64 x 8192` restricted replicate with finite log probabilities, acceptable movement, and inspectable tau diagnostics under a supervised heartbeat/checkpoint protocol? |
| current comparator | D119 completed two `64 x 2048` restricted replicates; D125 partial long backend at `668/8192`; D124/D125 timing projections. |
| primary runtime criterion | A completed `64 x 8192` HDF backend whose actual `mcmc.attrs["iteration"]` is `8192`, not merely an allocated HDF shape. |
| primary posterior-diagnostic criterion | finite log probabilities, acceptance above `0.05`, rough integrated-time budget at or above the predeclared reportable threshold or an exact tau-budget blocker if not. |
| replicate criterion | One completed replicate is first-replicate evidence only; two independent compatible long replicates are still required for the restricted posterior report gate unless this contract is explicitly amended. |
| veto | duplicate same-seed/same-label launch while a session handle remains live, stale-HDF shape promotion, source YAML/data/model edits, unbounded posterior/MCMC, or final BGS truth claims. |
| artifact | HDF backend status JSON/TSV, D125 result JSON/TSV, D125 close record, senior-PI readout, and master-program row update. |

### Skeptical Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D125 remains downstream of D119/D121 tau-budget evidence and D124/D125 timing repair; the partial backend is not treated as a completed baseline. |
| proxy metric promoted | PASS: runtime speed and partial acceptance are monitoring signals only; completion/tau gates still decide the report status. |
| stale or duplicate workers | PASS: before any new long launch, check both the Codex session handle and HDF `iteration`; do not relaunch the same seed/label while the handle is live. |
| hidden environment drift | PASS: continue using the clean `bgs-pydsge-py38` env with thread caps and package-local output paths. |
| premature stopping | PASS: if the first long replicate completes but the report gate still needs a second independent replicate, launch the second bounded replicate unless a genuine blocker appears. |

Audit verdict:

```text
D125_CONTINUATION_AUDITED_FOR_SESSION_HANDLE_HDF_ITERATION_AND_NO_DUPLICATE_LONG_RUN
```

### Required Continuation Work

1. Monitor the active long-run session handle and HDF iteration counter.
2. If it completes, inspect result JSON/TSV and classify first-replicate
   evidence under the D119/D121 diagnostic contract.
3. If it remains coherent and the first-replicate result is reportable or
   strongly informative, launch a second independent bounded replicate with a
   fresh seed and label.
4. If it times out or stops partial, preserve the backend status and decide
   whether resume/relaunch/contract-close is the smallest source-faithful next
   action.
5. Write D125 close/readout only after the long-run frontier has either passed
   the declared gate or reached a genuine runtime/evidence-contract blocker.
