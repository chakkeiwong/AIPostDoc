# BGS D122 Dedicated Restricted Posterior Long-Runtime Protocol Plan

Date: 2026-06-27

Protocol: `SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL`

## Objective

Run the report-bearing restricted fixed-low-`lamb_cbl` posterior diagnostic
nominated by D121-A1:

```text
64 walkers x 8192 steps x 2 independent seeds
```

This should be launched only under a dedicated long-runtime mechanism with
heartbeat/progress logging and a close record, not as a small interactive debug
step.

## Entry Conditions

| condition | status |
| --- | --- |
| D119 coherence gates passed | yes: finite/moving, acceptance, watched-spread, and log-probability gates passed |
| D119 tau gate failed | yes: ratios `0.1635` and `0.1362` below `0.50` |
| D121-A1 forecast exists | yes: reportable total steps up to `7520`, strong up to `15039` |
| D121-A2 interactive attempt | partial only: wrapper starts but completed only `109` real iterations |
| source/model edits | forbidden |

## Evidence Contract

| field | contract |
| --- | --- |
| question | Do two independent fresh `64 x 8192` restricted fixed-low-`lamb_cbl` DIME replicates pass the D119/D121 report gate? |
| baseline | D119 `64 x 2048` replicates and D121-A1 step-budget forecast. |
| primary criterion | both fresh long replicates finite/moving, acceptance at least `0.05`, `nsteps/(50*tau) >= 0.50`, compatible watched summaries, and best log-probability spread at most `10`. |
| strong criterion | both fresh long replicates satisfy `nsteps/(50*tau) >= 1.00`. |
| veto | source edits, active `lamb_cbl` restoration, unbounded MCMC, artifact overwrite, old walker-wise R-hat promotion, or final BGS truth claim. |
| not concluded | no active `lamb_cbl`, full-54, shock/counterfactual, QE/CBL headline, or unique BGS truth claim. |

## Required Artifacts

| artifact | role |
| --- | --- |
| long-run command log | exact command, env, timeout, seeds |
| two HDF backends | completed fresh `64 x 8192` chains |
| JSON/TSV summaries | finite, acceptance, tau, spread, log-probability |
| phase close record | pass/blocked verdict and nonclaims |
| senior PI readout | human-readable report status and next blockers |

## Stop Conditions

Stop only if:

```text
both long replicates complete and are classified;
the first long replicate fails a hard coherence gate requiring diagnosis;
the runtime mechanism fails repeatedly;
the dedicated runtime budget is exhausted;
or a true senior-PI boundary appears.
```

D122 must not mark the overall BGS project complete unless final code and final
document gates separately pass.
