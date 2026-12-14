# CS61 Proposal Rewrite Close Record

Date: 2026-06-27

Plan:

```text
docs/plans/ai_junior_pi_cs61_proposal_rewrite_from_cs60_plan_2026-06-27.md
```

## Objective

Produce a new proper reader-facing proposal/document version from the CS60 failure-corpus
reconstruction by patching the canonical v0 proposal, compiling the rendered artifact, obtaining
bounded Claude read-only review after explicit user approval, and recording honest limits.

## Close Verdict

```text
CS61_READER_FACING_CASE_STUDY_REWRITE_COMPLETE_WITH_LIMITS
```

This is a narrow close. It does not certify final proposal readiness, product capability, benchmark
victory, funding readiness, implementation readiness, BGS correctness, or unsupervised junior-PI
autonomy.

## Artifacts Produced Or Updated

- Plan:
  `docs/plans/ai_junior_pi_cs61_proposal_rewrite_from_cs60_plan_2026-06-27.md`
- Claude review prompt:
  `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs61_proposal_rewrite_claude_prompt_2026_06_27.md`
- Claude review result:
  `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs61_proposal_rewrite_claude_review_result_2026_06_27.md`
- New reader-facing TeX include:
  `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_cs61_case_study_rewrite_2026_06_27.tex`
- Canonical proposal TeX patched to render the CS61 include:
  `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex`
- Canonical rendered PDF:
  `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf`
- Canonical extracted text:
  `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.txt`
- Local review:
  `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs61_proposal_rewrite_review_2026_06_27.md`

## What Was Closed

CS60 was a study package, not a public proposal rewrite. CS61 closes the missing step of translating
that study package into rendered proposal prose. The canonical v0 proposal now contains two
reader-facing case-study chapters plus a synthesis chapter:

1. damaged-paper reconstruction;
2. proposal-writing failure;
3. missing composition layer.

The chapters explain, in public language, that the old process did not fail because no controls
existed. It failed because local controls did not compose into authority over the next action.

## Same-Artifact Repair Loop

Claude returned `ACCEPT_CS61_SCOPE_WITH_LIMITS` and flagged four same-artifact repair opportunities:

1. simplify remaining semi-private terms;
2. add a sharper ordinary scene for false completion;
3. make build lists feel like behavior rather than nouns;
4. distill thin-wrapper win/tie conditions into memorable loss sentences.

Codex patched the CS61 include accordingly, rebuilt the PDF, regenerated extracted text, and reran
focused checks.

## Verification Summary

Rendered artifact:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf
```

Checks:

- `latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex` passed.
- `pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt` passed.
- `pdfinfo` reports 117 pages.
- Build-log scan for warnings/errors/undefined/citation/fatal terms returned no matches.
- New CS61 headings appear in rendered text and TOC.
- Superseded CS59 headings are absent from rendered text.
- Patched same-artifact repair sentences appear in rendered text.

## Remaining Limits

1. This does not close the user's larger demand for a full serious study of the two lanes and the
   15,000-trace failure corpus.
2. This does not remove whole-document vocabulary debt from earlier sections of the 117-page proposal.
3. This does not add implementation diagrams, class structures, executable proof slices, or benchmark
   fixture code.
4. This does not make the proposal final. It creates a better current proposal version and an honest
   next frontier.

## Next Frontier

The next frontier should be a broader proposal-flow and build-specificity pass:

- move the strongest CS61 composition lesson earlier in the proposal;
- reduce whole-document private vocabulary;
- add implementation-visible diagrams/classes/interfaces for the controller, state, action checker, and
  benchmark fixtures;
- turn the two case studies into benchmark and prototype requirements that a builder can implement.

Do not start another broad prose expansion before writing a plan with this objective and a depth gate
that prevents closure by file existence alone.
