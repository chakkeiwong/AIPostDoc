# Phase 1 Subplan: Evidence-To-Requirements Extraction

Program: `ai_postdoc_industrial_design_2026_05_20`
Target class: `phase_execution_review_requirements`

## Phase Question

Which observed BGS/AI-PostDoc failures must become industrial AI-PostDoc product
requirements, and what acceptance tests prove each requirement is usable?

## Inputs

- `docs/AIpostdoc/reports/trial1_ai_postdoc_experiment_record_2026-05-17.md`
- `docs/AIpostdoc/learning_notes/ai_postdoc_process_failure_ledger_2026-05-17.md`
- `docs/AIpostdoc/learning_notes/ai_postdoc_remedy_outcome_ledger_2026-05-17.md`
- `docs/FullRealLifeCaseStudy/README.md`
- `docs/FullRealLifeCaseStudy/08_reports/final_pilot_report.md`
- existing tool matrix in
  `docs/AIpostdoc/design/ai_postdoc_application_design_2026_05_20/tool_proposal_matrix.md`

## Exact Outputs

- `docs/AIpostdoc/design/ai_postdoc_industrial_design_2026_05_20/requirements_traceability_matrix.md`
- phase execution log under the review directory.

## Allowed Actions

- Read local markdown, TeX, and existing design artifacts.
- Extract and consolidate requirements.
- Create or edit only AI-PostDoc design/review artifacts for this program.

## Forbidden Actions

- Do not execute BGS model code.
- Do not assert BGS correctness or repair.
- Do not run external downloads or installs.

## Baseline/Comparator

Baseline: existing first-cut design lists tools and governance but does not
fully trace each requirement to observed failures.

Comparator: every major industrial requirement maps to failure evidence, design
implication, component owner, and acceptance test.

## Evidence Contract

Question: can Trial-1 failures be converted into testable AI-PostDoc product
requirements?

Primary criterion: at least the core failure families from Trial 1 are mapped to
requirements, component owners, acceptance tests, and non-claims.

Vetoes: missing failure evidence, missing acceptance test, or unsupported BGS
correctness claim.

Explanatory diagnostics: requirement count, owner coverage, acceptance-test
coverage, and uncovered failure families.

What will not be concluded: that any requirement has been implemented, or that
the BGS model has been repaired.

Preserved artifact: `requirements_traceability_matrix.md` plus
`phase_01_execution_log.md` and `phase_01_claude_review_round_01.md`.

## Pass/Fail Criterion

Pass if the matrix covers the core Trial-1 failure families and gives each one a
testable requirement. Fail if it only paraphrases lessons without buildable
requirements.

## Diagnostics That Can Veto

- Missing root-cause column.
- Missing acceptance-test column.
- Tool or governance requirements not tied to observed failures.
- Claims that Trial 1 established BGS model correctness.

## Explanatory Diagnostics

- Count of requirements.
- Count of requirements with explicit owner/component.
- Count of requirements with acceptance tests.

## Artifact Locations

Design artifact:
`docs/AIpostdoc/design/ai_postdoc_industrial_design_2026_05_20/requirements_traceability_matrix.md`

Review artifacts:
`docs/AIpostdoc/reviews/ai_postdoc_industrial_design_2026_05_20/`

## Claude Review Prompt

Review target class: `phase_execution_review_requirements`.
Review the Phase 1 execution log and requirements traceability matrix. Reject if
the matrix is not grounded in Trial-1 failures, lacks acceptance tests, or
quietly promotes BGS local artifacts to corrected-model claims.

## Stop/Continue Rule

Continue to Phase 2 only after the requirements matrix exists and is either
accepted by Claude or has a valid recorded blocked/review-unavailable
certificate with internal critical review. A review attempt must be recorded as
`phase_01_claude_review_round_01.md` or a later numbered round before stopping.
