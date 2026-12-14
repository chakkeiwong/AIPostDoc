# BGS D387 Ridge Blocker Committee Report Integration Plan

Date: 2026-07-03 HKT

## Objective

Integrate the D382--D386 posterior-ridge evidence into the human-readable
committee report/PDF. The report must make the posterior conclusion clear to a
reader who has not seen the internal D-number artifacts: the active-lambda
surface has strong pydsge--Dynare parity evidence, but the posterior/synthetic
lane now has a live theta/shock-variance ridge blocker rather than
publication-grade posterior convergence.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the committee report accurately state the D382--D386 ridge evidence and avoid overclaiming posterior convergence? |
| baseline | Existing D176 committee report plus D382--D386 artifacts. |
| primary criterion | Add reader-facing prose that explains the ridge, the bounded ridge-spread runtime, the key numbers, and the nonclaim boundary. |
| veto diagnostics | D-number-only artifact prose; final BGS completion claim; publication-grade posterior convergence claim; omission of D386 live ridge blocker; no PDF rebuild. |
| explanatory diagnostics | TeX delta, PDF build, PDF text search for the new D386 language. |
| artifact | Updated `bgs_human_derivation_monograph_d176.tex/pdf` and D387 phase result. |

## Skeptical Plan Audit

| risk | response |
| --- | --- |
| Governance-only progress | PASS: the TeX body itself must change and the PDF must rebuild. |
| Reader cannot understand | PASS: prose must describe the experiment before giving numbers. |
| False completion | PASS: D387 is report integration only; it cannot close OBC/effect-size or Appendix I--L blockers. |
| Stale posterior statement | PASS: D386 live ridge blocker supersedes earlier weaker posterior-ridge wording. |

Verdict:

```text
D387_PLAN_AUDIT_PASS_REPORT_BODY_INTEGRATION
```

## Work Order

1. Patch the posterior/synthetic section with D382--D386 ridge explanation.
2. Patch the final verdict/nonclaim bullets to include the D386 live ridge
   blocker.
3. Rebuild the PDF.
4. Extract/search PDF text for the new ridge-blocker language.
5. Write D387 phase result and senior-PI readout.

