# One-Week First-Slice Build/Review Contract Plan

Date:

```text
2026-06-04
```

Status:

```text
accepted_after_hostile_review
```

Review evidence:

```text
docs/AIpostdoc/reviews/one_week_first_slice_build_review_contract_2026_06_04/hostile_contract_review_round_01.md
```

Review verdict:

```text
PASS_POST_PROPOSAL_FIRST_SLICE_CONTRACT_GATE
```

Gate:

```text
MS10P-C post_proposal_first_slice_build_review_contract_gate
```

## Gate Identity

| field | value |
| --- | --- |
| artifact class | `proposal-pass-to-prototype-plan` |
| antecedent proposal-class pass path | `docs/AIpostdoc/reviews/proposal_front_door_evidence_ladder_review_2026_06_04/close_record.md` |
| common-sense review path/verdict | `docs/AIpostdoc/reviews/proposal_front_door_evidence_ladder_review_2026_06_04/common_sense_review.md` / `PASS_COMMON_SENSE_FOR_BOUNDED_PROPOSAL_REVIEW` |
| reader-pull review path/verdict | `docs/AIpostdoc/reviews/proposal_front_door_evidence_ladder_review_2026_06_04/reader_pull_evidence_ladder_review.md` / `PASS_PROPOSAL_CLASS_READER_PULL` |
| hostile guardian review path/verdict | `docs/AIpostdoc/reviews/proposal_front_door_evidence_ladder_review_2026_06_04/hostile_guardian_review.md` / `PASS_GUARDIAN_FOR_BOUNDED_NEXT_FRONTIER` |
| aggregation path/verdict | `docs/AIpostdoc/reviews/proposal_front_door_evidence_ladder_review_2026_06_04/aggregation.md` / `PASS_PROPOSAL_CLASS_REVIEW_FOR_BOUNDED_NEXT_FRONTIER` |

## Hard Transition Rule

```text
A proposal-class PASS authorizes only a bounded first-slice build/review contract plan. It does not
authorize direct implementation, implementation-spec scaling, approval probability, proposal
acceptance, product acceptance, product capability, implementation readiness, production readiness,
thesis progress, BGS correctness, Snapshot authorization, or monograph completion.
```

## Objective

Plan, but do not execute, a one-week local prototype/review slice for the smallest Workbench control
loop that can reproduce the named proposal-proof fixture:

```text
Objective Contract + weak proposal opening
-> BLOCK with named missing field and saved same-artifact repair step
-> repaired opening
-> PASS
-> interruption/resume restores the saved next step
```

## First-Slice Contract

| row | content | verdict |
| --- | --- | --- |
| one named fixture | `proposal_front_door_first_proof_fixture_2026_06_04` | PASS |
| fixture input | An Objective Contract plus one weak proposal-opening excerpt that says the Workbench keeps agents aligned and resumes safely, but gives no visible first proof. | PASS |
| expected BLOCK behavior | The future slice must emit `BLOCK` with `failed_field: first_proof_described_but_not_demonstrated` or an equivalent missing-first-proof label, and must explain that the weak opening gives the PI no inspectable test. | PASS |
| same-artifact repair behavior | The future slice must save `repair_the_proposal_opening_with_six_slot_proof_exhibit` as the next action and forbid routing to implementation spec, approval probability, new appendix, or unrelated review. | PASS |
| expected PASS behavior | After the repaired opening includes Objective Contract, failing excerpt, BLOCK output, repaired excerpt, PASS output, and saved-next-step resume example, the future slice may emit `PASS_FOR_BOUNDED_PROPOSAL_SLICE` only. | PASS |
| interruption/resume behavior | The future slice must persist a frontier record and, after simulated restart/resume, restore `review_or_execute_bounded_first_slice_fixture` rather than implementation/spec/readiness/capability work. | PASS |
| minimal records/components allowed to be planned | Objective Contract record; Step Verdict record; Frontier Store record; same-artifact repair rule; scoped review-router rule; fixture input/output files; review transcript/close record. | PASS |
| future pass/fail criteria | PASS only if the future run reproduces BLOCK, saved repair frontier, repaired PASS, and resume restoration on the named fixture. BLOCK if any stronger claim is made, if repair routes away from the same artifact, if the saved frontier is lost, or if implementation/spec work starts before the execution plan is separately validated. | PASS |
| future review order | Future execution result must run common-sense/hostile guardian review before any stronger product/prototype/readiness/capability interpretation. | PASS |
| stop condition before coding/spec scaling | This plan stops at contract review. A later Decision Kernel must authorize any coding or prototype execution. | PASS |
| non-claims | No product acceptance, proposal acceptance, product capability, implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot authorization, or monograph completion. | PASS |
| forbidden actions | Direct implementation in this task; implementation-spec scaling; approval probability; product/proposal acceptance; readiness/capability/progress claims; broad product build; unrelated PDF/proposal rewriting. | PASS |
| exact next frontier | `create_decision_kernel_for_bounded_first_slice_execution_plan` | PASS |

## Evidence Contract For Future Execution Plan

| field | contract |
| --- | --- |
| future question | Can a tiny local Workbench slice reproduce the fixture-level controller behavior on the named proposal-opening failure? |
| future baseline/comparator | Current manual/controller process catches the failure by review and conversation; the future slice must produce the same BLOCK/repair/PASS/resume behavior as an inspectable artifact. |
| future primary pass/fail criterion | The future execution package shows the exact fixture input, BLOCK output, saved repair frontier, repaired input, PASS output, resume output, and review close record. |
| future veto diagnostics | Any direct product capability claim; any implementation readiness claim; missing saved frontier; repair routes away from same artifact; PASS without six-slot proof; built-product evidence demanded as proposal proof; no hostile review. |
| future explanatory diagnostics | Transcript readability, record schema clarity, reviewer comments, any nonblocking wording issues. |
| future non-conclusions | No acceptance, readiness, product capability, thesis progress, BGS correctness, Snapshot authorization, or monograph completion. |

## Non-Claims

This plan does not certify:

```text
product acceptance
proposal acceptance
product capability
implementation readiness
production readiness
thesis progress
BGS correctness
Snapshot authorization
monograph completion
```

## Exact Next Frontier

```text
create_decision_kernel_for_bounded_first_slice_execution_plan
```

The next frontier may decide whether to execute the one-fixture local prototype slice. It must not
inherit implementation authorization from this contract plan.
