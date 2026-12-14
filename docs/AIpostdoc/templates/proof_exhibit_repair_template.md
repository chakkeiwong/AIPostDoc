# Proof Exhibit Repair Template

Artifact class:

```text
MS10P-E proof_exhibit_repair
```

Status:

```text
PENDING | PASS | BLOCK | REPAIR_BUDGET_EXHAUSTED
```

Triggering reader-pull block:

```text
<path_to_MS10P_aggregation_or_review>
```

Trigger label:

```text
first_proof_described_but_not_demonstrated | equivalent_builder_funder_proof_blocker
```

## Scope

Use this template only for a bounded proposal-pull repair when a proposal-class front door is
understandable but does not show the first proof clearly enough for a skeptical reader to fund,
build, review, or otherwise advance the next slice now.

This template does not authorize implementation-spec scaling, architecture completion, benchmark
work, approval probability, proposal/product acceptance, product capability claims,
implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot
authorization, or monograph completion.

Proof standard:

```text
proposal proof
```

Artifact-class evidence ladder:

| artifact class | acceptable proof standard | must not require |
| --- | --- | --- |
| proposal proof | concrete worked fixture, mock trace, storyboard, acceptance test, first-build contract, or proof exhibit showing expected inputs/outputs | already-built live product, executable prototype, repeated benchmarks |
| prototype proof | rendered/live interaction, executable trace, smoke output, or local run evidence for the claimed prototype behavior | production hardening or repeated product-capability benchmarks |
| product-capability proof | repeated benchmark/use-case evidence, robustness checks, comparison evidence, and failure analysis | proposal-only mock evidence |

Acceptable proposal-proof forms include a concrete worked fixture, mock trace, storyboard,
acceptance test, first-build contract, or proof exhibit showing expected inputs/outputs. A live
rendered interaction or executable prototype trace may strengthen the proposal, but must not be
required for this template to pass unless the artifact claims prototype behavior, implementation
readiness, or product capability.

Proposal proof alone cannot certify proposal acceptance, product acceptance, product capability,
implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot
authorization, or monograph completion.

## Six-Slot Exhibit Contract

The exhibit must contain exactly these six reader-visible slots.

| slot | artifact content | PASS/BLOCK | evidence |
| --- | --- | --- | --- |
| Objective Contract | concrete objective-output contract, reader/user, prior artifact, required delta, fake-progress modes, and validation target |  |  |
| failing proposal excerpt | one short front-door excerpt that fails the objective |  |  |
| BLOCK output | one compact review/gate output that blocks the failing excerpt |  |  |
| repaired excerpt | one short repaired excerpt or exhibit-facing replacement |  |  |
| PASS output | one compact review/gate output that passes the repaired slice under bounded criteria |  |  |
| saved-next-step resume example | one saved state or resume note showing that the next frontier survives interruption |  |  |

The `BLOCK output` and `PASS output` inside the exhibit are demonstration fixtures unless an
external review says otherwise. They are not product evidence, implementation evidence, readiness
evidence, or proposal acceptance.

## Review Routing

Run reviews in this order:

```text
common_sense_rendered_artifact_review
-> persuasive_proposal_reader_pull_review
-> hostile_anti_hype_common_sense_guardian_review
```

Review records:

| review | path | verdict | blocking confusion or veto |
| --- | --- | --- | --- |
| common-sense rendered-artifact review |  |  |  |
| calibrated reader-pull review |  |  |  |
| hostile anti-hype/common-sense guardian review |  |  |  |

Fail closed if any review blocks. A friendly persona cannot override another persona's confusion
about the proof, the offer, the next action, or the artifact boundary.

## Gate Rows

| row | PASS/BLOCK | evidence |
| --- | --- | --- |
| lesson-to-controller/installed-consumption chain authorizes MS10P-E |  |  |
| all six exhibit slots present |  |  |
| exhibit is understandable without repo history or governance context |  |  |
| proposal proof standard applied, not prototype/product proof standard |  |  |
| failing excerpt demonstrates the pre-repair problem |  |  |
| BLOCK output rejects fake progress rather than praising polish |  |  |
| repaired excerpt changes the reader-facing proof, not only the wording |  |  |
| PASS output is bounded to the repaired slice |  |  |
| saved-next-step resume example preserves the next frontier |  |  |
| no implementation/spec/readiness/capability/acceptance claim |  |  |
| live implementation trace not required for proposal-class pass |  |  |
| review order completed |  |  |

## Failure Labels

Use all applicable labels:

```text
proof_exhibit_repair_missing
first_proof_described_but_not_demonstrated
six_slot_exhibit_contract_missing
proof_exhibit_expanded_into_implementation_spec
proof_exhibit_claimed_as_product_capability
proof_exhibit_review_skipped
proof_exhibit_acceptance_overclaimed
reader_pull_review_overdemanded_implementation_evidence_for_proposal_class_artifact
proposal_gate_confused_with_prototype_gate
live_trace_required_for_proposal_class_pass
proposal_proof_plan_accepted_as_product_capability
```

## Final Verdict

```text
PASS | BLOCK | REPAIR_BUDGET_EXHAUSTED
```

Exact next frontier:

```text
<next_frontier_or_blocker>
```

## Non-Claims

This proof exhibit repair does not certify product acceptance, proposal acceptance, product
capability, implementation readiness, production readiness, thesis progress, BGS correctness,
Snapshot authorization, or monograph completion.
