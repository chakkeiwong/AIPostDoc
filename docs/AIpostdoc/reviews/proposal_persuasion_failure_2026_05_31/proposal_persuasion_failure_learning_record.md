# Proposal Persuasion Failure Learning Record

Artifact class:

```text
controller_learning_record
```

Date:

```text
2026-05-31
```

This record is non-authoritative for BGS correctness, product acceptance, product capability,
thesis progress, implementation readiness, production readiness, proposal acceptance, Snapshot
authorization, and monograph completion.

## Trigger

Local experience, artifact, review, or surprising success:

```text
The May 31 prologue-led product body retry passed common-sense rendered-artifact review, but the PI
judged the opening as only somewhat readable and not entertaining, attractive, or persuasive as a
production proposal opening.
```

Path(s):

```text
docs/AIpostdoc/design/ai_postdoc_workbench_prologue_led_product_body_2026_05_31/ai_postdoc_workbench_prologue_led_product_body_2026_05_31.pdf
docs/AIpostdoc/reviews/prologue_led_product_body_2026_05_31/common_sense_rendered_artifact_gate.md
docs/AIpostdoc/reviews/prologue_led_product_body_2026_05_31/prologue_led_product_body_completion_note.md
```

Why this is not just routine execution:

```text
The patched master program did what it was explicitly asked to do: it produced an artifact that
fresh personas could understand. The user's critique exposed that the explicit standard was too
weak for the artifact class. A proposal must not merely be understood; it must honestly sell a
decision.
```

## Fresh Observation

What a fresh or ordinary reader/user could understand:

```text
The Workbench is a repository-local control loop for AI-agent research work. It keeps objective,
reader, decision, forbidden claims, diagnostics, same-artifact repair, review routing, and frontier
memory executable.
```

What they could not understand or feel:

```text
Why they should want this product now; why this is exciting or necessary rather than merely tidy;
what makes the first slice worth funding, building, or continuing to read; what sentence or story
creates desire for the product.
```

First confusion or common-sense failure:

```text
The artifact is legible but emotionally and rhetorically flat. It reads like a safe control note,
not like a proposal opening trying to win a skeptical human decision.
```

If this came from a rendered artifact review, rendered artifact supplied:

```text
PDF_derived_text
```

## Agent-Behavior Cause

Observed behavior:

```text
artifact_class_error
```

Cause in plain language:

```text
The controller had installed a floor for comprehension and no-rescue readability, but it had not
installed a positive proposal standard for selling: pain, stakes, urgency, reader desire,
why-this-product, why-now, first proof, and a reason to keep reading.
```

Why the current controller allowed or encouraged it:

```text
Phase -1, Phase 0, Phase 0.5, and the common-sense rendered-artifact gate ask whether a fresh
reader can retell the artifact, identify the reader, identify the decision, and name the first
action. They do not require a proposal artifact to create reader pull, persuasive tension, or
fund/build/review desire. The non-claim discipline also biases agents toward dry defensive prose
unless the controller explicitly distinguishes honest selling from hype.
```

Why a human noticed it:

```text
Humans evaluate proposals partly by whether the opening makes the project feel worth attention.
The persona gate asked whether the artifact was understandable, not whether a skeptical reader
would want to keep reading, fund the next slice, or believe the product matters.
```

## Reusable Lesson Candidate

Proposed lesson:

```text
For proposal, pitch, panel-facing product-design, and product-opening artifacts, common-sense
understanding is a floor, not the acceptance target. The controller must require a Persuasive
Proposal / Reader Pull Gate before implementation-spec scaling or proposal acceptance.
```

Why this generalizes beyond the local case:

```text
AI-PostDoc will repeatedly produce artifacts whose job is to win a reader decision: product
proposals, research proposals, thesis introductions, benchmark pitches, fund/build decisions, and
panel-facing design documents. In those classes, an understandable but dry artifact can still fail
the artifact's real job.
```

Anti-overfit check:

```text
The lesson is not "make every document entertaining." It applies when the artifact class is a
proposal, pitch, product opening, panel-facing design document, or thesis introduction whose job is
to create belief, desire, and a decision. It does not apply to audit appendices, raw trace ledgers,
schema references, or narrow implementation specs except that those should support the proposal
without becoming the front door.
```

Counterexample where this lesson should not apply:

```text
A backend API schema appendix or deterministic fixture ledger can be dry if it is clear, complete,
and positioned backstage. It should not be forced to sell the product.
```

## Target Controller Surface

Surface to change or validate:

```text
master_program
review_architecture_subplan
micro_gated_workflow_subplan
regression_benchmark_subplan
skill_spec
template
review_prompt
regression_fixture
```

Exact file(s):

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_regression_benchmark_subplan_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
docs/AIpostdoc/templates/common_sense_rendered_artifact_gate_template.md
docs/AIpostdoc/templates/persona_review_aggregation_template.md
docs/AIpostdoc/templates/product_design_comparator_rubric_template.md
```

Expected process-code delta:

```text
Add a Persuasive Proposal / Reader Pull Gate for proposal-class artifacts after common-sense
understanding and before implementation-spec scaling, approval probability, proposal acceptance,
product acceptance, or thesis-introduction claims.
```

## Required Regression Or Test

Regression fixture delta:

```text
docs/AIpostdoc/reviews/proposal_persuasion_failure_2026_05_31/proposal_persuasion_regression_fixture_delta.md
```

Small test artifact needed?

```text
yes
```

If yes, test artifact contract path:

```text
Future patch plan should include a small paired test: dry-understandable proposal opening versus
persuasive-but-honest proposal opening, reviewed by fresh personas for reader pull and decision
desire.
```

If no, fixture-not-needed reason:

```text
not_applicable
```

## Non-Claims

This record does not certify:

- local artifact quality;
- product capability;
- BGS correctness;
- thesis progress;
- implementation or production readiness;
- proposal/panel acceptance;
- Snapshot authorization.

## Learning Verdict Pointer

Learning verdict path:

```text
docs/AIpostdoc/reviews/proposal_persuasion_failure_2026_05_31/proposal_persuasion_learning_verdict.md
```

Next frontier:

```text
proposal_persuasion_reader_pull_gate_master_program_patch_with_hostile_claude_review
```
