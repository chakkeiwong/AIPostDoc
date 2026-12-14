# AI-PostDoc Proposal Proof Evidence Ladder Patch Plan

Date:

```text
2026-06-03
```

Status:

```text
accepted_after_claude_review
```

Decision Kernel:

```text
docs/plans/ai_postdoc_proposal_proof_evidence_ladder_decision_plan_2026-06-03.json
```

Validation evidence:

```text
verdict: accepted
selected_action_id: A_patch_evidence_ladder_with_review
candidate_action_count: 3
pruned_branch_count: 2
warnings: []
errors: []
```

## Objective

Patch the AI-PostDoc reader-pull controller so proposal-class artifacts are judged by a proposal
proof standard, not by prototype or product proof standards.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the controller prevent skeptical reviewers from requiring live implementation/product traces as a condition for proposal-class PASS, while still blocking vague proposals with no concrete proof plan? |
| baseline/comparator | Current reader-pull templates demand "first concrete proof" and action pull, but do not define an artifact-class evidence ladder; the June 3 reader-pull review over-demanded a real rendered interaction/live prototype trace from a proposal-class exhibit. |
| primary pass/fail criterion | Master program, micro workflow, review architecture, skill, templates, and regression fixture define proposal/prototype/product proof levels and failure labels; hostile Claude accepts the patch. |
| veto diagnostics | Patch makes proposal review too lenient; patch still allows live trace to be mandatory for proposal pass; patch treats proposal proof as product capability; patch only updates a side note; hostile Claude rejects; local exhibit rewrite is performed in this task. |
| explanatory diagnostics | Decision Kernel validation, search coverage, Claude review comments. |
| non-conclusions | No product acceptance, proposal acceptance, product capability, implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot authorization, or monograph completion. |
| preserved artifact | `docs/AIpostdoc/reviews/proposal_proof_evidence_ladder_2026_06_03/close_record.md` |

## Skeptical Plan Audit

| risk | verdict | control |
| --- | --- | --- |
| wrong baseline | PASS | Baseline is the installed reader-pull/proof-exhibit stack plus the June 3 over-demanded live-trace review, not generic dissatisfaction. |
| proxy metric promoted | PASS | Claude acceptance and search hits certify only controller patch evidence. |
| missing stop condition | PASS | Stop after patch, hostile Claude review, and close record. |
| unfair comparison | PASS | Proposal artifacts are not compared to built prototypes; vague proposals still block. |
| hidden assumption | PASS | Live traces are optional stronger evidence for proposals, mandatory only when artifact class claims prototype/product proof. |
| stale context | PASS | Uses the immediately preceding MS10P-E close record and reader-pull block. |
| artifact answerability | PASS | The patch can answer artifact-class calibration; it cannot prove the product or proposal is accepted. |

Audit verdict:

```text
PASS_TO_PATCH_AFTER_DECISION_KERNEL_VALIDATION
```

## Required Patch

Patch:

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
docs/AIpostdoc/templates/persuasive_proposal_reader_pull_gate_template.md
docs/AIpostdoc/templates/persuasive_proposal_persona_prompt_template.md
docs/AIpostdoc/templates/proposal_reader_pull_aggregation_template.md
docs/AIpostdoc/templates/proof_exhibit_repair_template.md
docs/AIpostdoc/regression_fixtures/proposal_persuasion_reader_pull_failures_2026-05-31.md
```

Add evidence ladder:

| artifact class | acceptable proof standard | must not require |
| --- | --- | --- |
| proposal-class proof | concrete worked fixture, mock trace, storyboard, acceptance test, first-build contract, or proof exhibit showing expected inputs/outputs | already-built live product, executable prototype, repeated benchmarks |
| prototype-class proof | rendered/live interaction, executable trace, smoke output, or local run evidence for the claimed prototype behavior | production hardening or repeated product-capability benchmarks |
| product-capability proof | repeated benchmark/use-case evidence, robustness checks, comparison evidence, and failure analysis | proposal-only mock evidence |

Hard rule:

```text
A proposal may be blocked for lacking a concrete first-build proof plan. It must not be blocked
merely because the product has not already been built.
```

Failure labels:

```text
proposal_proof_evidence_ladder_missing
reader_pull_review_overdemanded_implementation_evidence_for_proposal_class_artifact
proposal_gate_confused_with_prototype_gate
live_trace_required_for_proposal_class_pass
reviewer_skepticism_used_to_change_artifact_class
proposal_proof_plan_accepted_as_product_capability
vague_proposal_proof_plan_allowed_to_pass
```

## Claude Review

Create and run:

```text
docs/AIpostdoc/reviews/proposal_proof_evidence_ladder_2026_06_03/hostile_claude_review_prompt.md
```

Claude must try to reject the patch before accepting it and ask whether:

- proposal proof, prototype proof, and product-capability proof are distinguished;
- proposal reviews can still block vague proof plans;
- live prototype traces are optional stronger evidence, not mandatory proposal-pass evidence;
- proposal proof cannot be overclaimed as product capability;
- the patch is installed in master program, subplans, skill, templates, and regression fixture;
- this would have rejected the June 3 over-demanded live-trace review reason as a category error;
- the patch avoids product/proposal/readiness/capability/thesis overclaims.

## Stop Condition

Stop after:

- Decision Kernel validation;
- patching;
- hostile Claude review acceptance or recorded blocker;
- close record with exact next frontier.

Do not rewrite the proof exhibit, create implementation spec, produce a new PDF, or rerun proposal
acceptance in this task.

## Execution Outcome

Controller patch:

```text
installed across required surfaces
```

Claude review:

```text
round 01: invalid no-verdict response
round 02: REJECT, live closeout still preserved the invalid live-trace blocker
round 03: REJECT, Claude inspection failure
round 04: REJECT, aggregation/proof-exhibit templates lacked full ladder/non-claim lines
round 05: ACCEPT
```

Post-repair validation:

```text
Decision Kernel validation: accepted
tests/test_decision_kernel.py: 12 passed
```

Close record:

```text
docs/AIpostdoc/reviews/proposal_proof_evidence_ladder_2026_06_03/close_record.md
```

## Non-Claims

This task does not certify:

- product acceptance;
- proposal acceptance;
- product capability;
- implementation readiness;
- production readiness;
- thesis progress;
- BGS correctness;
- Snapshot authorization;
- monograph completion.
