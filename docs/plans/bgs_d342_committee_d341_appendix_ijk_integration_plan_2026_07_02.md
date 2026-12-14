# BGS D342 Committee D341 Appendix I/J/K Integration Plan

Date: 2026-07-02

## Objective

Integrate the D341 honest-budget Appendix I/J/K mode-continuation evidence into
the committee monograph and rebuild the PDF. D341 materially supersedes the
weaker D316 stopping-point sentence because it repairs the D316 evaluation
accounting weakness and still leaves all I/J/K clouds partial.

Endpoint:

```text
D342_COMMITTEE_D341_APPENDIX_IJK_INTEGRATION_ACCEPTED
D342_COMMITTEE_D341_APPENDIX_IJK_INTEGRATION_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the committee report accurately reflect D341's stronger Appendix I/J/K pre-sampler blocker evidence? |
| baseline/comparator | Current D176 monograph text after D340, D316 text, and D341 phase/result tables. |
| primary criterion | The report says D341 is the current honest-budget stopping point, gives the key gains/evaluation counts/final cloud failures, preserves nonclaims, compiles to PDF, and extracted text verifies the update. |
| diagnostics that can veto | TeX build failure, rendered text missing D341, stale wording that D316 is the current stopping point, or new claims of certified posterior modes/samplers/tables/figures. |
| explanatory diagnostics | Source diff, `pdftotext` text check, PDF page count. |
| not concluded | No final BGS replication, no Appendix I/J/K posterior mode, no covariance/Hessian, no sampler convergence, no appendix table/figure replication, no paper-error claim. |
| artifact | Updated monograph TeX/PDF/text extract and D342 phase result. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D342 starts from the D340-updated monograph and D341 result artifacts. |
| proxy promotion | PASS: D341 is described as deterministic pre-sampler evidence only. |
| missing stop conditions | PASS: edit two report sections, rebuild PDF, verify text. |
| hidden assumptions | PASS: the plan explicitly forbids treating D341 warm starts as modes. |
| artifact relevance | PASS: the report currently contains stale D316 stopping-point language. |

Audit verdict:

```text
D342_PLAN_AUDIT_PASS_D341_REPORT_INTEGRATION
```

## Execution Steps

1. Patch the Appendix I/J/K runtime narrative to add D341 after D316.
2. Patch the final nonclaim and gate-matrix language to mention D341.
3. Rebuild the monograph PDF.
4. Refresh extracted text and verify D341 appears and stale D316 stopping-point
   wording is gone.
5. Write a D342 phase result.

## Allowed

- TeX/report edits, PDF rebuild, extracted-text checks.
- Package-local D342 result note.

## Forbidden

- Source YAML/data/model edits.
- New runtime diagnostics.
- Claims of certified Appendix I/J/K posterior modes, covariance, samplers,
  tables, figures, full BGS replication, or paper error.
