# Claude Compact Review Prompt

You are a read-only reviewer. Do not edit files.

Review target:

```text
docs/AIpostdoc/reviews/six_primitives_proposal_rewrite_2026_06_12/rendered_artifact/ai_postdoc_workbench_six_primitives_proposal.tex
```

Context:

The proposal was recently patched only for a front-door compression/navigation pass. The goal is not
to shorten it into a few pages. The goal is to make a skeptical PI understand the opening decision,
how to read the Russian-doll layers, where proof stories begin, and what is not being claimed,
while preserving the deeper substance.

Please answer with exactly these sections:

```text
VERDICT: ACCEPT_WITH_LIMITS or BLOCK

1. Does the first page now make the decision request clear?
2. Does the navigation improve readability without deleting the Russian-doll substance?
3. Does the proposal avoid implying platform/build/funding/product/BGS/thesis readiness?
4. Is the required next frontier correctly the build-substance layer for the six primitives?
5. Required fixes, if any.
```

Use a common-sense PI/readability standard, not a compliance-table standard.
