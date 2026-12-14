# AI-PostDoc Experience-To-Controller Learning Loop Patch Plan

Date: 2026-05-30
Status: plan before Claude review

## Objective

Patch the AI-PostDoc master program so local artifact attempts are not treated as the main
mission. The main mission is reusable AI-PostDoc capability: a controller that learns from BGS,
industrial-design failures, Checkbox Opera, and future document attempts.

The intended patch should install a reusable learning loop:

```text
experience or failure
-> human/common-sense diagnosis
-> agent-behavior cause
-> controller lesson
-> plan/template/skill/regression patch
-> small test artifact when needed
-> fresh rendered-artifact/common-sense review when reader-facing
-> reusable AI-PostDoc learning verdict
```

This plan is not an execution patch. It does not modify the master program yet. It creates the
reviewed plan for that patch.

## Scope Boundary

This plan is for AI-PostDoc master-program architecture only.

It must not claim:

```text
BGS correctness
AI-PostDoc product capability
product acceptance
implementation readiness
production readiness
thesis progress
monograph completion
proposal acceptance
Snapshot authorization
```

It must not produce a new product/design/thesis PDF. Any future rendered artifact is a test vehicle
only after the learning-loop patch is installed.

Conversation rule note: `memory.md` governs our conversation. The master-program patch must not
copy conversation-only rules verbatim as product governance. It should translate the reusable
principle:

```text
local work must produce reusable controller-learning evidence before it can support AI-PostDoc
capability claims or future controller defaults
```

## Current Baseline

Current installed controller surfaces already include:

- Phase -1 Reader Discovery / Narrative Prototype.
- Phase 0 Objective Lock From Narrative Prototype.
- Phase 0.5 Prologue Integration / Reader Contract Compiler.
- Common-Sense Rendered-Artifact Review Gate.
- Step 0 durable literature/foundation corpus.
- MS01-MS06 foundation substrate block.
- Reader-understanding contract after thin substrate block.
- BGS, common-sense, and industrial-design failure labels/regression fixtures.

The gap is that these controls still focus mainly on producing or blocking artifacts. They do not
yet require a durable learning extraction after each serious local artifact attempt:

```text
What did this attempt teach us about how AI-PostDoc should plan, explain, review, recover, and
avoid fake progress?
```

## Required Master-Program Patch

Add a new controller stage after Phase 0.75 and before formal governance or local artifact scaling:

```text
0.9. Experience-To-Controller Learning Loop
```

Stage 0.9 should be required after any serious local artifact attempt, failed rendered artifact,
BGS repair, industrial-design proposal attempt, humorous retrospective used as evidence, or
common-sense review result that reveals an agent behavior lesson.

Stage 0.9 should produce:

```text
experience_learning_record.md
controller_lesson_translation_gate.md
regression_fixture_delta.md
template_or_skill_patch_plan.md
small_test_artifact_contract.md, when needed
learning_verdict.md
```

The stage is non-authoritative for product progress. It can authorize a controller patch plan, not
product acceptance.

## Required Gate Rows

Add a `Controller-Learning Translation Gate` with pass/fail rows:

| row | pass condition |
| --- | --- |
| local experience | concrete artifact attempt, failure, review, or surprising success named |
| common-sense observation | what a fresh or ordinary reader/user could or could not understand |
| agent-behavior cause | planning, prompting, review, substrate, or execution behavior that produced the outcome |
| reusable controller lesson | rule generalizes beyond the local case |
| target controller surface | master program, subplan, template, skill, review prompt, or regression fixture named |
| anti-overfit check | explains why the lesson is not just local BGS/design taste |
| regression fixture | positive or negative fixture that would catch recurrence |
| test vehicle | smallest future artifact or benchmark needed to test the lesson, if any |
| non-claims | states what the lesson does not certify |
| next frontier | plan patch, execution patch, test artifact, or stop certificate named |

Missing rows block with:

```text
controller_learning_translation_gate_missing
local_artifact_substituted_for_controller_learning
lesson_overfit_to_local_case
controller_surface_not_named
regression_fixture_missing_for_controller_lesson
learning_verdict_missing
```

## Hard Rule To Add

Add this rule to the master program:

```text
A local artifact attempt is not AI-PostDoc progress unless it either passes a declared capability
benchmark or produces a reusable controller-learning record that changes or validates the
AI-PostDoc process code.
```

Add a second rule:

```text
If a side artifact, humorous retrospective, failed proposal, or reader review explains AI-PostDoc
better than the formal controller does, the next action is controller-learning extraction before
document scaling.
```

## Files To Patch In Execution Task

The future execution patch should update these files:

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
docs/plans/ai_postdoc_regression_benchmark_subplan_2026-05-25.md
docs/plans/ai_postdoc_snapshot08_authorization_subplan_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
docs/AIpostdoc/templates/ai_postdoc_micro_step_contract_template.md
docs/AIpostdoc/templates/automatic_execution_state_template.md
docs/AIpostdoc/templates/bgs_benchmark_micro_step_status_template.md
```

Create these templates:

```text
docs/AIpostdoc/templates/experience_learning_record_template.md
docs/AIpostdoc/templates/controller_lesson_translation_gate_template.md
docs/AIpostdoc/templates/regression_fixture_delta_template.md
docs/AIpostdoc/templates/small_test_artifact_contract_template.md
docs/AIpostdoc/templates/learning_verdict_template.md
```

Create or extend regression fixtures:

```text
docs/AIpostdoc/regression_fixtures/experience_to_controller_learning_failures_2026-05-30.md
```

## Subplan Changes

### Micro-Gated Workflow

Add a reusable micro-step:

```text
MSX controller-learning extraction
```

This micro-step should trigger when:

- a local artifact succeeds or fails in a surprising way;
- a reader-facing artifact fails common-sense review;
- a side artifact outperforms a formal artifact;
- a review detects governance compliance without comprehension;
- a benchmark or BGS repair produces a new controller lesson.

It must block progress claims unless the learning record either produces a controller patch plan or
states that no reusable lesson exists with evidence.

### Review Architecture

Add review target:

```text
ai_postdoc_controller_learning_review
```

The review must reject if:

- the record only summarizes the local artifact;
- the reusable controller lesson is missing;
- no controller surface is named;
- no regression fixture or anti-overfit check exists;
- common-sense review success is treated as product capability;
- Claude/governance acceptance is treated as the lesson.

### Regression Benchmark Subplan

Add regression fixtures:

- Checkbox Opera clearer than formal AI-PostDoc design proposal.
- BGS governance/substrate work that correctly blocked but still risked table ritual.
- Industrial-design PDF failure where a small readable core was buried under unreadable support.

Each fixture should ask:

```text
Would the controller force extraction of a reusable lesson before the next artifact sprint?
```

### Skill Spec

Patch the AI-PostDoc skill to require:

```text
before local artifact scaling, ask whether the current work is teaching the controller anything
reusable; if yes, create the learning record and patch/test plan before continuing
```

The skill must also preserve the existing boundary:

```text
BGS-only work, clean-benchmark-only work, Snapshot 08, and local design documents do not certify
product capability.
```

## Review Contract

Create and run a hostile Claude plan-review prompt with:

| field | value |
| --- | --- |
| target class | `ai_postdoc_experience_to_controller_learning_loop_plan_review` |
| exact command/model | `claude -p --model claude-opus-4-7 --effort max '<prompt>'` |
| maximum rounds | 5 |
| valid rejection handling | patch this plan and rerun |
| invalid/no-verdict handling | rerun, tighten prompt, or embed inspection transcript |
| stop on | `ACCEPT`, max-round non-acceptance, infrastructure blocker with no independent plan work |

Claude must try to reject before accepting.

It must ask:

- Does this plan actually install a reusable controller-learning loop, or only produce a better design doc?
- Are master program, subplans, templates, skill spec, and regression fixtures all named?
- Does it preserve conversation-only memory as conversation-only, while translating the reusable principle correctly?
- Can future agents still treat local artifacts as progress without a learning record?
- Can common-sense review success substitute for controller-learning extraction?
- Can BGS or industrial-design local repair still imply product capability?
- Would this have forced a lesson extraction after Checkbox Opera, the industrial-design PDF failure, and the current BGS blocked-substrate state?
- Does it avoid BGS correctness, product acceptance, implementation readiness, production readiness, thesis progress, and monograph completion claims?

## Planned Execution Frontier After Plan Acceptance

If Claude accepts this plan, the next exact frontier is:

```text
EXECUTE_EXPERIENCE_TO_CONTROLLER_LEARNING_LOOP_PATCH
```

That execution task should patch the named master/subplan/template/skill/regression files, then run
Claude execution review under:

```text
ai_postdoc_experience_to_controller_learning_loop_execution_review
```

No design document, thesis PDF, BGS prose, or product artifact should be produced before that patch
is installed and reviewed.

## Plan Non-Claims

This plan does not:

```text
patch the master program
accept the controller
certify reusable AI-PostDoc product capability
certify any BGS scientific result
authorize Snapshot 08
authorize thesis prose
authorize design PDF generation
authorize implementation
authorize production readiness
```
