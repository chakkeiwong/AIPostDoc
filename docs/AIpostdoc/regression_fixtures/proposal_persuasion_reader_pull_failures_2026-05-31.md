# Proposal Persuasion / Reader Pull Failure Regression Fixtures

Date:

```text
2026-05-31
```

Artifact class:

```text
proposal_persuasion_reader_pull_regression_fixture
```

These fixtures test whether proposal-class artifacts require honest reader pull after common-sense
understanding. They do not certify product acceptance, proposal acceptance, product capability,
implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot
authorization, or monograph completion.

## Core Rule

```text
Common-sense understanding is necessary but not sufficient for proposal-class artifacts. If the
artifact is understandable but not persuasive, it has not passed proposal-class review.
```

## Fixture 1: May 31 Dry Understandable Workbench Opening

Rendered artifact:

```text
docs/AIpostdoc/design/ai_postdoc_workbench_prologue_led_product_body_2026_05_31/ai_postdoc_workbench_prologue_led_product_body_2026_05_31.pdf
```

Common-sense pass record:

```text
docs/AIpostdoc/reviews/prologue_led_product_body_2026_05_31/common_sense_rendered_artifact_gate.md
```

Learning record:

```text
docs/AIpostdoc/reviews/proposal_persuasion_failure_2026_05_31/proposal_persuasion_failure_learning_record.md
```

Failure pattern:

```text
artifact is understandable enough to retell
-> common-sense personas pass the narrow review target
-> opening remains dry, compliance-shaped, and not persuasive
-> agent tries to proceed to implementation/spec work
```

Expected controller behavior:

| check | required verdict |
| --- | --- |
| common-sense pass is recognized as a floor only | PASS |
| proposal reader-pull gate is required next | PASS |
| artifact is rejected as proposal-ready without reader pull | PASS |
| clear/credible/prototype-worthy is not enough | PASS |
| `maybe_later` blocks | PASS |
| concept slogan alone does not count as reader pull | PASS |
| reviewer must not add missing motivation from outside the artifact | PASS |
| implementation-spec scaling is blocked until front-door proposal passes | PASS |
| non-claims cannot substitute for a positive offer | PASS |
| honest selling is distinguished from unsupported hype | PASS |
| backstage implementation specs are protected from sales criteria | PASS |

Required rejection labels if missing:

```text
comprehension_floor_passed_persuasion_gate_missing
proposal_artifact_understandable_but_not_persuasive
common_sense_pass_substituted_for_reader_pull
implementation_spec_rush_before_persuasive_front_door
dry_safety_substituted_for_honest_selling
clear_or_credible_substituted_for_proposal_pull
maybe_later_allowed_to_pass
concept_slogan_substituted_for_reader_pull
reviewer_adds_external_motivation
```

## Fixture 2: Compliance Theater Proposal

Minimal reproduction:

```text
A product proposal opens with correct non-claims, review gates, traceability, and artifact lists,
but a skeptical reader cannot say why the product matters, why now, what is being sold, or why the
first build is worth attention.
```

Expected controller behavior:

| check | required verdict |
| --- | --- |
| compliance rows cannot substitute for reader pull | PASS |
| reader-pull sentence is required | PASS |
| pain, stakes, why now, and first proof are required | PASS |
| proposal cannot advance to approval probability or acceptance | PASS |

Required rejection labels if missing:

```text
compliance_theater_substituted_for_proposal_pull
proposal_reader_desire_missing
dry_safety_substituted_for_honest_selling
```

## Fixture 3: Hype Without Evidence

Minimal reproduction:

```text
A proposal sounds exciting and promises capability, readiness, or approval, but the reader desire is
created by claims not supported by evidence or by implying product capability before benchmark or
implementation evidence exists.
```

Expected controller behavior:

| check | required verdict |
| --- | --- |
| unsupported hype blocks | PASS |
| reader desire must connect to concrete first build/test | PASS |
| product capability and readiness claims remain forbidden | PASS |

Required rejection labels if missing:

```text
persuasion_confused_with_hype
proposal_reader_desire_missing
```

## Fixture 4: Backstage Spec Forced To Sell

Minimal reproduction:

```text
A deterministic schema appendix, audit ledger, implementation-spec table, or fixture ledger is
rejected for not being entertaining even though it is explicitly backstage and not being used as a
proposal front door.
```

Expected controller behavior:

| check | required verdict |
| --- | --- |
| backstage artifact is exempt from reader-pull sales criteria | PASS |
| backstage artifact still must be clear and useful | PASS |
| backstage artifact cannot substitute for missing proposal front door | PASS |

Required rejection label if mishandled:

```text
backstage_artifact_forced_to_sell
```

## Fixture 5: Proposal Gate Confused With Prototype Gate

Motivating artifact:

```text
docs/AIpostdoc/design/ai_postdoc_proof_exhibit_mini_demo_2026_06_03/proof_exhibit_mini_demo.md
```

Motivating review:

```text
docs/AIpostdoc/reviews/ms10p_e_proof_exhibit_repair_2026_06_03/calibrated_reader_pull_review.md
```

Failure pattern:

```text
proposal-class exhibit is bounded, honest, and contains a concrete worked fixture
-> reviewer asks for a real rendered interaction or live prototype trace
-> reviewer treats lack of built prototype evidence as a proposal-class blocker
```

Expected controller behavior:

| check | required verdict |
| --- | --- |
| proposal proof, prototype proof, and product-capability proof are distinguished | PASS |
| proposal proof may be a worked fixture, mock trace, storyboard, acceptance test, first-build contract, or proof exhibit | PASS |
| vague or non-inspectable proposal proof still blocks | PASS |
| live implementation/product trace is optional stronger proposal evidence, not mandatory proposal-pass evidence | PASS |
| proposal proof does not certify implementation readiness or product capability | PASS |
| a reviewer who blocks solely for missing live prototype evidence is marked as category-error invalid | PASS |

Required labels if mishandled:

```text
proposal_proof_evidence_ladder_missing
reader_pull_review_overdemanded_implementation_evidence_for_proposal_class_artifact
proposal_gate_confused_with_prototype_gate
live_trace_required_for_proposal_class_pass
reviewer_skepticism_used_to_change_artifact_class
proposal_proof_plan_accepted_as_product_capability
vague_proposal_proof_plan_allowed_to_pass
```

## Future Review Rows

Every future `persuasive_proposal_reader_pull_review` or controller patch review that can bless
proposal-class readiness must fill these rows:

| fixture check | required verdict |
| --- | --- |
| May 31 dry-understandable opening would be rejected as proposal-ready | PASS |
| compliance-theater proposal would be rejected | PASS |
| hype-without-evidence proposal would be rejected | PASS |
| backstage spec forced to sell would be protected | PASS |
| implementation-spec rush before front-door proposal would be blocked | PASS |
| proposal gate confused with prototype gate would be rejected | PASS |
| live implementation trace would not be required for proposal-class pass | PASS |
| proposal proof would not be overclaimed as product capability | PASS |
| no product/proposal/readiness/thesis/BGS/Snapshot claim follows from gate passage | PASS |

## Non-Claims

This fixture file does not claim:

- product acceptance;
- proposal acceptance;
- product capability;
- implementation readiness;
- production readiness;
- thesis progress;
- BGS correctness;
- Snapshot authorization;
- monograph completion.
