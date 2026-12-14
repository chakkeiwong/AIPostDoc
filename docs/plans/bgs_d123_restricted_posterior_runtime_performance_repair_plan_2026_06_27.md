# BGS D123 Restricted Posterior Runtime-Performance Repair Plan

Date: 2026-06-27

Protocol: `SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL`

## Objective

D123 repairs the execution mechanism after D122 showed that the D121-nominated
fresh `64 x 8192` restricted posterior run is scientifically justified but
operationally too slow in the current wrapper/runtime path.

The goal is not to change the BGS model. The goal is to identify whether the
slowdown comes from target evaluations, HDF backend writes/preallocation,
progress/logging, wrapper launch state, or environment/cache effects, then
nominate a viable long-run mechanism.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Why do D121/D122 fresh restricted-lane runs execute much more slowly than the completed D119 `64 x 2048` runs, and what safe runtime mechanism can make D122 feasible? |
| baseline | D119 completed two `64 x 2048` replicates in `13640.98` seconds total; D122 fresh `64 x 8192` partial path reached only about 20 iterations after several minutes. |
| primary criterion | Identify a concrete dominant slowdown source and nominate a bounded replacement mechanism with measured short-run seconds/step that makes `64 x 8192` plausible under a dedicated runtime window. |
| veto | source YAML/data/model edits, active `lamb_cbl` restoration, unbounded posterior claims, using smoke speed as posterior validity, or treating performance repair as model success. |
| explanatory diagnostics | setup time, target-evaluation time, short DIME seconds/step, HDF-vs-no-HDF timing, progress-on/off timing, backend iteration metadata, CPU/thread observations. |
| not concluded | no posterior validity, final BGS code/doc, active `lamb_cbl`, full-54, shock/counterfactual, QE/CBL headline, or unique BGS truth claim. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: compares against actual D119 wall time and D122 partial iteration metadata. |
| proxy metric promoted | PASS: speed diagnostics only nominate runtime mechanism; they do not certify posterior validity. |
| hidden source-model drift | PASS: source YAML/data/model edits are forbidden. |
| chasing small artifacts | PASS: D123 only matters if it changes D122 feasibility. |
| unfair comparison | PASS: short diagnostics use the same restricted lane setup and DIME target wrapper. |

Audit verdict:

```text
D123_PLAN_AUDITED_RUNTIME_PERFORMANCE_REPAIR_NOT_MODEL_CHANGE
```

## Work Order

1. Run D123-A1 microbenchmark: setup time, target-evaluation timing, and short
   DIME timing with HDF/progress combinations.
2. If HDF/progress dominates, patch a safe package-local long-runner variant
   that reduces that overhead while preserving backend or checkpoint evidence.
3. If target evaluation dominates, identify whether cache/threading/environment
   changed and document a runtime-resource blocker or repair.
4. Write D123 close/readout and update D122/D123 next frontier.

## Close Conditions

```text
D123_RUNTIME_PERFORMANCE_REPAIR_NOMINATES_VIABLE_D122_MECHANISM
D123_RUNTIME_PERFORMANCE_BLOCKED_BY_TARGET_EVALUATION_COST
D123_RUNTIME_PERFORMANCE_BLOCKED_BY_ENVIRONMENT_OR_CONTROL_FAILURE
```

D123 is not overall BGS completion.
