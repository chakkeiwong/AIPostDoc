# AI-PostDoc Artifact-Level Mini-Demo Exhibit Plan

Date:

```text
2026-06-03
```

Status:

```text
plan_review_accepted_after_validation_patch
```

Decision Kernel:

```text
docs/plans/ai_postdoc_artifact_level_mini_demo_exhibit_decision_plan_2026-06-03.json
```

Decision Kernel validation evidence:

```text
validation file: docs/AIpostdoc/decision_kernel/validation_records/artifact_level_mini_demo_exhibit_plan_2026-06-03.json
verdict: accepted
date: 2026-06-03
selected_action_id: A_create_plan_for_bounded_mini_demo_exhibit
```

## Objective

Create a reviewed execution plan for a tiny artifact-level proof exhibit that addresses the
proposal reader-pull blocker:

```text
first_proof_described_but_not_demonstrated
```

This plan does not create the exhibit.

## Authorization Chain

```text
docs/AIpostdoc/reviews/installed_lesson_consumption_2026_06_03/installed_gate_consumption_verdict.md
```

Authorized frontier:

```text
create_decision_plan_for_artifact_level_mini_demo_exhibit_under_installed_reader_pull_lesson
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can we define a bounded proof-exhibit mini-demo that directly addresses the reader-pull blocker without drifting into implementation-spec or product-capability claims? |
| baseline/comparator | June 2 proposal front-door trial: common-sense passed, calibrated reader-pull blocked because the first proof was described but not demonstrated. |
| primary pass/fail criterion | The plan specifies all six required exhibit components, review order, stop condition, and non-claims; hostile Claude accepts it as plan-only. |
| veto diagnostics | Mini-demo is created in this task; exhibit expands into implementation spec; missing Objective Contract / failing excerpt / BLOCK / repaired excerpt / PASS / saved-next-step resume; synthetic outputs are mislabeled as product evidence; product/proposal/readiness progress is claimed. |
| explanatory diagnostics | Decision Kernel validation; targeted search for required components; Claude plan-review comments. |
| non-conclusions | No product acceptance, proposal acceptance, product capability, implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot authorization, or monograph completion. |
| preserved artifact | `docs/AIpostdoc/reviews/artifact_level_mini_demo_plan_2026_06_03/close_record.md` |

## Skeptical Plan Audit

| risk | verdict | control |
| --- | --- | --- |
| wrong baseline | PASS | Uses the June 2 reader-pull aggregation blocker, not generic dissatisfaction with the proposal. |
| proxy metric promoted | PASS | Plan acceptance does not imply artifact acceptance, reader-pull pass, or product capability. |
| missing stop condition | PASS | Stop after plan validation/review/close record; no mini-demo creation. |
| unfair comparison | PASS | Plan is judged against the requested proof-exhibit structure, not full product implementation. |
| hidden assumption | PASS | Treats BLOCK/PASS outputs as planned exhibit fixtures to be produced/reviewed later, not current evidence. |
| stale context | PASS | Uses installed consumption verdict from June 3 and reader-pull blocker from June 2. |
| artifact answerability | PASS | Plan can answer how to build the exhibit; it cannot prove the proposal will pass reader-pull. |

Audit verdict:

```text
PASS_TO_PLAN_REVIEW_AFTER_DECISION_KERNEL_VALIDATION
```

## Planned Mini-Demo Artifact Contract

The future exhibit must contain exactly these reader-visible components:

| component | requirement | purpose |
| --- | --- | --- |
| Objective Contract | one concrete objective-output contract with reader/user, prior artifact, required delta, fake-progress modes, and validation target | shows what the controller is optimizing |
| failing proposal excerpt | one short proposal-front-door excerpt that fails the objective | shows the failure before intervention |
| BLOCK output | one compact review/gate output that blocks the failing excerpt | shows the controller can reject fake progress |
| repaired excerpt | one short repaired excerpt or exhibit-facing replacement | shows what changed |
| PASS output | one compact review/gate output that passes the repaired slice | shows the controller can recognize the repair under bounded criteria |
| saved-next-step resume example | one saved state or resume note showing the next frontier survives interruption | shows continuity, not just one-shot prose |

## Boundaries

The future exhibit must not:

- claim the AI-PostDoc product is implemented;
- claim product capability;
- claim proposal acceptance;
- claim implementation or production readiness;
- expand into an implementation spec;
- include raw governance tables except the tiny review outputs needed for the exhibit;
- require repository history to understand the point.

## Planned Review Order For Future Execution

1. Create the bounded exhibit artifact.
2. Run common-sense fresh-reader review on the rendered or reader-facing exhibit.
3. Run calibrated proposal reader-pull review.
4. Run hostile anti-hype/common-sense guardian review.
5. Close with `PASS`, `BLOCK`, or `REPAIR_BUDGET_EXHAUSTED`.

## Stop Condition For This Plan

Stop after:

- Decision Kernel validation evidence is present and accepted;
- this plan exists;
- hostile Claude plan review accepts or records a true review blocker;
- close record names the next execution frontier.

Do not create the mini-demo exhibit in this task.

## Expected Next Frontier If Accepted

```text
execute_bounded_artifact_level_mini_demo_exhibit_under_review_plan
```

## Non-Claims

This plan does not certify:

- product acceptance;
- proposal acceptance;
- product capability;
- implementation readiness;
- production readiness;
- thesis progress;
- BGS correctness;
- Snapshot authorization;
- monograph completion.
