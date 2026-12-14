# AI-PostDoc Next Autonomy Envelope Decision Subplan

Date:

```text
2026-06-01
```

Status:

```text
autonomy_envelope_decision_only
```

Decision Kernel:

```text
docs/plans/ai_postdoc_next_autonomy_envelope_decision_plan_2026-06-01.json
```

## Objective

Select the next bounded autonomous execution envelope after calibrated reader-pull gate
installation. This subplan chooses the next envelope; it does not execute proposal repair,
implementation-spec work, PDF generation, product acceptance, proposal acceptance, or readiness
claims.

## Current Frontier

The current close record names:

```text
decide_next_autonomy_envelope_after_calibrated_reader_pull_gate_installation
```

Source:

```text
docs/AIpostdoc/reviews/reader_pull_calibrated_threshold_installation_2026_06_01/close_record.md
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Which bounded autonomy envelope should be selected now that the calibrated reader-pull gate is installed and the May 31 fixture blocks correctly? |
| baseline/comparator | Current state: calibrated gate installation accepted; no selected next execution envelope yet. |
| primary pass/fail criterion | Decision Kernel validates and selects one explicit next envelope with scope, stop conditions, review requirements, and non-claims. |
| veto diagnostics | Starts proposal repair directly; selects implementation-spec scaling; broad automatic execution without accepted plan; controller hardening without behavior evidence; no-change despite safe frontier. |
| explanatory diagnostics | Master-program reader-pull rule, micro-step same-artifact repair rule, automatic execution mode scope, close-record frontier. |
| non-conclusions | No product acceptance, proposal acceptance, product capability, implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot authorization, or monograph completion. |
| preserved artifact | `docs/AIpostdoc/reviews/next_autonomy_envelope_decision_2026_06_01/close_record.md` |

## Skeptical Plan Audit

| risk | verdict | control |
| --- | --- | --- |
| wrong baseline | PASS | Uses the calibrated gate close record, not an older proposal failure. |
| proxy metric promoted | PASS | Gate installation/Claude guardian acceptance is not treated as readiness. |
| missing stop condition | PASS | Stops after selecting the envelope and writing close record. |
| unfair comparison | PASS | Broad execution/hardening/no-change are compared against the same current frontier. |
| hidden assumption | PASS | Acknowledges that proposal-front-door trial is only an autonomy test, not proposal acceptance. |
| stale context | PASS | Reads current master program/micro workflow/memory.md. |
| artifact answerability | PASS | This is a decision artifact; no rendered artifact or implementation output is required. |

Audit verdict:

```text
PASS_TO_DECISION
```

## Branch Comparison

| branch | verdict | rationale |
| --- | --- | --- |
| proposal-front-door repair trial | SELECT | Best bounded behavior test of calibrated reader-pull gate and same-artifact repair. |
| broader automatic execution envelope | DEFER | Existing automatic mode targets other lanes; broad plan needs separate acceptance. |
| separate controller hardening pass | DEFER | Risks more governance without testing the repaired controller. |
| stop/no-change | REJECT | Safe bounded work remains and no clear blocker exists. |

## Selected Envelope

```text
proposal_front_door_repair_trial_under_calibrated_reader_pull_gate
```

Purpose:

```text
Test whether AI-PostDoc can autonomously take a blocked proposal-class front door through
same-artifact persuasive repair and calibrated review without close PI supervision.
```

Allowed next subplan actions:

- create a Decision Kernel for the proposal-front-door repair trial;
- repair or generate only the proposal front door/opening, not the implementation spec;
- use the calibrated reader-pull gate;
- run fresh common-sense review if a rendered artifact is produced;
- run calibrated reader-pull review;
- run Claude as hostile common-sense guardian;
- patch same artifact within a fixed review/repair budget;
- stop with pass, budget exhaustion, or true blocker.

Forbidden in the selected envelope:

- implementation-spec scaling;
- product acceptance;
- proposal acceptance;
- product capability claims;
- implementation readiness;
- production readiness;
- thesis progress;
- BGS correctness;
- Snapshot authorization;
- monograph completion;
- broad automatic execution outside the selected proposal-front-door trial.

Recommended next plan path:

```text
docs/plans/ai_postdoc_proposal_front_door_repair_trial_under_calibrated_gate_2026-06-01.md
```

Review target:

```text
ai_postdoc_proposal_front_door_repair_trial_review
```

Stop condition for the next subplan:

```text
Stop after the proposal front door either passes calibrated reader-pull review and hostile
common-sense guardian review, exhausts the declared repair budget with a precise blocker, or reveals
a new reusable controller failure that must be translated back into the master program.
```
