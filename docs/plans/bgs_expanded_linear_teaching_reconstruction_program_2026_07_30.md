# BGS Expanded Linear Teaching Reconstruction Program

Date: 2026-07-30

Status: `complete_candidate_independent_human_reader_pending`

## Objective

Create a third, non-overwriting BGS report that keeps the continuous causal
narrative of the 419-page candidate while restoring useful teaching material
lost relative to the protected 423-page original.  The final rendered report
must be longer than the protected original because it retains the original
scientific substance and adds worked explanations and figures.  Length is an
expected consequence of the teaching burden, not a padding target.

## Bound Inputs

- Protected original PDF:
  `docs/AIpostdoc/finalBGS/bgs_domain_reader_rewrite.pdf`
- Protected original TeX:
  `docs/AIpostdoc/finalBGS/bgs_domain_reader_rewrite_2026_07_28/bgs_domain_reader_rewrite.tex`
- Current linear candidate PDF:
  `docs/AIpostdoc/finalBGS/bgs_linear_teaching_reconstruction.pdf`
- Current linear candidate TeX:
  `docs/AIpostdoc/finalBGS/bgs_linear_teaching_reconstruction_2026_07_30/bgs_linear_teaching_reconstruction.tex`
- New output directory:
  `docs/AIpostdoc/finalBGS/bgs_expanded_linear_teaching_reconstruction_2026_07_30/`
- New output PDF:
  `docs/AIpostdoc/finalBGS/bgs_expanded_linear_teaching_reconstruction.pdf`

## Repairs

1. Restore the Part I teaching sequence that was disabled in the 419-page
   candidate: predecessor motivation, live BGS questions, evidence classes,
   hidden states, measurement, filtering, likelihood, prior, posterior, MCMC,
   and identification-ridge intuition.
2. Stage that sequence after the economic sign chain and before formal
   reconstruction, preserving the worked survey example and local equations.
3. Restore the displaced equation-family exposition to the main BGS route,
   where the reader first maps the familiar economy into Appendix C.
4. Expand the causal error synthesis with the explicit distinctions compressed
   from the protected chapter, including compatibility versus economics,
   accepted- versus full-amplitude evidence, QL/rank status, and current versus
   superseded candidate specifications.
5. Preserve all current figures, derivations, numerical evidence, source
   boundaries, and the final scientific verdict.

## Passage Disposition Standard

Every materially changed protected passage must be classified as:

- retained in the main reader route;
- rewritten in the main route with the same teaching function;
- retained in the Verification Record because it is optional checking detail;
- merged with an exact destination and no lost premise; or
- omitted only with a concrete duplication reason.

An explanation needed at first encounter cannot be classified as retained
merely because a specialist version appears after the verdict.

## Skeptical Preflight

- **Wrong baseline:** both the protected original and the 419-page candidate
  are hash-bound before edits.
- **Page-count proxy:** exceeding 423 pages is necessary but not sufficient.
  Restored sections must have named teaching functions and survive rendered
  inspection.
- **Padding risk:** no duplicate chapter, repeated conclusion, or equation may
  be added solely to increase length.
- **Contradiction risk:** restored early material must preview later formal
  chapters without making a second scientific claim or using conflicting
  notation.
- **Label risk:** early restored equations receive unique labels or deliberate
  aliases; duplicate labels veto the build.
- **Catastrophic deletion risk:** final comparison requires zero missing
  protected compiled labels, figures, citations, and bibliography entries,
  plus a rendered-text and passage-disposition comparison.
- **Appendix-hiding risk:** a premise required in Chapters 1--14 must remain in
  Chapters 1--14 even when a fuller specialist derivation also appears later.
- **Shared-worktree risk:** only the new candidate directory, new PDF, this
  plan, and its comparison record may change.

Preflight verdict: `PASS_WITH_EXPLICIT_NO_PADDING_AND_MAIN_ROUTE_PRESERVATION`.

Execution verdict: `PASS`.  The non-overwriting candidate compiles to 425
pages and 177,388 words under the common `pdftotext -layout` comparison.  It
contains every compiled label and graphics route from the protected original
and the preceding candidate.  The detailed comparison and passage dispositions
are recorded in
`docs/AIpostdoc/finalBGS/bgs_expanded_linear_teaching_reconstruction_2026_07_30/final_comparison_and_changes_2026_07_30.md`.

## Verification

1. Compile the new entry point with `latexmk`.
2. Require more than 423 pages and more rendered words than the protected
   original, while reporting why the increase occurred.
3. Check labels, citations, bibliography, graphics, equations, references,
   overfull boxes, placeholders, and domain language.
4. Render and inspect every new or materially changed page at normal
   resolution, plus a full main-route contact sheet.
5. Compare protected original, 419-page candidate, and expanded candidate by
   pages, words, headings, figures, labels, displayed mathematics, and named
   teaching changes.
6. Record every intentional omission and explain why it is genuine
   duplication rather than useful content.
7. End as `complete_candidate_independent_human_reader_pending` unless a human
   reader accepts the document.
