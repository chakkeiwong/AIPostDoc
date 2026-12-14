# AI Junior PI Real-Worker Wrapper Durable-State Runtime Integration Plan

Date: 2026-07-06

Status:

```text
EXECUTING_SMALL_LOCAL_RUNTIME_INTEGRATION_SLICE
```

## Mission Mapping

Proposal product contract: the controller runtime should preserve durable work-block state while
processing real-worker output through controller-owned canonicalization, protected gates, restart
records, and decision packets.

This plan targets the mission-control frontier:

```text
real_worker_wrapper_durable_state_runtime_integration
```

## Required Prior Evidence

- `docs/plans/ai_junior_pi_real_worker_wrapper_durable_state_integration_plan_2026_07_05.md`
- `docs/AIpostdoc/results/ai_junior_pi_real_worker_wrapper_durable_state_integration_result_2026_07_05.md`
- `docs/AIpostdoc/reset_memos/ai_junior_pi_real_worker_wrapper_durable_state_integration_reset_memo_2026_07_05.md`

## Skeptical Plan Audit

Wrong baseline risk: treating this as a product controller would inflate a local integration slice.
Baseline is the accepted bridge slice plus `validate_stable_run_directory` on a wrapper run.

Proxy promotion risk: passing a local package must not become a live-loop, benchmark, product, or
autonomy claim. It can only show that controller-owned runtime state can be assembled from a
validated wrapper run and durable state.

Hidden assumption risk: using an existing/generated local wrapper run is not evidence that a fresh
live worker is reliable. The wrapper run must be validated, and the result must state whether it was
local/generated or live-worker evidence.

Missing stop-condition risk: this slice must stop before fresh live-worker execution, external model
calls, runtime/model-file/YAML authorization, benchmark execution, or product-readiness claims.

Artifact-answer risk: a prose plan alone would not answer the runtime integration question. The
first execution slice must write and validate a machine-checkable runtime state package.

Audit verdict:

```text
AUDIT_PASS_SMALL_LOCAL_RUNTIME_INTEGRATION_SLICE
```

## Evidence Contract

Question:

```text
Can the controller resume durable work-block state, ingest a validated wrapper run, preserve
controller-owned gate/restart/non-claim boundaries, and emit a local runtime integration state
package?
```

Comparator:

- accepted wrapper-evidence bridge package behavior;
- accepted `validate_stable_run_directory` result for the wrapper run.

Primary pass criterion:

- `work-block-runtime-integration` requires an accepted wrapper run;
- the generated package records durable work-block state, wrapper capture/extraction, gate verdict,
  restart state, lifecycle validation status, and next frontier;
- validation blocks missing or invalid wrapper runs;
- validation blocks worker-authority leakage or runtime/model-file/YAML authorization;
- focused tests cover accepted local wrapper-run ingestion, invalid wrapper-run refusal, and
  authority-boundary tamper refusal.

Veto diagnostics:

- worker output or extraction is treated as permission;
- protected action bypasses gate;
- restart state is missing;
- wrapper run fails `validate_stable_run_directory`;
- output claims product readiness, benchmark victory, funding readiness, scientific correctness,
  live-loop readiness, or safe unsupervised autonomy;
- this slice launches a fresh live worker or authorizes model/runtime/YAML work.

Explanatory diagnostics:

- fixture id;
- wrapper output hash;
- gate action/status;
- stable run-directory validation status;
- checked-file count.

Not concluded:

- product readiness;
- benchmark victory;
- funding readiness;
- scientific correctness;
- live-loop readiness;
- safe unsupervised autonomy beyond local evidence;
- reliability of fresh live-worker execution.

## Planned Work

1. Add a narrow `work-block-runtime-integration` CLI command.
2. Require `--wrapper-run` and validate it with `validate_stable_run_directory`.
3. Generate `runtime_integration/` artifacts linked to durable work-block state and wrapper run
   artifacts.
4. Add focused tests for accepted wrapper-run ingestion, invalid wrapper-run refusal, and
   authority-boundary tamper refusal.
5. Run focused tests and a direct smoke command.
6. Write result/reset notes and refresh mission-control state and milestones.

## Stop Conditions

- mission-control validation fails and cannot be repaired locally;
- the slice requires a fresh live worker, external API/model call, network, install, destructive
  action, runtime execution, model-file authoring, or YAML authoring;
- the slice would need product, benchmark, funding, scientific, live-loop, or autonomy claims to
  pass.

