# D445 Phase 02 Subplan: PDF Build And No-Overclaim Audit

## Phase Objective

Build the D445 PDF, refresh text extract, and run a no-overclaim audit.

## Entry Conditions

Phase 01 passed. D445 TeX has report-body closure edits.

## Required Artifacts

- D445 PDF.
- D445 text extract.
- D445 final closure audit TSV.
- Phase 02 result note.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Does the rendered PDF contain the D445 closure upgrade and avoid forbidden claims? |
| Baseline/comparator | D445 TeX, D444 PDF. |
| Primary criterion | PDF builds, text extract contains D445 final closure language, no-overclaim search passes. |
| Veto diagnostics | LaTeX build failure; missing closure section in PDF text; forbidden positive claims. |
| Not concluded | PDF build does not certify scientific truth. |

## Forbidden Claims/Actions

- No source model edits.
- No destructive commands.

## Checks/Reviews

- `latexmk -pdf`.
- `pdftotext`.
- `pdfinfo`.
- Targeted `rg` no-overclaim audit.

## Handoff Conditions

Phase 03 may start after build and audit pass.

## Stop Conditions

Stop if the PDF cannot build after focused TeX repair or if no-overclaim audit
finds a material unsupported claim.
