# BGS D265 Consolidated Final Issues Chapter Plan

Date: 2026-06-30

## Objective

Add a final reader-facing chapter to the D176 BGS monograph that consolidates
paper/appendix ambiguities, code/runtime issues, replication evidence, remaining
blockers, and the committee-facing verdict.

## Skeptical Plan Audit

The current report already discusses issues across Chapters 7--11, but the
document does not end with a single human-readable synthesis. The last chapter
is a notation and equation guide. That structure forces a committee reader to
assemble the final verdict from scattered sections.

Risks checked before editing:

- Wrong baseline: use the official RES paper and appendix findings already
  integrated into the monograph, not older working-paper assumptions.
- Proxy metric risk: do not treat code runs, artifact counts, or stored-output
  replay as final replication proof.
- Hidden overclaim risk: distinguish paper/appendix ambiguity from author error,
  same-surface code agreement from paper replication, and stored-output replay
  from exact structural OBC validation.
- Reader risk: avoid internal run labels in the final prose unless unavoidable.
- Artifact risk: compile the PDF and refresh extracted text after the patch.

Audit result: proceed. The edit is a synthesis of existing evidence, not a new
scientific claim.

## Evidence Contract

Question: Does the monograph now contain a final chapter summarizing all major
paper and code issues in committee-readable form?

Baseline: D176 before this patch, where issues are scattered across Chapters
7--11 and the document closes with a notation guide.

Primary pass criterion: the TeX contains a final numbered chapter before
`\backmatter` with prose sections covering official-source findings,
paper/appendix ambiguities, code/runtime issues, replication evidence, remaining
blockers, and final verdict.

Veto diagnostics:

- The chapter makes a final BGS truth claim not supported by the existing
  report.
- The chapter accuses the published paper of being wrong without reproducing
  the original source statement and the current evidence boundary.
- The chapter is mostly governance or artifact inventory rather than readable
  explanation.
- The PDF does not compile.

Explanatory diagnostics: table of contents position, extracted text check, page
count, LaTeX warnings.

Nonclaims: This patch does not create final code, close OBC validation, close
synthetic validation, or prove a paper-error accusation.

Artifacts:

- Updated TeX: `docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/bgs_human_derivation_monograph_d176.tex`
- Updated PDF: `docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/bgs_human_derivation_monograph_d176.pdf`
- Updated text extract: `docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/bgs_human_derivation_monograph_d176_pdf_text.txt`

## Result

Status: PASS for the narrow D265 objective.

The monograph now contains Chapter 12, `Consolidated Paper, Code, And
Replication Issues`, before the backmatter notation guide. The chapter covers:

- why the final synthesis chapter is needed;
- the main scientific finding;
- paper and appendix issues;
- code and runtime issues;
- replication evidence and limits;
- remaining committee blockers;
- final committee-facing verdict.

The backmatter notation-guide sections were changed to unnumbered sections with
TOC entries, so they no longer appear as numbered sections after the final
verdict chapter.

Build result: `latexmk -pdf -interaction=nonstopmode -halt-on-error
bgs_human_derivation_monograph_d176.tex` completed successfully. The rebuilt PDF
has 236 pages and was modified at 2026-06-30 20:01 HKT.

Known warnings: existing long-title overfull header warnings and a duplicate
page-anchor warning remain. No fatal build error occurred.

Nonclaims preserved: this patch does not close final-code, exact-OBC,
synthetic-validation, independent-regeneration, or final-paper-verdict gates.
