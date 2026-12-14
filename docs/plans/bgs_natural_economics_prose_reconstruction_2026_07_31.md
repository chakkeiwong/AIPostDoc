# BGS Natural Economics Prose Reconstruction

Date: 2026-07-31

Status: `in_progress`

## Purpose

Rewrite the complete July 31 BGS report in natural economics, finance,
statistics, and software language without shortening away its mathematical or
scientific content. The primary reader is a scientifically trained chemistry or
physics panel member with calculus and elementary probability, but no assumed
knowledge of DSGE, New Keynesian macroeconomics, Bayesian estimation, Dynare,
pydsge, or occasionally binding constraints.

The repair covers the whole rendered report, including the post-conclusion
derivation, computation, replication, provenance, and reference chapters. It is
not an introduction-only patch, a banned-word replacement, or a new layer of
reader boxes around unchanged prose.

## Baseline And Candidate

Protected baseline directory:

`docs/AIpostdoc/finalBGS/bgs_complete_visual_teaching_reconstruction_2026_07_31/`

Protected baseline TeX SHA-256:

`ba08fda2c3fc204b9ac2bb144d6ef549c1f614c2a757cecb6b1b2b3342236261`

Protected baseline PDF:

`docs/AIpostdoc/finalBGS/bgs_complete_visual_teaching_reconstruction_2026_07_31.pdf`

Protected baseline PDF SHA-256:

`eddab78f058a96757d1f15ee0daac7eea4ea8a7da25c34eb4560e9ec907fb1f9`

New candidate directory:

`docs/AIpostdoc/finalBGS/bgs_natural_economics_prose_reconstruction_2026_07_31/`

New candidate PDF:

`docs/AIpostdoc/finalBGS/bgs_natural_economics_prose_reconstruction_2026_07_31.pdf`

## Reader-Facing Standard

1. State economic assumptions and modeling choices positively.
2. Name households, firms, banks, the central bank, prices, returns,
   constraints, expectations, shocks, estimates, and computations directly.
3. Use software language only for actual software, data, numerical methods, or
   reproducibility.
4. State a limitation only when it prevents a plausible stronger inference;
   explain the inference and why the distinction matters.
5. Explain why an equation is needed, show nontrivial derivation steps, state
   timing and assumptions, and interpret the economic meaning.
6. Keep authoring scaffolds, review vocabulary, and project history out of the
   reader-facing argument unless the history itself is evidence under study.
7. Prefer continuous scholarly prose to repeated questions, commands, boxes,
   and manuscript-management narration.
8. Preserve direct scientific verdicts. Natural prose must not soften a
   mathematical or implementation mismatch.

## Execution Order

1. Calibrate the revised policy on Chapter 1 and Chapter 12, covering both
   economic exposition and genuine software discussion.
2. Rewrite the introduction and Parts I--III in rendered order.
3. Rewrite Parts IV--VI, including the independent mathematical and pydsge
   issue chapters.
4. Rewrite the conclusion and all post-conclusion technical, replication,
   provenance, and reference material.
5. Compile after each major batch and inspect changed pages in context.
6. Run a complete rendered-order language and transition read.
7. Run a fresh-model diagnostic on the completed candidate and repair confirmed
   interruption points.

## Preservation Vetoes

Pause and investigate if the candidate loses or changes without explicit
technical review:

- an equation or derivation step;
- a label, citation, or imported scientific figure;
- a mathematical, theoretical, pydsge, replication, or numerical finding;
- a source attribution or distinction between paper, code, and local
  reconstruction;
- an assumption, feasible-set condition, uncertainty statement, or limitation
  that prevents a real mistaken inference;
- a substantial number of pages or words inconsistent with the removal of
  redundant prose alone.

## Skeptical Preflight

- **Baseline:** the 513-page July 31 visual teaching candidate, not the original
  committee report or an earlier shorter reconstruction.
- **Proxy risk:** word counts, phrase counts, compilation, and model review are
  diagnostics only. The actual TeX/PDF prose must change throughout the report.
- **Local-optimization risk:** both the main teaching route and the inherited
  technical body are in scope. Repair cannot stop after Chapter 1 or the front
  matter.
- **Register risk:** terms such as `object`, `validation`, and `artifact` are
  judged in context. Legitimate software and statistical uses remain.
- **Rigor risk:** the repair changes exposition, not scientific conclusions.
  Direct error classifications and all protected mathematics remain.
- **Content-collapse risk:** the candidate is a separate copy; preservation
  comparisons run after every batch and at completion.
- **Review risk:** a fresh language model supplies diagnostic evidence only.
  Final human acceptance remains pending.

Preflight verdict:

`PASS_NON_OVERWRITING_WHOLE_BODY_REPAIR_WITH_CONTENT_PRESERVATION_VETOES`

## Execution Record

Status: `completed_candidate_pending_human_acceptance`

- Register calibration completed across the introduction, Chapter 1, pydsge
  and Dynare chapters, issue chapters, conclusion, and inherited technical
  record. Internal candidate labels remain only where provenance requires them.
- The complete rendered Parts I--VIII were repaired in the candidate namespace;
  this was not an introduction-only pass.
- The candidate compiled successfully with `latexmk` to 511 pages. Rendered
  samples were inspected for the opening, mechanism and issue chapters, the
  conclusion, and the verification record.
- Preservation checks retain 474 equation units, 1,038 labels, 27 imported
  scientific figures, and the complete heading inventory. The final log has no
  undefined references or citations, duplicate labels, fatal errors, or
  overfull-box diagnostics.
- The fresh diagnostic was performed locally by Codex on bounded rendered
  ranges. Claude review was not run because private report excerpts could not
  be disclosed to the external service under the repository's cross-agent
  policy. No confirmed reader-facing defect was found in the local samples.
- The candidate PDF contains 204,562 extracted words versus 206,094 in the
  protected baseline, a reduction of 1,532 words. This is attributable to
  removing repeated supervisory labels and replacing governance-heavy phrases;
  equations, labels, figures, headings, findings, and technical records were
  preserved.

Final evidence:

- Candidate TeX:
  `docs/AIpostdoc/finalBGS/bgs_natural_economics_prose_reconstruction_2026_07_31/bgs_natural_economics_prose_reconstruction.tex`
- Candidate PDF:
  `docs/AIpostdoc/finalBGS/bgs_natural_economics_prose_reconstruction_2026_07_31.pdf`
- Candidate PDF SHA-256:
  `06bb990d3168751ab33c7584fa53462876e7a64fb80445e9acaafd386df3e343`
- Whole-document audit:
  `docs/AIpostdoc/finalBGS/bgs_natural_economics_prose_reconstruction_2026_07_31/whole_document_audit.json`
- Hierarchical readability audit:
  `docs/AIpostdoc/finalBGS/bgs_natural_economics_prose_reconstruction_2026_07_31/hierarchical_readability.json`

Structural validators and local model reading are diagnostics only. Human panel
acceptance remains pending.
