# Phase 5 Subplan: Final Integration And Convergence

Program: `ai_postdoc_industrial_design_2026_05_20`
Target class: `final_program_convergence_review`

## Phase Question

Does the integrated package satisfy the master program's industrial design
objective, and what should the next implementation prompt be?

## Inputs

- Master program and subplans.
- All phase outputs.
- All phase execution logs.
- All Claude review records or valid review-unavailable certificates.

## Exact Outputs

- `docs/AIpostdoc/reviews/ai_postdoc_industrial_design_2026_05_20/final_convergence_report.md`

## Allowed Actions

- Summarize phase outcomes.
- Record pass/fail table, unresolved risks, non-claims, and next prompt.
- Run final Claude critical review.

## Forbidden Actions

- Do not create new substantive design claims after final review without
  recording them as unreviewed.
- Do not hide failed or unavailable review attempts.

## Baseline/Comparator

Baseline: phase-local acceptance.

Comparator: integrated package acceptance under the full program objective.

## Evidence Contract

Question: did this run create and execute the requested master program with
proper goals, governance, phase subplans, Claude review loops, phase execution,
and final convergence reporting?

Primary criterion: the final report maps every user-requested element to an
artifact path and verdict.

Vetoes: missing phase plan, missing phase execution log, missing review-attempt
record, missing artifact path, missing non-claims, or no final target-class
review.

Explanatory diagnostics: completed phase count, review-attempt count, accepted
review count, unresolved risk count, and original-request coverage table.

What will not be concluded: that the application has been implemented, that the
design is production-ready, or that any BGS scientific claim has been resolved.

Preserved artifact: `final_convergence_report.md`,
`phase_05_execution_log.md`, and `final_program_claude_review_round_01.md`.

## Pass/Fail Criterion

Pass if final convergence report records artifact paths, phase verdicts,
remaining risks, non-claims, recommended next prompt, and a coverage table for
the original user request. Fail if it merely says the work is complete.

## Diagnostics That Can Veto

- Missing phase review.
- Missing artifact path.
- Missing non-claims.
- Missing remaining risks.
- Final review target not declared.

## Explanatory Diagnostics

- Count of completed phases.
- Count of accepted/review-unavailable reviews.
- Count of unresolved risks.

## Artifact Locations

`docs/AIpostdoc/reviews/ai_postdoc_industrial_design_2026_05_20/final_convergence_report.md`

## Claude Review Prompt

Review target class: `final_program_convergence_review`.
Review the final convergence report and integrated package. Reject if phase
acceptance is over-promoted, missing risks are hidden, or the next prompt would
restart from scratch.

## Stop/Continue Rule

Stop only with final convergence report and final review record, or with a valid
blocked certificate. A final review attempt must be recorded as
`final_program_claude_review_round_01.md` or a later numbered round before
stopping.
