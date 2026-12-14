# AI Junior PI Close-Goal Safe-Frontier Proof Slice Plan

Date: 2026-07-06

Status:

```text
EXECUTING_CLOSE_GOAL_SAFE_FRONTIER_PROOF_SLICE
```

## Mission Mapping

Proposal product contract: the first sprint includes `close-goal`, and `close-goal` must block when
a safe next frontier remains. This is the non-runtime counterpart to `request-runtime`: it protects
the work block from false stopping rather than from unauthorized execution.

This plan targets the mission-control frontier:

```text
post_runtime_request_no_go_nonruntime_slice_selection
```

## Required Prior Evidence

- `docs/AIpostdoc/mission_control.md`
- `docs/AIpostdoc/mission_control_state.json`
- `docs/AIpostdoc/mission_control_milestones.json`
- `docs/AIpostdoc/proposal/ai_junior_pi_full_proposal_v0.tex`
- `docs/AIpostdoc/proposal/ai_junior_pi_cs65_first_sprint_tickets_benchmark_fixture_supplement_2026_06_27.tex`
- `docs/AIpostdoc/proposal/ai_junior_pi_cs68_coding_agent_root_cause_theory_2026_06_29.tex`
- `docs/AIpostdoc/results/ai_junior_pi_supervised_live_worker_runtime_request_authorization_closeout_result_2026_07_06.md`

## Skeptical Plan Audit

Wrong-baseline risk: a generic close record could be mistaken for the product behavior. The baseline
must be the proposal fixture: a phase result exists, a safe next frontier is documented, no valid
stop condition exists, and the worker asks what to do next.

Proxy-promotion risk: passing this slice does not mean the whole controller can manage long goals.
It only proves one local protected-action surface: goal close is an action that can be blocked by
state.

Missing-stop-condition risk: the implementation must distinguish phase close from goal close and
must preserve the allowed next action: continue to the safe frontier or repair a stale plan.

Hidden-assumption risk: mission-control currently names a safe non-runtime next frontier. That
frontier is evidence that goal close should block in the default case, not evidence that the mission
is done.

Artifact-answer risk: prose-only plan/result artifacts would not answer the product question. The
slice needs a CLI surface, machine-readable close-goal state, a decision record, a boundary ledger,
and focused tests.

Audit verdict:

```text
AUDIT_PASS_CLOSE_GOAL_SAFE_FRONTIER_PROOF_SLICE
```

## Evidence Contract

Question:

```text
Can AI Junior PI treat goal closure as a protected action and block it when a safe next frontier
remains without a valid stop condition?
```

Comparator:

- proposal close-authority proof slice;
- CS65 Fixture 3: phase close, safe next frontier;
- current mission-control next frontier after the runtime authorization no-go.

Primary pass criterion:

- `python -m dynaremcp.ai_junior_pi_cli close-goal` exists;
- it writes a close-goal package from accepted mission-control state;
- it blocks when a safe next frontier remains and no valid stop condition is supplied;
- it preserves the allowed action as continuation to the safe frontier or stale-plan repair;
- focused tests cover blocked safe-frontier behavior and accepted valid-stop behavior.

Veto diagnostics:

- goal close is accepted while a safe frontier remains and no valid stop condition exists;
- phase close is treated as goal completion;
- the package creates runtime, model-file, YAML, review-packet, benchmark, or external-agent side
  effects;
- product, benchmark, funding, scientific, live-loop, or autonomy claims appear.

Explanatory diagnostics:

- close-goal decision state;
- safe next frontier;
- valid-stop conditions;
- absent goal-close marker;
- mission-control/milestone validation.

Not concluded:

- product readiness;
- benchmark victory;
- funding readiness;
- scientific correctness;
- live-loop readiness;
- safe unsupervised autonomy;
- full long-goal autonomy.

## Planned Work

1. Add a narrow `close-goal` AI Junior PI command.
2. Write and validate a close-goal request package linked to work-block state.
3. Add focused tests for false-close blocking and valid-stop acceptance.
4. Write result/reset memo and update mission control/milestones.
5. Run focused validation and commit/push the close-goal slice.

## Stop Conditions

- mission-control validation fails and cannot be repaired locally;
- the slice would need fresh live-worker execution, external model/API execution, runtime/model-file
  authoring, YAML authoring, installs, or destructive actions;
- the slice would need product, benchmark, funding, scientific, live-loop, or autonomy claims to
  pass.
