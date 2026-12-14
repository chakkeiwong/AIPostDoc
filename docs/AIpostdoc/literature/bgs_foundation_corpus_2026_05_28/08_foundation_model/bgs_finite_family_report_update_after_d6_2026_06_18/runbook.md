# Runbook

Date: 2026-06-18

Plan:

```text
docs/plans/bgs_finite_family_report_update_after_d6_plan_2026_06_18.md
```

Master-program row:

```text
0.859CR
```

## Objective

Update the senior-PI finite-family BGS report after D5, D6, and post-D6 source/economic/dynamic
discrimination.

## Execution Mode

```text
READER_FACING_REPORT_UPDATE
NO_NEW_RUNTIME
NO_MODEL_FILE_EDIT
NO_YAML_EDIT
NO_CANDIDATE_GENERATION
NO_CANDIDATE_REPAIR
```

## Report Principle

The report must open with the human conclusion, not with internal artifact names. Candidate IDs and
branch labels are audit details. The senior PI should see first:

```text
D6 made the finite-family result stronger, not singleton.
```

## Planned Build

```text
pandoc bgs_finite_family_report_update_after_d6.md -o bgs_finite_family_report_update_after_d6.tex
pandoc bgs_finite_family_report_update_after_d6.md -o bgs_finite_family_report_update_after_d6.pdf
pdftotext bgs_finite_family_report_update_after_d6.pdf bgs_finite_family_report_update_after_d6_pdf_text.txt
```

