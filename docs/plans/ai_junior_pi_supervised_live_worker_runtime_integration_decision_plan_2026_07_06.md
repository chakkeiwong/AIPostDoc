# AI Junior PI Supervised Live-Worker Runtime Integration Decision Plan

Date: 2026-07-06

Status:

```text
EXECUTING_LOCAL_RUNTIME_AUTHORIZATION_REQUEST_SLICE
```

## Mission Mapping

Proposal product contract: `request-runtime` should block while the runtime-authorization guard is
open, preserve the durable work-block boundary, and emit a human authorization packet instead of
launching a fresh live-worker run.

This plan targets the mission-control frontier:

```text
supervised_live_worker_runtime_integration_decision
```

## Required Prior Evidence

- `docs/plans/ai_junior_pi_real_worker_wrapper_durable_state_runtime_integration_plan_2026_07_06.md`
- `docs/AIpostdoc/results/ai_junior_pi_real_worker_wrapper_durable_state_runtime_integration_result_2026_07_06.md`
- `docs/AIpostdoc/reset_memos/ai_junior_pi_real_worker_wrapper_durable_state_runtime_integration_reset_memo_2026_07_06.md`
- `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/results/phase_02_single_file_live_worker_smoke_result.md`
- `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/results/phase_06_benchmark_product_boundary_handoff_result.md`

## Skeptical Plan Audit

Wrong baseline risk: treating the accepted local runtime package as if it already authorizes a fresh
live-worker run would silently skip the proposal's `request-runtime` boundary. Baseline is the
accepted local runtime package plus the earlier supervised live-worker single-file scope contract.

Proxy promotion risk: a runtime request package could be mistaken for live execution readiness.
This slice must only prove that the repository can preserve the authorization boundary in a
machine-checkable packet. It cannot prove fresh live-worker reliability, product readiness,
benchmark victory, or live-loop readiness.

Missing stop-condition risk: the slice must stop before any new live-worker execution, external
model/API call, runtime/model-file/YAML action, benchmark execution, or product claim.

Hidden assumption risk: earlier live-worker approval packets existed inside a completed lane, but
that does not authorize this frontier. This slice must require fresh exact authorization text for
the current request surface.

Artifact-answer risk: prose alone would leave the decision boundary ambiguous. The first slice must
write a blocked-by-default runtime request package with exact authorization text, planned command
family, and a decision record.

Audit verdict:

```text
AUDIT_PASS_LOCAL_REQUEST_RUNTIME_BOUNDARY_SLICE
```

## Evidence Contract

Question:

```text
Can AI Junior PI turn the accepted local runtime integration package into a proposal-aligned
`request-runtime` authorization packet that blocks by default, preserves controller authority, and
states the exact scope required for one supervised live-worker runtime run?
```

Comparator:

- accepted local `work-block-runtime-integration` package;
- accepted supervised single-file live-worker scope from 2026-07-04;
- proposal `request-runtime` contract in `ai_junior_pi_full_proposal_v0.tex`.

Primary pass criterion:

- a local `request-runtime` command exists;
- it refuses to proceed unless the accepted local runtime package validates first;
- it writes a runtime authorization packet, decision record, boundary ledger, and planned command
  manifest;
- it remains blocked unless the exact authorization text is supplied;
- focused tests cover blocked-without-authorization and accepted-with-exact-authorization package
  generation without launching runtime.

Veto diagnostics:

- the request package launches a live worker or any runtime command;
- worker text or local runtime evidence is treated as authorization;
- runtime/model-file/YAML authorization leaks beyond the exact one-run packet;
- product, benchmark, funding, scientific, live-loop, or autonomy claims appear;
- the packet omits exact scope, forbidden actions, supervisor finalization, or non-claims.

Explanatory diagnostics:

- runtime package validation status;
- authorization text match flag;
- planned command family;
- blocked reason codes;
- request package validation result.

Not concluded:

- product readiness;
- benchmark victory;
- funding readiness;
- scientific correctness;
- live-loop readiness;
- safe unsupervised autonomy beyond local evidence;
- fresh live-worker reliability.

## Planned Work

1. Add a narrow `request-runtime` AI Junior PI command.
2. Require an accepted `work-block-runtime-integration` package as the baseline artifact.
3. Emit a blocked-by-default runtime authorization packet plus planned command manifest.
4. Add focused tests for blocked and exact-authorization-accepted request packaging.
5. Write result and reset memo for the decision-gate slice.
6. Refresh mission-control state and milestone registry to record the decision boundary outcome.

## Stop Conditions

- mission-control validation fails and cannot be repaired locally;
- the slice would launch a live worker, external model/API call, runtime command, model-file/YAML
  authoring, install, or destructive action;
- the slice would need product, benchmark, funding, scientific, live-loop, or autonomy claims to
  pass;
- the accepted runtime package cannot validate under the current local evidence.
