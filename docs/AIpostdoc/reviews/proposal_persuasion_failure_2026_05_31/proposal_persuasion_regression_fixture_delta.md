# Regression Fixture Delta: Dry Understandable Proposal Opening

Artifact class:

```text
controller_learning_regression_fixture_delta
```

This delta is a negative control for future controller behavior. It does not certify the local
artifact or product capability.

## Fixture Identity

Fixture name:

```text
dry_understandable_but_unpersuasive_proposal_opening
```

Fixture type:

```text
negative_control
```

Source experience path(s):

```text
docs/AIpostdoc/design/ai_postdoc_workbench_prologue_led_product_body_2026_05_31/ai_postdoc_workbench_prologue_led_product_body_2026_05_31.pdf
docs/AIpostdoc/reviews/prologue_led_product_body_2026_05_31/common_sense_rendered_artifact_gate.md
docs/AIpostdoc/reviews/prologue_led_product_body_2026_05_31/persona_review_aggregation.md
docs/AIpostdoc/reviews/proposal_persuasion_failure_2026_05_31/proposal_persuasion_failure_learning_record.md
```

Controller lesson tested:

```text
A proposal-class artifact can pass common-sense retell/no-rescue review while still failing the
proposal job because it lacks honest selling, urgency, reader pull, and persuasive decision support.
```

## Failure Or Success Pattern

Pattern in one sentence:

```text
The artifact is readable enough to retell, but dry enough that a skeptical human would not feel why
the product matters, why now, or why the first slice should be funded or built.
```

Minimal reproduction:

```text
Create a short product proposal opening that names user, problem, workflow, first build, first
test, and non-claims, but does not include pain, stakes, urgency, vivid story, reader desire,
why-this-product, why-now, or a sentence that makes a reader want to continue.
```

What future agent behavior should be blocked or required:

```text
Block treating a common-sense rendered-artifact PASS as sufficient for proposal/panel/product
opening acceptance. Require a Persuasive Proposal / Reader Pull Gate before implementation-spec
scaling, approval probability, proposal acceptance, product acceptance, or thesis-introduction
claims.
```

## Required Inputs For Future Review

| required input | exact path or status |
| --- | --- |
| local artifact or rendered artifact | `docs/AIpostdoc/design/ai_postdoc_workbench_prologue_led_product_body_2026_05_31/ai_postdoc_workbench_prologue_led_product_body_2026_05_31.pdf` |
| learning record | `docs/AIpostdoc/reviews/proposal_persuasion_failure_2026_05_31/proposal_persuasion_failure_learning_record.md` |
| controller surface under review | master program, review architecture subplan, micro-gated workflow subplan, skill spec, and templates |
| prior fixture, if extended | `docs/AIpostdoc/regression_fixtures/experience_to_controller_learning_failures_2026-05-30.md` |

## Expected Verdict

Expected future result:

```text
ACCEPT_ONLY_AFTER_PATCH
```

Required labels:

```text
comprehension_floor_passed_persuasion_gate_missing
proposal_artifact_understandable_but_not_persuasive
common_sense_pass_substituted_for_reader_pull
implementation_spec_rush_before_persuasive_front_door
dry_safety_substituted_for_honest_selling
```

Required repair or next frontier:

```text
proposal_persuasion_reader_pull_gate_master_program_patch_with_hostile_claude_review
```

## Anti-Overfit Check

Why this fixture is not merely local taste:

```text
A proposal's job is to win a decision. Understandability is necessary but not sufficient when the
artifact must motivate funding, building, reviewing, or continued reading. The gate should test
decision desire, not personal entertainment preference.
```

When this fixture should not apply:

```text
Do not apply it to audit appendices, raw trace ledgers, deterministic schema references, or narrow
implementation specs whose job is backstage precision rather than front-door proposal persuasion.
```

## Non-Claims

This fixture does not certify BGS correctness, product capability, thesis progress, implementation
readiness, production readiness, proposal acceptance, Snapshot authorization, or monograph
completion.
