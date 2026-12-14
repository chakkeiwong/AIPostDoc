# AI Junior PI Real-Worker Wrapper Durable-State Integration Plan

Date: 2026-07-05

Status:

```text
EXECUTING_SMALL_BRIDGE_SLICE
```

## Mission Mapping

Proposal product contract: AI Junior PI should preserve contracts, evidence, branches, protected
actions, restart records, and decision packets across bounded work blocks so the senior PI can
supervise at a longer interval without losing authority over consequential actions.

This plan targets the mission-control frontier:

```text
real_worker_wrapper_durable_state_integration_plan
```

## Required Prior Evidence

- `docs/AIpostdoc/results/ai_junior_pi_work_block_state_writer_result_2026_07_05.md`
- `docs/plans/ai_junior_pi_real_worker_controller_wrapper_2026_07_04/results/phase_06_evidence_next_boundary_result.md`
- `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/results/phase_06_benchmark_product_boundary_handoff_result.md`

## Skeptical Plan Audit

Wrong baseline risk: comparing against an imagined product controller would make this slice look
too small. Baseline is the accepted durable state writer plus accepted wrapper/live-worker boundary
evidence.

Proxy promotion risk: a validated bridge package must not become product capability, benchmark
victory, live-loop readiness, or safe autonomy. It can only prove that accepted evidence is cited
inside durable state with boundaries.

Missing stop-condition risk: the slice must stop before fresh live-worker execution, runtime/model
execution, YAML/model-file authoring, benchmark claims, or product-surface claims.

Stale-context risk: mission control and milestones must validate before and after the slice.

Artifact-answer risk: a prose-only plan would not answer whether durable state can carry wrapper
evidence. The first execution slice must write a machine-checkable bridge package and validate it.

Audit verdict:

```text
AUDIT_PASS_SMALL_WRAPPER_EVIDENCE_BRIDGE_SLICE
```

## Evidence Contract

Question:

```text
Can durable work-block state cite accepted real-worker wrapper and live-worker boundary evidence
while preserving controller authority and non-claim boundaries?
```

Comparator:

- accepted durable work-block state writer result;
- accepted local real-worker wrapper boundary result;
- accepted live-worker closure boundary handoff.

Primary pass criterion:

- `work-block-wrapper-integration` writes a durable work-block state package;
- the package cites all required prior evidence artifacts;
- validation records that no completed live-worker smoke/matrix lane was rerun;
- worker outputs remain evidence only and protected actions remain controller-gated;
- tests cover cite-only mode, valid existing-wrapper-run reference, and invalid-wrapper-run refusal.

Veto diagnostics:

- missing required evidence artifact;
- wrapper run accepted without `validate_stable_run_directory`;
- bridge package claims product readiness, benchmark victory, funding readiness, scientific
  correctness, live-loop readiness, or safe unsupervised autonomy;
- fresh worker/model/runtime/YAML execution is performed by this slice.

Explanatory diagnostics:

- optional wrapper-run reference status;
- evidence manifest row count and status markers;
- validation checked-file count.

Not concluded:

- product readiness;
- benchmark victory;
- funding readiness;
- scientific correctness;
- live-loop readiness;
- safe unsupervised autonomy beyond local evidence.

## Planned Work

1. Add a narrow `work-block-wrapper-integration` CLI command.
2. Generate a `work_block_state/` package plus `wrapper_integration/` sidecar.
3. Validate cited evidence, rerun boundaries, authority boundaries, and non-claims.
4. Add focused tests for accepted cite-only bridge, accepted existing-wrapper-run reference, and
   invalid-wrapper-run refusal.
5. Run focused tests and direct smoke.
6. Refresh result/reset notes, mission-control state, and milestone registry.

## Stop Conditions

- mission control or milestone validation fails and cannot be repaired locally;
- the work requires a fresh live worker, external model/API call, network, install, destructive
  action, runtime execution, model-file authoring, or YAML authoring;
- the bridge would need product, benchmark, funding, scientific, live-loop, or autonomy claims to
  pass.

