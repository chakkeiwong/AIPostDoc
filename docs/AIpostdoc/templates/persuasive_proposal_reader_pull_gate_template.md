# Persuasive Proposal / Reader Pull Gate Template

Gate status:

```text
PENDING | PASS | BLOCK
```

Rendered artifact:

```text
<rendered_artifact_path>
```

Artifact class:

```text
product_proposal | panel_facing_design | thesis_introduction | research_pitch | benchmark_proposal | product_opening | other_proposal_class | backstage_support_not_applicable
```

Common-sense rendered-artifact gate:

```text
<path_and_verdict>
```

## Applicability

This gate applies only to proposal-class front-door artifacts. It runs after common-sense
rendered-artifact review passes and before implementation-spec scaling, approval probability,
proposal acceptance, product acceptance, thesis-introduction claims, product-capability claims,
implementation readiness, or production readiness.

Backstage artifacts are exempt:

```text
audit appendices
raw trace ledgers
schema references
narrow implementation specs
deterministic fixture ledgers
```

If this artifact is exempt, record the front-door proposal that this backstage artifact supports.

Front-door proposal path:

```text
<path_or_not_applicable>
```

## Gate Rows

| row | PASS/BLOCK | evidence |
| --- | --- | --- |
| artifact-class evidence standard declared |  |  |
| proposal proof not confused with prototype/product proof |  |  |
| artifact is proposal-pull strong, not merely understandable |  |  |
| artifact is more than credible/restained/prototype-worthy |  |  |
| what is being sold |  |  |
| plain purpose understood without filenames/internal labels |  |  |
| concrete product substance is visible |  |  |
| why should the reader care |  |  |
| why now |  |  |
| why this product |  |  |
| pain removed |  |  |
| first concrete proof |  |  |
| skeptical reader would keep reading |  |  |
| reader would fund/build/review next slice |  |  |
| sentence creates reader pull |  |  |
| negative-emotion veto |  |  |
| compliance-theater veto |  |  |
| governance-theater/product-substance veto |  |  |
| filename/internal-artifact confusion veto |  |  |
| hype veto |  |  |
| desire connects to first build/test |  |  |
| common-sense pass not substituted for reader pull |  |  |
| backstage support not forced to sell |  |  |
| live implementation evidence not required for proposal-class pass |  |  |
| proposal proof not overclaimed as product capability |  |  |

## Calibrated Proposal-Pull Threshold

Definitions:

| level | meaning |
| --- | --- |
| understandable | a fresh reader can retell what the artifact says |
| credible | the claims are bounded, plausible, and non-hyped |
| prototype-worthy | a builder can imagine a small next experiment |
| proposal-pull strong | the opening creates honest desire or urgency for a skeptical reader to fund, build, review, recommend, or otherwise advance the next slice now |

Only `proposal-pull strong` can pass this gate. Block if the artifact is merely understandable,
credible, restrained, responsible, or prototype-worthy.

Artifact-class evidence ladder:

| artifact class | acceptable proof standard | must not require |
| --- | --- | --- |
| proposal proof | concrete worked fixture, mock trace, storyboard, acceptance test, first-build contract, or proof exhibit showing expected inputs/outputs | already-built live product, executable prototype, repeated benchmarks |
| prototype proof | rendered/live interaction, executable trace, smoke output, or local run evidence for the claimed prototype behavior | production hardening or repeated product-capability benchmarks |
| product-capability proof | repeated benchmark/use-case evidence, robustness checks, comparison evidence, and failure analysis | proposal-only mock evidence |

A proposal may block for lacking a concrete first-build proof plan. It must not block merely because
the product has not already been built. A live trace is optional stronger evidence for a proposal;
it is mandatory only when the artifact claims prototype behavior, implementation readiness, or
product capability.

Forced-choice action tests:

| test | required pass answer |
| --- | --- |
| calendar/budget/code/review queue | `yes_now` |
| repeat pitch to skeptical colleague without adding motivation | `yes` |
| desire created | relief, urgency, confidence with action pressure, fear of loss, or professional ambition; not `none` or curiosity only |
| strongest line | true reader-pull sentence, not only a useful concept slogan |
| cost of inaction | reader feels a cost of not acting, not only that the tool is sensible |

Scoring threshold:

| criterion | score 0-2 |
| --- | --- |
| pain/stakes felt by reader |  |
| purpose clarity without internal labels |  |
| why-now urgency |  |
| product distinctiveness |  |
| concrete product substance |  |
| desire for next action |  |
| fund/build/review now |  |
| memorable repeatable pitch |  |
| concrete proof tied to desire |  |
| no hype beyond evidence |  |
| no negative rejection emotion |  |

PASS requires:

```text
all scoring criteria >= 1
at least seven scoring criteria = 2
forced-choice action = yes_now
repeat-to-colleague = yes
no serious negative rejection emotion
proposal feels like real product substance, not governance/process theater
```

`maybe_later`, `only_with_extra_context`, concept-slogan-only pull, or reviewer-supplied external
motivation blocks.

Actual target-reader override:

```text
If the actual target reader reports unclear purpose, confusing filenames/internal artifacts,
unclear achievement target, handwavy substance, or governance-without-product feeling, this gate is
BLOCK even if synthetic personas passed.
```

## Persona Evidence

| persona | prompt path | output path | verdict | reader-pull result |
| --- | --- | --- | --- | --- |
| skeptical decision-maker |  |  |  |  |
| practical builder/funder |  |  |  |  |
| hostile anti-hype reviewer |  |  |  |  |

## Final Verdict

```text
PASS | BLOCK | NOT_APPLICABLE_BACKSTAGE_SUPPORT
```

If `BLOCK`, required next action:

```text
same_artifact_persuasive_front_door_repair
```

If the block is caused by actual target-reader rejection for unclear purpose, confusing
filenames/internal artifacts, unclear achievement target, handwavy substance, or
governance-without-product feeling, the required next action is instead:

```text
SAME_PROPOSAL_PRODUCT_FIRST_REWRITE_AFTER_ACTUAL_READER_FAILURE
```

If `NOT_APPLICABLE_BACKSTAGE_SUPPORT`, required evidence:

```text
front_door_proposal_already_passed_reader_pull_gate | no_front_door_claim_made
```

## Failure Labels

Use all applicable labels:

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
clear_or_credible_substituted_for_proposal_pull
maybe_later_allowed_to_pass
concept_slogan_substituted_for_reader_pull
reviewer_adds_external_motivation
backstage_artifact_forced_to_sell
proposal_proof_evidence_ladder_missing
reader_pull_review_overdemanded_implementation_evidence_for_proposal_class_artifact
proposal_gate_confused_with_prototype_gate
live_trace_required_for_proposal_class_pass
reviewer_skepticism_used_to_change_artifact_class
proposal_proof_plan_accepted_as_product_capability
vague_proposal_proof_plan_allowed_to_pass
actual_reader_rejection_overrides_review_acceptance
proposal_purpose_not_understood_by_target_reader
negative_reader_emotion_unchecked
reader_negative_emotion_treated_as_style_note
filenames_confused_as_product_substance
governance_artifacts_substituted_for_product
handwavy_product_substance_after_build_plan
proposal_sells_control_artifacts_not_product
```

## Non-Claims

This gate does not certify product acceptance, proposal acceptance, product capability,
implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot
authorization, or monograph completion.
