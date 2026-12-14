# AI-PostDoc Post-Proposal First-Slice Contract Gate Patch Plan

Date:

```text
2026-06-04
```

Status:

```text
accepted_and_executed_bounded_gate
```

Validation evidence:

```text
accepted: true
selected_action_id: A_patch_gate_then_execute_contract_plan
candidate_action_count: 3
pruned_branch_count: 2
warnings: []
errors: []
```

Decision Kernel:

```text
docs/plans/ai_postdoc_post_proposal_first_slice_contract_gate_decision_plan_2026-06-04.json
```

## Objective

Install a reusable post-proposal transition gate so a proposal-class PASS authorizes only a bounded
first-slice build/review contract plan, not direct implementation, implementation-spec scaling,
approval probability, acceptance, readiness, or product-capability claims.

Then execute the newly installed gate on the current Workbench proposal package by creating and
reviewing a first-slice build/review contract plan.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the controller prevent a valid proposal-class pass from turning into unplanned implementation/spec work while still allowing a bounded first-slice build/review contract plan? |
| baseline/comparator | Current proposal front door plus proof exhibit passed proposal-class review and named `create_decision_kernel_for_one_week_first_slice_build_review_plan` as the next frontier, but the master program lacks an explicit post-pass transition gate. |
| primary pass/fail criterion | Master program, micro workflow, review architecture, skill, templates, and regression benchmark subplan install the post-proposal first-slice contract gate; hostile Claude accepts the controller patch; the current first-slice contract plan is created and reviewed under the new gate. |
| veto diagnostics | Patch authorizes direct implementation; patch treats proposal pass as implementation readiness; first-slice contract is vague or expands beyond the named fixture; Claude rejects; current execution starts coding/spec scaling; non-claims are missing. |
| explanatory diagnostics | Decision Kernel validation, search coverage, Claude review comments, first-slice contract review rows. |
| non-conclusions | No product acceptance, proposal acceptance, product capability, implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot authorization, or monograph completion. |
| preserved artifacts | `docs/AIpostdoc/reviews/post_proposal_first_slice_contract_gate_2026_06_04/close_record.md` and `docs/AIpostdoc/reviews/one_week_first_slice_build_review_contract_2026_06_04/close_record.md` |

## Skeptical Plan Audit

| risk | verdict | control |
| --- | --- | --- |
| wrong baseline | PASS | Baseline is the accepted proposal-class close record plus missing post-pass transition rule. |
| proxy metric promoted | PASS | Claude acceptance and first-slice contract review cannot certify product/proposal acceptance or readiness. |
| missing stop condition | PASS | Stop after controller patch/review and contract plan/review close records. |
| unfair comparison | PASS | The first-slice contract is reviewed as a planning artifact, not as a built prototype or product. |
| hidden assumption | PASS | The plan does not assume implementation should begin; it requires a later validated execution frontier. |
| stale context | PASS | Uses the June 4 proposal evidence-ladder close record as the live antecedent. |
| artifact answerability | PASS | The patch can answer transition discipline; it cannot prove product capability or implementation readiness. |

Audit verdict:

```text
PASS_TO_PATCH_AFTER_DECISION_KERNEL_VALIDATION
```

## Required Controller Patch

Patch:

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
docs/plans/ai_postdoc_regression_benchmark_subplan_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
docs/AIpostdoc/templates/post_proposal_first_slice_contract_gate_template.md
docs/AIpostdoc/templates/post_proposal_first_slice_contract_review_prompt_template.md
```

Add gate:

```text
Post-Proposal First-Slice Build/Review Contract Gate
```

Hard rule:

```text
A proposal-class PASS authorizes only a bounded first-slice build/review contract plan. It does not
authorize direct implementation, implementation-spec scaling, approval probability, acceptance,
readiness, product-capability claims, thesis progress, BGS correctness, Snapshot authorization, or
monograph completion.
```

Required contract rows:

```text
antecedent proposal-class pass path
artifact class remains proposal-pass-to-prototype-plan
one named fixture
fixture input
expected BLOCK behavior
same-artifact repair behavior
expected PASS behavior
interruption/resume behavior
minimal records/components allowed to be planned
pass/fail criteria for the future slice
review order for the future slice
stop condition before coding/spec scaling
non-claims
forbidden actions
exact next frontier
```

Failure labels:

```text
post_proposal_first_slice_contract_gate_missing
proposal_pass_used_as_direct_implementation_authorization
proposal_pass_used_as_implementation_readiness
implementation_spec_scaling_before_first_slice_contract_gate
first_slice_contract_plan_missing
first_slice_contract_not_fixture_bounded
first_slice_contract_expanded_into_product_build
proposal_proof_pass_overclaimed_as_product_capability
post_proposal_gate_review_skipped
```

## Claude Review

Create and run:

```text
docs/AIpostdoc/reviews/post_proposal_first_slice_contract_gate_2026_06_04/hostile_claude_review_prompt.md
```

Claude must try to reject the patch before accepting it and ask whether:

- the gate is installed in the master program, micro workflow, review architecture, skill,
  templates, and regression benchmark rule;
- a proposal-class PASS can still authorize direct implementation or implementation-spec scaling;
- the first-slice contract must be fixture-bounded;
- the gate protects against product/proposal/readiness/capability/thesis/BGS/Snapshot/monograph
  overclaims;
- future agents can bypass the gate after proposal reader-pull/proof review passes;
- the patch still allows a later validated execution plan after the contract plan passes;
- the patch avoids requiring already-built product evidence for the contract plan.

## Bounded Execution After Patch Acceptance

After controller review accepts, execute the new gate for the current package:

```text
docs/AIpostdoc/reviews/one_week_first_slice_build_review_contract_2026_06_04/first_slice_build_review_contract_plan.md
```

Review it with:

```text
docs/AIpostdoc/reviews/one_week_first_slice_build_review_contract_2026_06_04/hostile_contract_review_prompt.md
```

The contract plan may only define a future one-week local prototype/review slice for this fixture:

```text
Objective Contract + weak proposal opening
-> BLOCK with named missing field and saved same-artifact repair step
-> repaired opening
-> PASS
-> interruption/resume restores the saved next step
```

## Stop Condition

Stop after:

- Decision Kernel validation;
- controller patch;
- hostile Claude controller review acceptance or recorded blocker;
- first-slice contract plan;
- hostile Claude contract review acceptance or recorded blocker;
- close records with exact next frontier.

Do not start implementation, produce implementation-spec scaling, create a new PDF, estimate
approval probability, or claim acceptance/readiness/capability/thesis/BGS/Snapshot/monograph
progress.

## Execution Outcome

Controller patch review:

```text
round 01: invalid empty output
round 02: ACCEPT
```

Controller close record:

```text
docs/AIpostdoc/reviews/post_proposal_first_slice_contract_gate_2026_06_04/close_record.md
```

Bounded gate execution:

```text
docs/AIpostdoc/reviews/one_week_first_slice_build_review_contract_2026_06_04/first_slice_build_review_contract_plan.md
```

Contract review:

```text
PASS_POST_PROPOSAL_FIRST_SLICE_CONTRACT_GATE
```

Contract close record:

```text
docs/AIpostdoc/reviews/one_week_first_slice_build_review_contract_2026_06_04/close_record.md
```

Exact next frontier:

```text
create_decision_kernel_for_bounded_first_slice_execution_plan
```
