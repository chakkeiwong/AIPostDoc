# CS61 Rendered Proposal Read-Only Review Prompt

You are Claude Code acting as a bounded read-only reviewer for Codex. Do not edit files. Do not run
long commands. Inspect only repository-local files referenced below and return a concrete verdict.

## Files To Inspect

- Plan:
  `docs/plans/ai_junior_pi_cs61_proposal_rewrite_from_cs60_plan_2026-06-27.md`
- Rendered proposal text:
  `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.txt`
- New CS61 case-study include:
  `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_cs61_case_study_rewrite_2026_06_27.tex`
- Prior CS60 review, for intended repair direction:
  `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs60_failure_corpus_reconstruction_2026_06_27/cs60_claude_review_result.md`

## Review Standard

The user explicitly says the goal is not complete merely because a package exists. Review the
rendered proposal as a skeptical but fair first-time panel reader: a good academic and seasoned
technical manager who has not lived inside this project.

Within the narrow CS61 scope, decide whether the proposal now contains a proper reader-facing
case-study rewrite from the CS60 failure-corpus reconstruction. This is not final proposal readiness.
It is only the CS61 layer.

Check whether the rendered proposal:

1. Replaces private taxonomy with a small number of memorable, human-readable episode chains.
2. Makes the two case studies understandable without knowing BGS, CS60, CS61, file names, or internal
   artifact lore.
3. Shows why the repeated failures are not solved by "just write a better prompt/skill/reset memo."
4. Shows specific product behavior, not only slogans: what state exists, what proposed action is
   checked, what is blocked, what continues, what the senior PI receives.
5. Preserves the crucial lesson that local controls sometimes worked, but did not compose into
   action authority.
6. Lets serious baselines win or tie: direct Codex/Claude, good prompt, skill file, reset memo,
   templated audit, or thin wrapper.
7. Avoids release-by-file-existence: the reader should feel that the work was actually transformed
   into proposal prose, not merely appended as process residue.

## Required Output

Return:

- Verdict, exactly one of:
  - `ACCEPT_CS61_SCOPE_WITH_LIMITS`
  - `REVISE_CS61_BEFORE_CLOSE`
  - `BLOCK_CS61_REWRITE`
- The strongest reason for the verdict.
- Top 5 concrete defects, if any, with enough location clues for Codex to patch.
- The best 3 paragraphs or moves, if any.
- Whether any defect is a same-artifact patch within CS61 scope, or whether it requires a broader
  future proposal rewrite.
- A final one-paragraph recommendation to Codex.

Do not certify final proposal readiness, funding readiness, product capability, benchmark win, or
implementation readiness.
