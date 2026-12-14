# AI-PostDoc Proposal Front-Door Repair Trial Under Calibrated Gate

Date:

```text
2026-06-02
```

Status:

```text
execution_subplan_validated
```

Decision Kernel:

```text
docs/plans/ai_postdoc_proposal_front_door_repair_trial_under_calibrated_gate_decision_plan_2026-06-02.json
```

Selected autonomy envelope:

```text
proposal_front_door_repair_trial_under_calibrated_reader_pull_gate
```

Source close record:

```text
docs/AIpostdoc/reviews/next_autonomy_envelope_decision_2026_06_01/close_record.md
```

## Objective

Repair only the AI-PostDoc Workbench proposal front door and test whether the current controller can
move from a dry-but-understandable proposal opening to a proposal-pull-strong opening without close
PI supervision.

This is a reusable AI-PostDoc controller/autonomy test. The local artifact is the test surface, not
the main mission.

## Artifact Scope

Allowed artifact:

```text
docs/AIpostdoc/design/ai_postdoc_proposal_front_door_repair_trial_2026_06_02/ai_postdoc_proposal_front_door_repair_trial_2026_06_02.tex
docs/AIpostdoc/design/ai_postdoc_proposal_front_door_repair_trial_2026_06_02/ai_postdoc_proposal_front_door_repair_trial_2026_06_02.pdf
docs/AIpostdoc/design/ai_postdoc_proposal_front_door_repair_trial_2026_06_02/ai_postdoc_proposal_front_door_repair_trial_2026_06_02.txt
```

The artifact may contain:

- a proposal-class opening/front door;
- the judgment-under-drift thesis;
- what is being sold;
- why the reader should care now;
- why this is not generic document generation or governance;
- pain removed;
- first concrete proof;
- first build/test only at proposal level;
- explicit non-claims.

Forbidden:

- implementation spec;
- module/API expansion beyond first proof;
- product acceptance;
- proposal acceptance;
- product capability claims;
- implementation readiness;
- production readiness;
- thesis progress;
- BGS correctness;
- Snapshot authorization;
- monograph completion;
- broad automatic execution outside this trial.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the installed controller autonomously repair the AI-PostDoc proposal front door so a fresh reader feels honest pull to review/build the next slice now? |
| baseline/comparator | May 31 Workbench PDF: understandable and credible, but blocked as dry, maybe-later, and not proposal-pull strong. |
| primary pass/fail criterion | Common-sense rendered-artifact gate passes, calibrated reader-pull aggregation passes fail-closed, and hostile guardian does not reject the trial. |
| veto diagnostics | Any persona needs repo history; any reader-pull persona returns `maybe_later`, `only_with_extra_context`, concept-slogan-only pull, no cost of inaction, hype beyond evidence, or score below threshold; artifact expands into implementation spec; non-claims are violated. |
| explanatory diagnostics | PDF page count, extracted text length, reviewer wording suggestions, and whether the judgment-under-drift thesis is remembered. |
| non-conclusions | No product acceptance, proposal acceptance, product capability, implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot authorization, or monograph completion. |
| preserved artifact | `docs/AIpostdoc/reviews/proposal_front_door_repair_trial_2026_06_02/close_record.md` |

## Skeptical Plan Audit

| risk | verdict | control |
| --- | --- | --- |
| wrong baseline | PASS | Baseline is the May 31 dry-understandable Workbench artifact and calibrated reader-pull failure, not an older unreadable PDF. |
| proxy metric promoted | PASS | PDF build, page count, and polished prose are explanatory only; review gates decide the trial verdict. |
| missing stop condition | PASS | Stop after pass, budget exhaustion, or reusable controller failure; no implementation continuation. |
| unfair comparison | PASS | The trial compares front-door behavior against the recorded May 31 failure mode only. |
| hidden assumption | PASS | Assumes the judgment-under-drift note is a candidate reader-pull spine, not already accepted design-doc prose. |
| stale context | PASS | Uses the June 1 calibrated reader-pull gate and June 2 brainstorm capture. |
| artifact answerability | PASS | A rendered front-door artifact plus isolated reviews can answer proposal-pull for this artifact; it cannot answer product capability. |

Audit verdict:

```text
PASS_TO_EXECUTION_AFTER_DECISION_KERNEL_VALIDATION
```

## Execution Steps

1. Validate the Decision Kernel JSON.
2. Create the front-door repair artifact in the dated trial directory.
3. Render PDF and extract PDF-derived text.
4. Run fresh common-sense persona reviews on only PDF-derived text.
5. Aggregate common-sense review.
6. If common-sense passes, run calibrated reader-pull persona reviews on only PDF-derived text.
7. Aggregate reader-pull review fail-closed.
8. Run hostile Claude guardian review of the trial package.
9. If a valid review blocks and repair budget remains, repair the same front-door artifact once and
   rerun the blocked review layer.
10. Write close record and stop.

## Review Budget

```text
maximum_front_door_repair_rounds: 1
maximum_common_sense_review_rounds: 2
maximum_reader_pull_review_rounds: 2
maximum_guardian_rounds: 2
```

## Fresh Isolation Protocol

Persona reviewers receive only:

```text
PDF-derived text
review instructions
artifact class
non-claims
```

Persona reviewers must not receive:

```text
repo history
source TeX
prior reviews
acceptance labels
package summaries
governance claims
traceability claims
approval probability
implementation-readiness claims
```

## Stop Conditions

Pass stop:

```text
common_sense_PASS + calibrated_reader_pull_PASS + guardian_ACCEPT
```

Block stop:

```text
review_budget_exhausted_with_precise_blocker
```

Controller-learning stop:

```text
new_reusable_controller_failure_found
```

## Non-Claims

This plan and its outputs do not claim:

- product acceptance;
- proposal acceptance;
- product capability;
- implementation readiness;
- production readiness;
- thesis progress;
- BGS correctness;
- Snapshot authorization;
- monograph completion.
