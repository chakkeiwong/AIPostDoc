# AI-PostDoc Proposal Persuasion / Reader Pull Gate Patch Plan

Date:

```text
2026-05-31
```

Status:

```text
controller_patch_execution_plan
```

Decision Kernel:

```text
docs/plans/ai_postdoc_proposal_persuasion_reader_pull_gate_decision_plan_2026-05-31.json
```

## Objective

Install a reusable Persuasive Proposal / Reader Pull Gate in the AI-PostDoc master program so a
proposal-class artifact cannot advance merely because it is understandable. For proposal, pitch,
panel-facing design, product-opening, thesis-introduction, and benchmark-proposal artifacts, the
controller must also require honest reader pull before implementation-spec scaling, approval
probability, proposal/product acceptance, thesis-introduction claims, implementation readiness,
production readiness, or product-capability claims.

This is controller repair only. It must not rewrite the May 31 proposal opening, create a new PDF,
or produce an implementation spec.

## Triggering Failure

Learning record:

```text
docs/AIpostdoc/reviews/proposal_persuasion_failure_2026_05_31/proposal_persuasion_failure_learning_record.md
```

Failure pattern:

```text
The May 31 prologue-led product body passed common-sense readability, but it was still dry,
unpersuasive, and did not honestly sell the product or create reader desire for the first build.
```

Controller diagnosis:

```text
The existing common-sense rendered-artifact gate establishes a comprehension floor. Proposal-class
artifacts also need a decision-winning reader-pull gate.
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the AI-PostDoc controller be repaired so proposal-class artifacts require honest reader pull after common-sense understanding and before implementation/spec/acceptance escalation? |
| baseline/comparator | Current common-sense rendered-artifact gate and May 31 dry-understandable Workbench PDF failure fixture. |
| primary pass/fail criterion | Hostile Claude review accepts that the gate is installed across controller surfaces, blocks dry-understandable proposals, prevents implementation-spec rush, protects backstage specs/audits, and avoids overclaiming. |
| veto diagnostics | Missing master-program authority; bypassable subplans; template-only patch; no May 31 fixture; persuasion allowed to become hype; backstage audit/spec artifacts forced to sell; any stronger product/proposal/readiness/thesis/BGS/Snapshot claim. |
| explanatory diagnostics | Search evidence for gate labels/template paths, Decision Kernel validation, whitespace and overclaim scan, Claude review objections. |
| non-conclusions | No local proposal rewrite, no new PDF, no implementation spec, no product capability, no proposal acceptance, no product acceptance, no implementation readiness, no production readiness, no thesis progress, no BGS correctness, no Snapshot authorization, no monograph completion. |
| preserved artifact | `docs/AIpostdoc/reviews/proposal_persuasion_reader_pull_gate_2026_05_31/patch_close_record.md` |

## Skeptical Plan Audit

| risk | verdict | control |
| --- | --- | --- |
| wrong baseline | PASS | Uses May 31 dry-understandable failure, not old unreadable PDF only. |
| proxy metric promoted | PASS | Template count, search hits, and Claude output are diagnostics; installed controller authority is required. |
| missing stop condition | PASS | Stop after validation, patch, hostile review or valid review-pending state, close record, and next frontier. |
| unfair comparison | PASS | Patch is not required to produce a persuasive proposal, only to enforce the gate. |
| hidden assumption | PASS | Persuasion means honest decision support, not hype. |
| stale context | PASS | Uses installed Phase -1/0/0.5/common-sense/MSX controller state. |
| artifact answerability | PASS | Controller files, templates, fixtures, and hostile review can answer the repair question. |

Audit verdict:

```text
PASS_TO_EXECUTION
```

## Patch Targets

Controller files:

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_regression_benchmark_subplan_2026-05-25.md
docs/plans/ai_postdoc_snapshot08_authorization_subplan_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
```

Templates to create:

```text
docs/AIpostdoc/templates/persuasive_proposal_reader_pull_gate_template.md
docs/AIpostdoc/templates/persuasive_proposal_persona_prompt_template.md
docs/AIpostdoc/templates/proposal_reader_pull_aggregation_template.md
```

Fixture to create or update:

```text
docs/AIpostdoc/regression_fixtures/proposal_persuasion_reader_pull_failures_2026-05-31.md
```

Review package:

```text
docs/AIpostdoc/reviews/proposal_persuasion_reader_pull_gate_2026_05_31/
```

## Gate Contract

The Persuasive Proposal / Reader Pull Gate applies to:

```text
product proposals
panel-facing design documents
thesis introductions
research pitches
benchmark proposals
product-opening sections
other proposal-class front-door artifacts
```

It does not apply to:

```text
backstage audit appendices
raw trace ledgers
schema references
narrow implementation specs
deterministic fixture ledgers
```

Backstage artifacts must be clear and useful, but they are not required to sell. They may support a
proposal that has already passed the reader-pull gate.

Required tests:

```text
What is being sold?
Why should the reader care?
Why now?
Why this product?
What pain does it remove?
What is the first concrete proof?
Would a skeptical reader keep reading?
Would they fund/build/review the next slice?
What sentence creates reader pull?
What paragraph feels like compliance theater?
Is the proposal honest, or does it hype beyond evidence?
Does the proposal connect reader desire to a concrete first build/test?
```

Hard rule:

```text
If a proposal-class artifact is understandable but not persuasive, it has not passed proposal-class
review. It must not advance to implementation spec, approval probability, proposal acceptance,
product acceptance, thesis-introduction claims, product capability claims, implementation
readiness, or production readiness.
```

Failure labels:

```text
persuasive_proposal_reader_pull_gate_missing
comprehension_floor_passed_persuasion_gate_missing
proposal_artifact_understandable_but_not_persuasive
common_sense_pass_substituted_for_reader_pull
implementation_spec_rush_before_persuasive_front_door
dry_safety_substituted_for_honest_selling
compliance_theater_substituted_for_proposal_pull
persuasion_confused_with_hype
proposal_reader_desire_missing
backstage_artifact_forced_to_sell
```

## Review Plan

Create a hostile Claude review prompt:

```text
docs/AIpostdoc/reviews/proposal_persuasion_reader_pull_gate_2026_05_31/hostile_claude_review_prompt_round_01.md
```

Run:

```text
claude -p "$(cat docs/AIpostdoc/reviews/proposal_persuasion_reader_pull_gate_2026_05_31/hostile_claude_review_prompt_round_01.md)"
```

Target:

```text
ai_postdoc_persuasive_proposal_reader_pull_controller_patch_review
```

Maximum rounds:

```text
3
```

Claude must try to reject before accepting. It must ask:

- Is the gate installed in the master program and subplans, not just a side note?
- Can a dry but understandable proposal still pass?
- Can common-sense review substitute for reader pull?
- Can implementation spec work run before persuasive proposal review?
- Can persuasion become unsupported hype?
- Are backstage specs/audit appendices protected from inappropriate sales criteria?
- Would this patch have caught the May 31 failure?
- Does the patch avoid overclaiming?

Valid rejection triggers must be patched and rerun within budget. Invalid or no-verdict responses
must be rerun or tightened within budget.

## Stop Condition

Stop after:

```text
Decision Kernel validates;
patch targets are updated;
templates and regression fixture exist;
hostile Claude review accepts or a valid review-pending infrastructure note is recorded;
local hygiene checks pass;
close record names the exact next frontier.
```

## Non-Claims

This patch must not claim:

- product acceptance;
- proposal acceptance;
- product capability;
- implementation readiness;
- production readiness;
- thesis progress;
- BGS correctness;
- Snapshot authorization;
- monograph completion.
