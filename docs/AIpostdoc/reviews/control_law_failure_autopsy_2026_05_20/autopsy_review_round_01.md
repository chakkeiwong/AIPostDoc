# Autopsy Review Round 01: AI-PostDoc Control-Law Failure Autopsy

Date: 2026-05-20
Target class: `ai_postdoc_control_law_failure_autopsy`
Reviewer: Claude Code

## Verdict

`ACCEPT`

## Major Blockers

None.

## Required Changes

Claude requested two tightening edits, neither a major blocker:

- distinguish current validator behavior from proposed future
  document-substance gates in the "Current Decision Kernel catches it?" cells;
- name the existing `thin_pdf_checklist_convergence.json` fixture directly in
  the matrix for traceability.

These edits were applied in:

- `docs/AIpostdoc/plans/ai_postdoc_control_law_failure_autopsy_2026-05-20.md`

## Optional Improvements

- Cite the prior convergence-risk source more directly when criticizing the old
  Stage 0 implementation recommendation.
- Add a short distinction between BGS as design evidence and BGS as scientific
  claim. The existing non-claims already cover this.

## Replay And Policy Gap Assessment

Claude accepted the autopsy's replay-gap diagnosis as concrete and minor-scoped.
Recommended scoped update:

- add a failing replay fixture for `design_outline_substance_gap`;
- encode a serious design-document plan whose `quality_standard` and stop
  condition allow section coverage or paragraph-scale chapters to count as
  `industrial_grade_substance`;
- add one pytest assertion that the fixture blocks.

This update was implemented in:

- `docs/AIpostdoc/decision_kernel/replay_fixtures/design_outline_substance_gap.json`
- `src/dynaremcp/decision_kernel.py`
- `tests/test_decision_kernel.py`

## Review Text Summary

Claude's key assessment:

- the autopsy is not narrative-only because it turns failures into gates,
  fixture requirements, and non-transferability rules;
- it directly connects thin-PDF failure to BGS/full-case-study lessons;
- it blocks PDF rewrite and broader implementation behind explicit gates;
- it avoids new BGS scientific claims;
- its main weakness was possible overstatement of current validator coverage,
  which was corrected after review.

## Convergence Decision

Review converged in round 1. No additional Claude rounds were required.

