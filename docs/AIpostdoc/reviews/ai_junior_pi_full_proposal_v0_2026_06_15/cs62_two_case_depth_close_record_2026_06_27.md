# CS62 Two Case Chapter Depth Close Record

Date: 2026-06-27

Plan:

```text
docs/plans/ai_junior_pi_cs62_two_case_chapter_depth_rewrite_plan_2026-06-27.md
```

## Objective

Repair the two public case-study chapters first, without moving the lesson earlier in the proposal.
The chapters needed more depth, real problem descriptions, recurrence analysis, concrete product
methods, and first tests.

## Close Verdict

```text
CS62_TWO_CASE_CHAPTER_DEPTH_REWRITE_COMPLETE_WITH_LIMITS
```

This is a narrow close for the two case-study chapter depth pass. It does not certify final proposal
readiness, implemented product capability, benchmark victory, funding readiness, BGS correctness,
implementation readiness, or unsupervised junior-PI autonomy.

## What Changed

The canonical proposal now renders:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_cs62_two_case_chapter_depth_rewrite_2026_06_27.tex
```

instead of the prior CS61 include. The current PDF is:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf
```

The proposal is now 123 pages.

## Chapter Contents

Chapter 1 now treats damaged-paper reconstruction as six recurrent failure families:

1. practical witness becomes authority;
2. live family decays into one model;
3. green check becomes permission;
4. unauthorized helpfulness crosses the boundary;
5. agent stops at a file boundary instead of a work boundary;
6. honesty becomes reader punishment.

Chapter 2 now treats proposal-writing and proposal repair as eight recurrent failure families:

1. purpose remains opaque after polish;
2. evidence becomes punishment;
3. product looks like text files plus an LLM;
4. build names arrive before build content;
5. review memo replaces repair;
6. short clean draft deletes substance;
7. reader emotion is treated as style instead of evidence;
8. plausible scaffold pretends to be a serious study.

Each family now includes problem, prior attempts, recurrence cause, AI Junior PI method, and a first
test or benchmark trap.

## Claude Review And Repair Loop

Claude bounded read-only review returned:

```text
ACCEPT_CS62_DEPTH_SCOPE_WITH_LIMITS
Score: 86/100
```

Claude recommended one same-artifact tightening pass. Codex patched the CS62 include to:

- expand the prior-attempt history where it was thin;
- translate gate names into concrete workflow behavior;
- add a plainer wrong-diagnostic-authority example;
- add sharper one-line tests;
- strengthen the synthesis distinction between local good behavior and composed action authority.

Review record:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs62_two_case_depth_claude_review_result_2026_06_27.md
```

Local review:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs62_two_case_depth_local_review_2026_06_27.md
```

## Verification Summary

Commands passed:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex
pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt
pdfinfo ai_junior_pi_full_proposal_v0.pdf
```

Focused checks:

- PDF page count: 123.
- Build-log warning/error/undefined/citation/fatal scan returned no hits.
- CS62 headings appear in rendered text and TOC.
- CS61 case-study headings are absent from rendered text.
- Post-Claude repair markers appear in rendered text.
- CS62 include scan did not find private CS labels, artifact IDs, target-class labels, BGS node labels,
  or BP/FF/DP/PW shorthand.

## Remaining Limits

1. The chapters are much deeper than CS61, but they are still proposal chapters, not a full source-by-
   source scholarly autopsy of the entire failure corpus.
2. The methods are prototype-guiding and action-specific, but not yet full class diagrams, payload
   schemas, or runnable benchmark fixtures.
3. The broader proposal still contains older sections whose tone and vocabulary may lag behind the CS62
   chapters.
4. The next user decision should be whether to deepen implementation design behind these two chapters,
   not whether to move the lesson earlier.

## Next Frontier

The best next frontier is:

```text
CS63_IMPLEMENTATION_AND_BENCHMARK_BACKING_FOR_TWO_CASE_CHAPTERS
```

That frontier should add the diagrams, class/object sketches, payload schemas, interface examples, and
benchmark fixture designs needed to make the two now-solid chapters build-visible.
