# BGS D124 Restricted Posterior Parallel Runtime-Method Feasibility Plan

Date: 2026-06-27

Protocol: `SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL`

## Objective

D124 repairs the D122/D123 execution mechanism before any fresh `64 x 8192`
restricted posterior relaunch.

D119 established that the restricted fixed-low-`lamb_cbl` lane is coherent under
the repaired D117 diagnostic contract, but fails only the tau-budget gate. D121
nominated a fresh long protocol. D123 found that a clean environment improves
target-evaluation speed, but the naive serial D122 relaunch remains too slow to
be a plausible 8-hour work block.

D124 asks whether the same restricted-lane target can be evaluated through a
package-local parallel emcee pool or other bounded runtime method that preserves
the D119/D121 posterior evidence contract.

## Entry Conditions

| condition | status |
| --- | --- |
| D119 restricted-lane coherence | passed finite/moving, acceptance, watched-spread, and log-probability gates |
| D119 blocker | tau budget only, not model coherence |
| D121 forecast | fresh `64 x 8192` protocol nominated if runtime is feasible |
| D123 clean-env repair | target eval speed improved from inherited-env `~10-15s` to clean-env `~2.5-3.4s` |
| D122 clean smoke | still too slow for naive serial full relaunch |
| source/model edits | forbidden |

## Evidence Contract

| field | contract |
| --- | --- |
| scientific/engineering question | Can the D119/D121 restricted fixed-low-`lamb_cbl` posterior diagnostic be executed with a runtime method that is faithful to the same target and plausibly completes a report-bearing long run? |
| baseline | D123 clean-env serial short-chain timing and D119 completed `64 x 2048` backends. |
| primary promotion criterion | A package-local method shows finite identical target values on a small target-map test and reduces short-chain seconds per ensemble step enough to make a fresh report-bearing run plausible under the remaining supervised budget. |
| plausible threshold | Projected one-replicate `64 x 8192` time at or below 8 hours, or a documented evidence-contract modification with clear tau/report limits. |
| diagnostics that veto | target values differ from serial target beyond floating tolerance; pool workers cannot initialize the D119/D110 wrapper; HDF iteration metadata stalls; short-chain finite/acceptance breaks; method changes target, priors, starts, data, YAML, or source model. |
| explanatory-only diagnostics | setup time, per-eval time, seconds/step by walker count and process count, CPU count, pool startup overhead, HDF/no-HDF difference, projected wall time. |
| not concluded even if pass | no posterior validity, final BGS truth, active `lamb_cbl` repair, full-54 model, shock extraction, counterfactual readiness, or QE/CBL headline claim. |
| artifact preserving result | D124 TSV/JSON summaries, node cards, close record, and senior-PI readout. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D124 compares against the actual D123 clean-env short-chain mechanism and D119/D121 report gate. |
| proxy metric promoted | PASS: speed can only nominate a runtime method; posterior claims still require D119/D121 diagnostics. |
| hidden model drift | PASS: scripts import existing D91/D110/D119 restricted-lane setup and forbid YAML/data/model edits. |
| unfair comparison | PASS: serial and pool probes use the same starts, same DIMEMove, same target wrapper, and clean env. |
| artifact would not answer question | PASS: direct target-map equality tests answer target faithfulness; short-chain timing answers runtime feasibility. |
| stale HDF interpretation | PASS: any partial backend must use HDF `mcmc.attrs["iteration"]`, not allocated shape. |
| unbounded runtime | PASS: D124 starts with bounded probes; long relaunch only follows a measured viability verdict. |

Audit verdict:

```text
D124_PLAN_AUDITED_RUNTIME_METHOD_FEASIBILITY_NOT_MODEL_CHANGE
```

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| 64 walkers | D119/D121 report contract | keeps evidence comparable to D119 and tau forecast | too slow for available runtime | short `64w` timing and projection | baseline |
| 8192 steps | D121-A1 tau-budget forecast | reportable tau threshold if tau remains stable | tau may still grow or runtime may be infeasible | D124 projection; later partial tau monitor | hypothesis |
| multiprocessing pool | emcee API; target evals are independent over walkers | natural repair for serial likelihood bottleneck | wrapper not picklable, worker setup too expensive, hidden state divergence | direct serial-vs-pool target-map equality | hypothesis |
| clean env | D123 | removes inherited `tfgpu` contamination | may not be sufficient or may hide required env vars | clean-env smoke and env manifest | reviewed runtime default for BGS path |
| no source/model edits | user authorization and D119/D123 scope | runtime repair only | false model success from drift | hash/source audit and package-local writes only | hard constraint |

## Work Order

1. Create D124 package-local probe package.
2. Run D124-A1 direct target-map serial versus pool equality/timing probe.
3. Run D124-A2 short emcee serial/pool timing ladder when A1 passes:
   `8w x 4`, `16w x 4`, and if viable `64w x 2 or 4`.
4. Compute projected `64 x 8192` time and classify:
   - `D124_PARALLEL_METHOD_NOMINATES_D122_RELAUNCH`
   - `D124_RUNTIME_METHOD_REQUIRES_EVIDENCE_CONTRACT_MODIFICATION`
   - `D124_RUNTIME_RESOURCE_BLOCKER_AFTER_METHOD_REPAIR`
5. If D124 nominates a viable method, patch a package-local D122/D125 long
   runner and launch the next supervised worker with fresh seeds and heartbeat.
6. If D124 blocks, write a close record and senior-PI readout with exact compute
   need and next legitimate nodes.

## Forbidden Claims And Actions

- No source YAML/data/model edits.
- No branch deletion.
- No unbounded MCMC or posterior run.
- No shock extraction or counterfactuals.
- No active `lamb_cbl` restoration in the main lane.
- No posterior validity or final BGS truth claim from timing probes.
- No overall project completion claim unless final code and document gates pass.

## Close Conditions

```text
D124_PARALLEL_METHOD_NOMINATES_D122_RELAUNCH
D124_RUNTIME_METHOD_REQUIRES_EVIDENCE_CONTRACT_MODIFICATION
D124_RUNTIME_RESOURCE_BLOCKER_AFTER_METHOD_REPAIR
D124_METHOD_FAITHFULNESS_BLOCKED
```

D124 is a runtime-method feasibility phase only.
