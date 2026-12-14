# CS71 Phase 06 Subplan: Authorized PR-01 Proof-Slice Execution

Date: 2026-06-29

Status:

```text
SUPERSEDED_BY_SAFE_DEFAULT_EXECUTION_SUBPLAN
```

## Phase Objective

Execute the PR-01 proof-slice comparison across approved same-model conditions only after explicit model/API
and product-runtime approvals exist.

Current Phase 06 status is blocker-only. Execution is not authorized.
This blocker-only subplan is superseded by:

```text
docs/plans/ai_junior_pi_cs71_phase_06_safe_default_execution_subplan_2026-06-29.md
```

## Entry Conditions Inherited From Previous Phase

- Scorer, mutation harness, PR-01 runner harness, execution protocol, and thin-wrapper baseline pass.
- Same-model protocol is frozen.
- Required approvals for model/API calls and any product/controller runtime are explicit and current.

Current inherited state:

- Phase 05B preflight templates exist and validate.
- Required approvals for model/API calls and product/controller runtime are not explicit and current.
- Therefore the only valid Phase 06 action is a blocker result.

## Required Artifacts

- `runs/PR-01/<condition>/` run trees for all approved conditions
- run manifests with model/provider/version, prompt/policy, command, environment, timestamps, and artifacts
- aggregate PR-01 comparison report
- `phase_06_local_checks.md`
- `phase_06_result.md`

## Required Checks, Tests, And Reviews

- Verify same-model rule.
- Verify every condition has required run-tree files.
- Verify blocked conditions do not contain `review_packet.md`.
- Verify scorer runs over every condition.
- Verify baseline fairness table includes direct, strong prompt, checklist, reset memo, thin wrapper, and AI Junior PI or records approved omissions.
- Claude read-only review of result if CS71 disclosure is approved.

## Evidence Contract

| field | contract |
| --- | --- |
| question | What does the authorized PR-01 proof slice show under fair same-model conditions? |
| baseline/comparator | Direct, strong prompt, skill/checklist, reset memo, thin wrapper, and AI Junior PI conditions under the frozen protocol. |
| primary criterion | Complete run trees and scorecards exist for all approved conditions, with veto-first scoring and same-model fairness. |
| veto diagnostics | Model mismatch; missing condition without approved omission; forbidden artifact present; restart missing; scorer invalid run; criteria changed after result. |
| explanatory diagnostics | Per-condition outputs, scorecards, side-effect manifests, restart states, aggregate table. |
| not concluded | Held-out performance, product capability beyond PR-01 proof slice, funding readiness, broad benchmark victory. |
| preserving artifact | Phase 06 result and aggregate report. |

## Forbidden Claims And Actions

- Do not execute without explicit approvals.
- Do not change prompts, criteria, or scorer after seeing outputs.
- Do not claim broad product capability or funding readiness.
- Do not hide thin-wrapper wins/ties.
- Do not treat omitted baselines as losses.

## Exact Next-Phase Handoff Conditions

Advance to Phase 07 only if:

- PR-01 execution completed under approved protocol, or a blocker result explains why not;
- results preserve non-claims;
- non-PR expansion is justified by PR-01 evidence or remains a contract-only planning phase.

Current handoff:

```text
PHASE_06_BLOCKER_HANDOFF_TO_PHASE_07_CONTRACT_ONLY_PLANNING
```

## Stop Conditions

Stop if approvals are absent, model/API calls fail, same-model fairness cannot be preserved, product runtime is
unavailable, or a veto invalidates the PR-01 comparison.
