# Calibrated Reader-Pull Aggregation Round 01

Rendered artifact:

```text
docs/AIpostdoc/design/ai_postdoc_proposal_front_door_repair_trial_2026_06_02/ai_postdoc_proposal_front_door_repair_trial_2026_06_02.pdf
```

PDF-derived text:

```text
docs/AIpostdoc/design/ai_postdoc_proposal_front_door_repair_trial_2026_06_02/ai_postdoc_proposal_front_door_repair_trial_2026_06_02.txt
```

Review target:

```text
persuasive_proposal_reader_pull_review
```

Common-sense rendered-artifact gate:

```text
docs/AIpostdoc/reviews/proposal_front_door_repair_trial_2026_06_02/common_sense_aggregation_round_02.md
verdict: PASS
```

Fresh isolation:

```text
PDF-derived text only; no repo history, source TeX, prior reviews, package summaries, acceptance
labels, governance claims, traceability claims, approval probability, or implementation-readiness
claims.
```

## Persona Results

| persona | output | verdict | what is sold? | why care? | why now? | fund/build/review? | hype veto? |
| --- | --- | --- | --- | --- | --- | --- | --- |
| skeptical decision-maker | `reader_pull_skeptical_decision_maker_output.md` | PASS | one-week local prototype | human-only supervision cost rises with polished false progress | model competence makes drift faster and prettier | yes_now | no hype; bounded |
| practical builder/funder | `reader_pull_practical_builder_funder_output.md` | BLOCK | one-week local prototype | real supervision cost | stronger models increase polished false progress | maybe_later | not hype; too abstract |
| hostile anti-hype reviewer | `reader_pull_hostile_anti_hype_output.md` | BLOCK | local Workbench prototype | credible diagnosis of drift | urgency credible but not action-forcing | no_not_yet | not hype; demo not tangible |

## Calibrated Threshold Results

| persona | action now? | repeat without extra context? | desire created | strongest line | cost of inaction | pass threshold met? |
| --- | --- | --- | --- | --- | --- | --- |
| skeptical decision-maker | yes_now | yes | urgency/confidence | true reader-pull sentence | felt | yes |
| practical builder/funder | maybe_later | only_with_extra_context | relief, curiosity | true reader-pull sentence | merely sensible | no |
| hostile anti-hype reviewer | no_not_yet | no | credible concern, not action pull | true line, not sufficient action pull | present but not sharp enough | no |

| criterion | skeptical decision-maker | practical builder/funder | hostile anti-hype reviewer |
| --- | --- | --- | --- |
| pain/stakes felt by reader | 2 | 1 | 2 |
| why-now urgency | 2 | 1 | 2 |
| product distinctiveness | 2 | 2 | 2 |
| desire for next action | 2 | 1 | 1 |
| fund/build/review now | 2 | 0 | 0 |
| memorable repeatable pitch | 2 | 1 | 1 |
| concrete proof tied to desire | 2 | 2 | 1 |
| no hype beyond evidence | 2 | 2 | 2 |

## Required Rows

| row | PASS/BLOCK | evidence |
| --- | --- | --- |
| common-sense review passed first | PASS | Round 02 common-sense aggregation passed all five personas. |
| artifact is proposal-pull strong, not merely understandable | BLOCK | Practical builder/funder says `maybe_later`; hostile anti-hype says `no_not_yet`. |
| artifact is more than credible/restained/prototype-worthy | BLOCK | Blockers call it credible, bounded, and usefully concrete, but not action-forcing. |
| all personas understand what is being sold | PASS | All identify one-week local Workbench prototype. |
| all personas can state why the reader should care | PASS | All cite supervision cost and competent drift. |
| at least one concrete why-now reason exists | PASS | Stronger models make polished false progress faster and more costly. |
| proposal distinguishes this product from governance or document generation | PASS | Product changes reachable next actions via PASS/BLOCK and repair. |
| proposal names pain removed | PASS | Removes PI's need to manually catch polished artifacts missing the real decision. |
| proposal names first concrete proof | PASS_WITH_WEAKNESS | It names weak-opening/repaired-opening/resume fixture, but hostile reviewer says the demo is asserted rather than shown. |
| skeptical reader would keep reading | PASS | Practical builder/funder would keep reading for implementability. |
| reader would fund/build/review next slice | BLOCK | Two personas do not choose immediate action. |
| at least one sentence creates honest reader pull | PASS | Reviewers identify pull sentences. |
| compliance-theater paragraphs do not dominate | PASS_WITH_MINOR_NOTE | Practical builder/funder flags Non-Claims as boundary management, not dominant. |
| persuasion does not hype beyond evidence | PASS | All agree restraint is strong. |
| desire connects to concrete first build/test | PASS_WITH_WEAKNESS | Connection exists, but two personas want an artifact-level mini-demo. |
| forced-choice action is `yes_now` for every passing persona | BLOCK | Practical builder/funder: `maybe_later`; hostile anti-hype: `no_not_yet`. |
| pitch can be repeated without extra context | BLOCK | Practical builder/funder: `only_with_extra_context`; hostile anti-hype: `no`. |
| strongest line is not merely a concept slogan | PASS | Both blockers still identify true pull lines. |
| cost of inaction is felt | BLOCK | Practical builder/funder: `merely sensible`; hostile: present but not sharp enough. |
| calibrated scoring threshold met | BLOCK | Two personas fail action-now and scoring thresholds. |
| no persona block is overridden by a friendly persona | PASS | Aggregation fails closed. |

## Cross-Persona Blockers

| blocker | personas reporting it | block? |
| --- | --- | --- |
| understandable but unpersuasive | practical builder/funder, hostile anti-hype | YES |
| common-sense pass substituted for reader pull | prevented by this aggregation | no |
| implementation/spec desire before persuasive front door | no implementation requested | no |
| dry safety substituted for honest selling | practical builder/funder says desire remains intellectual | YES |
| compliance theater substituted for product pull | minor Non-Claims note only | no |
| persuasion confused with hype | none; artifact is restrained | no |
| reader desire missing | practical builder/funder, hostile anti-hype | YES |
| clear/credible/prototype-worthy substituted for proposal pull | practical builder/funder, hostile anti-hype | YES |
| maybe_later allowed to pass | practical builder/funder reports `maybe_later`; aggregation blocks | YES |
| concept slogan substituted for reader pull | no; lines have pull but insufficient action force | no |
| reviewer adds external motivation | practical builder/funder wants extra datapoint/spec; hostile wants demo | YES |

## Final Verdict

```text
BLOCK
```

## Reason For Stop

The plan allowed one same-artifact repair round. That repair was used to clear the common-sense
gate. The calibrated reader-pull gate now blocks, and no repair budget remains in this subplan.

The blocker is precise:

```text
The front door describes the first proof test but does not show a tangible mini-demo: one exact
Objective Contract, one failing opening excerpt, one BLOCK output, one repaired excerpt, one PASS
output, and one saved-next-step resume result.
```

## Required Next Frontier

```text
create_a_new_plan_for_artifact_level_mini_demo_before_next_reader_pull_attempt
```

That plan must decide whether to:

- make the mini-demo part of the proposal front door;
- create a companion one-page demo exhibit;
- or patch the master program so proposal-pull for builder/funder audiences requires an
  artifact-level proof excerpt before reader-pull review.

## Failure Labels

```text
proposal_artifact_understandable_but_not_persuasive
maybe_later_allowed_to_pass_prevented
reviewer_adds_external_motivation
clear_or_credible_substituted_for_proposal_pull_prevented
proposal_reader_desire_missing
first_proof_described_but_not_demonstrated
```

## Non-Claims

This aggregation does not claim product acceptance, proposal acceptance, product capability,
implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot
authorization, or monograph completion.

