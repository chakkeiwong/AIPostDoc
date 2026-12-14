# Read-Only Claude Review Prompt: Prior-Art Chapter Target-Reader Review

You are a read-only skeptical target reader. Do not edit files. Do not create files. Do not run
commands other than reading the supplied files if needed.

## Context

The AI Junior PI / AI PostDoc proposal is trying to convince a skeptical senior
academic-industrial reviewer that it is a serious 3-6 month product/research program, not a prompt
wrapper, governance document, tool catalogue, or vaporware pitch.

The current focus is Section 14:

```text
Prior Art, Existing Tools, And The "Is This Just X?" Test
```

Codex has already repaired the prior-art chapter by:

- expanding the tool/literature survey;
- adding a named-tool protected-transition example;
- replacing a rendered prototype-selection table with a prose shortlist;
- renaming and humanizing the old standing landscape gate as "How The Product Stays Humble As The
  Field Moves."

## Files To Read

Rendered text:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.txt
```

Plan:

```text
docs/plans/ai_postdoc_target_reader_review_prior_art_tools_chapter_2026-06-18.md
```

Local review and repair rationale:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/prior_art_target_reader_review_2026_06_18.md
```

## Review Scope

Read Section 14 in the rendered text, from:

```text
Prior Art, Existing Tools, And The "Is This Just X?" Test
```

through:

```text
The Kill Test
```

You may read the beginning of Section 15 only to judge the transition.

## Questions

1. Does Section 14 now pass a target-reader common-sense test?
2. Does it answer "why not just use X?" without sounding defensive?
3. Does it answer "why not just use a prompt/skill file?"
4. Does it make existing tools useful and respected rather than straw men?
5. Does the named-tool protected-transition example make the product nontrivial?
6. Does the prose shortlist work better than a table for a skeptical human reader?
7. What same-artifact fixes, if any, are required before this chapter can close?

## Required Output

Return a concise verdict:

```text
VERDICT: PASS | PASS_WITH_LIMITS | REPAIR_REQUIRED | REJECT

TARGET_READER_COMMON_SENSE: ...
READER_PULL_AND_NEGATIVE_EMOTION: ...
WHY_NOT_USE_X: ...
PROMPT_SKILL_FILE_RISK: ...
NAMED_TRANSITION_NONTRIVIALITY: ...
PRIOR_ART_SUBSTANCE: ...
MUST_FIX_BEFORE_CLOSE:
- ...
OPTIONAL_IMPROVEMENTS:
- ...
NON_CLAIMS_TO_PRESERVE:
- ...
```

Be direct. If the chapter still feels like a tool catalogue, governance language, or vaporware
shield, say so plainly.
