# BGS Flow Recomposition And Verification Companion

Date: 2026-07-31

Status: `executed_candidate_built_human_reader_pending`

## Purpose

Produce a new, protected comparison candidate for the BGS report after the
finding that the 519-page single volume still felt like several documents
assembled together. The paper's mathematical problems and the pydsge problems
remain in the main scientific argument. The exhaustive source, computation,
and provenance material is preserved as a separately titled companion volume.

The target is not a shorter report. It is a clearer division of labor between:

```text
QE puzzle and model foundations
-> BGS mathematical and pydsge diagnosis
-> consequences for the QE interpretation
-> committee verdict
```

and:

```text
source-order derivations
-> implementation and numerical detail
-> published-object checks
-> provenance and reference maps
```

## Bound Artifacts

Protected source candidate:

`docs/AIpostdoc/finalBGS/bgs_mathematical_economic_teaching_reconstruction_2026_07_31/`

New candidate namespace:

`docs/AIpostdoc/finalBGS/bgs_flow_recomposition_2026_07_31/`

Main reader-facing PDF:

`docs/AIpostdoc/finalBGS/bgs_flow_recomposition_main.pdf`

Verification companion PDF:

`docs/AIpostdoc/finalBGS/bgs_flow_recomposition_companion.pdf`

The original candidate was not overwritten.

## Skeptical Preflight

| Risk | Audit question | Decision |
| --- | --- | --- |
| Wrong baseline | Is the latest 519-page mathematical/economic candidate the protected baseline? | Yes; its TeX and PDF remain unchanged. |
| Error demotion | Could the BGS-paper or pydsge error chapters be moved out of the main report? | No; both remain before the committee conclusion in the main PDF. |
| Cosmetic split | Could this merely rename Parts VIII--IX without changing the reader route? | No; the main route stops before the verification archive, and duplicate household/conclusion scenes are removed from the rendered main route. |
| Content loss | Could source derivations or numerical evidence disappear? | No; the companion uses the same shared TeX source and contains the complete post-verdict archive. Inventories were compared after compilation. |
| Shortening proxy | Could the 203-page main report be called better because it is shorter? | No; page count is reported only as the consequence of moving the companion and removing exact duplicate teaching scenes. |
| Broken links | Could the separate builds leave undefined references? | Main and companion were rebuilt after the final guard and visual-macro changes; logs contain no unresolved-reference or fatal-error findings. |
| Local style patch | Could callback wording changes substitute for global flow repair? | No; they are paired with the structural two-volume boundary and duplicate-scene removal. They are a bounded next comparison, not final reader acceptance. |

Preflight verdict: `PASS_WITH_EXPLICIT_HUMAN_READER_PENDING`.

## Authoring Changes

1. Copy the protected candidate into the new namespace.
2. Keep one shared TeX source for all equations, issue findings, and evidence.
3. Add a build flag that renders either the reader-facing main route or the
   post-verdict verification archive.
4. End the main route after the committee conclusion and bibliography.
5. Render the source-led derivation, detailed computational, published-object,
   provenance, and notation records only in the companion.
6. Remove the repeated SME household scene from the main route because the
   fuller two-period derivation immediately following it performs the same
   teaching job. The source file remains preserved.
7. Remove the repeated SME conclusion scene from the main route because its
   mechanism/evidence/verdict is immediately restated in the committee chapter.
   The source file remains preserved.
8. Replace generic `Return to the earlier visual` wording in the reader route
   with direct economic transitions while retaining analytical visuals where
   they carry a distinct message.
9. Compile both PDFs and inspect their beginnings, boundaries, conclusions,
   and bibliographies.
10. Compare content inventories and record the remaining human-reader boundary.

## Preservation Contract

The shared candidate source retains the original counts for its inherited
equation environments and labels. The companion must contain the source-led
Appendix C families, pydsge/Dynare implementation record, numerical evidence,
published-object dossier, provenance, and notation guide. The main report must
contain:

- the QE motivation and foundation model;
- the mathematical/economic teaching route;
- the BGS candidate reconstruction;
- `Mathematical And Theoretical Issues In The BGS Paper And Appendices`;
- `pydsge Bugs, Runtime Issues, And Their Mathematical Causes`;
- `Where the Reconstruction Still Breaks, and Why It Matters`;
- the computational findings needed to interpret the errors; and
- the committee conclusion.

## Verification Commands

```bash
cd docs/AIpostdoc/finalBGS
latexmk -pdf -interaction=nonstopmode -halt-on-error \
  bgs_flow_recomposition_2026_07_31/bgs_flow_recomposition_main.tex
latexmk -pdf -interaction=nonstopmode -halt-on-error \
  bgs_flow_recomposition_2026_07_31/bgs_flow_recomposition_companion.tex
pdfinfo bgs_flow_recomposition_main.pdf
pdfinfo bgs_flow_recomposition_companion.pdf
pdftotext -layout bgs_flow_recomposition_main.pdf /tmp/bgs-flow-main.txt
pdftotext -layout bgs_flow_recomposition_companion.pdf /tmp/bgs-flow-companion.txt
```

## Execution Result

The new main report builds to 203 pages and the companion builds to 312 pages.
The prior single-volume candidate was 519 pages. The two new volumes therefore
total 515 pages; the difference is the two exact duplicate teaching/conclusion
scenes removed from the rendered main route, not a deletion of the error,
derivation, or evidence material.

The main extracted text contains the mathematical issue chapter, the pydsge
issue chapter, the integrated break/diagnosis chapter, and the committee
conclusion. It does not contain the verification-record or technical-record
headings. The companion contains the source-led derivations, detailed
computational evidence, technical numerical record, published-object dossier,
provenance, notation guide, and bibliography.

Equation and label inventories of the shared source are unchanged from the
protected candidate. The main and companion logs have no fatal errors,
undefined references, multiply defined labels, or overfull-box diagnostics.

## Interpretation Boundary

This is a structural and reader-route comparison candidate, not reader
acceptance. No panel member has read it continuously, and no fresh Claude or
Codex read has been used as a substitute for that human decision. The two-volume
architecture is intended to make that future read less tiring and to ensure
that the errors remain the scientific destination rather than an appendix.
