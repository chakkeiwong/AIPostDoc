# CS62 Two Case Chapter Depth Review Prompt

You are Claude Code acting as a bounded read-only reviewer for Codex. Do not edit files. Do not run
long commands. Inspect only repository-local files referenced below and return a concrete verdict.

## Files To Inspect

- Plan:
  `docs/plans/ai_junior_pi_cs62_two_case_chapter_depth_rewrite_plan_2026-06-27.md`
- Rendered proposal text:
  `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.txt`
- CS62 TeX include:
  `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_cs62_two_case_chapter_depth_rewrite_2026_06_27.tex`
- CS60/CS58 source substrate for spot-checking:
  `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs60_failure_corpus_reconstruction_2026_06_27/cs60_failure_family_atlas.md`
  `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs60_failure_corpus_reconstruction_2026_06_27/cs60_prevention_mechanism_map.md`
  `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs58_two_case_study_reconstruction_2026_06_27/cs58_four_question_failure_matrix.md`
  `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/two_case_study_failure_prevention_design_doc_2026_06_27.md`

## Review Standard

The user rejected the prior CS61 layer as too shallow. The current task is not to move the lesson
earlier in the proposal. It is to make two solid chapters first.

Review the CS62 chapters as a skeptical but fair first-time panel reader: a good academic and seasoned
technical manager who does not know the private BGS or proposal history. Ask whether the chapters now
have:

1. true descriptions of the actual problems;
2. a serious account of what mechanisms had already been tried;
3. convincing analysis of why the same problems kept recurring;
4. concrete AI Junior PI methods that change future actions;
5. first tests or benchmark traps for each major mechanism;
6. public-readable prose without requiring file/artifact literacy;
7. enough depth to be a serious proposal chapter pair, while not claiming final product capability.

Be strict. If this still reads as slogans, say so. If the methods are names without implementation
behavior, say so. If the evidence burden is still too compressed for the claims, say so.

## Required Output

Return:

- Verdict, exactly one of:
  - `ACCEPT_CS62_DEPTH_SCOPE_WITH_LIMITS`
  - `REVISE_CS62_BEFORE_CLOSE`
  - `BLOCK_CS62_DEPTH_REWRITE`
- Score out of 100 against the user's standard for these two chapters, with one-sentence rationale.
- Top 7 concrete defects, with enough location clues for Codex to patch.
- Top 5 strongest improvements over CS61.
- Whether defects are same-artifact CS62 repairs or broader future proposal work.
- Final recommendation to Codex.

Do not certify final proposal readiness, funding readiness, product capability, benchmark win, or
implementation readiness.
