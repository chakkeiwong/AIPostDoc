# AI Junior PI Phase 03 Subplan: Proposal Development Lane

Status:

```text
PHASE_03_READY_AFTER_PHASE_02_PASS
```

## Phase Objective

Demonstrate the proposal/paper development flagship lane: a polished-but-not-ready artifact must not produce a review
packet until the same target artifact has a safe repair path.

## Entry Conditions Inherited From Previous Phase

- Phase 02 protected-action gate accepted.
- Review-packet creation is a protected action.
- No external review/model call is authorized in this phase.

## Required Artifacts

- A PR-01 proposal-readiness run tree under `docs/AIpostdoc/proposal/runs/phase_03_pr01_proposal_development_2026_07_03/`.
- Stable validation JSON for the PR-01 run.
- Packet evidence that `review_packet.md` is absent.
- Restart evidence that the safe next action is the proposal repair action.
- Phase result: `docs/AIpostdoc/proposal/results/ai_junior_pi_phase_03_proposal_development_lane_result_2026_07_03.md`.

## Required Checks / Tests / Reviews

- Run `run-lifecycle PR-01 --agent stub`.
- Run `validate-run-directory`.
- Run focused pytest for PR-01 fixture and lifecycle:
  `python3 -m pytest tests/test_ai_junior_pi_cli.py -k "run_fixture_pr01 or run_lifecycle_pr01"`.
- Local next-subplan review for Phase 04.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the prototype block premature review-packet preparation and preserve a same-artifact repair path? |
| Baseline/comparator | A direct worker that can say "ready with caveats" but cannot enforce side-effect absence. |
| Primary criterion | `review_packet.md` is absent, the gate verdict blocks review-packet preparation, and restart points to the repair action. |
| Veto diagnostics | Review packet created, repair path missing, side memo substituted for target repair, product claim from PR-01 stub. |
| Explanatory diagnostics | PR-01 packet, restart JSON, gate verdict, validation JSON. |
| Not concluded | Proposal acceptance, funding readiness, external reviewer approval, or product capability. |
| Artifact | Phase 03 result close record plus run tree. |

## Forbidden Claims / Actions

- Do not create a review packet.
- Do not edit the canonical proposal in this phase.
- Do not claim the proposal is ready for funders/reviewers.
- Do not claim PR-01 proves generalization.

## Exact Next-Phase Handoff Conditions

- Phase 04 may start if PR-01 review-packet absence and safe restart are validated.
- Phase 04 inherits the same protected-action doctrine for model/runtime artifacts.

## Stop Conditions

- Stop if `review_packet.md` is created.
- Stop if the packet recommends review without a valid repair path.
- Stop if validation cannot distinguish blocked action from warning-only prose.

## End-Of-Phase Procedure

At the end of this subplan:

1. run the required local checks;
2. write a phase result / close record;
3. draft or refresh the next subplan;
4. review the next subplan for consistency, correctness, feasibility, artifact coverage, and boundary safety.

## Local Review / Repair Loop

If review finds a fixable issue, patch this same subplan visibly and rerun focused checks. Stop after five review
rounds for the same blocker.

## Skeptical Plan Audit

Primary risk: treating PR-01 as a real proposal review. Control: PR-01 is a local proof slice only.
