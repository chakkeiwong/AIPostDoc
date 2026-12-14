# Claude Read-Only Review Prompt: Prominent Existing-Tool Survey

You are a read-only reviewer. Do not edit files.

Review whether the current AI Junior PI proposal now handles the existing-tool landscape in a way
that would be acceptable to a skeptical academic/industrial review panel.

Primary artifact:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.txt
```

Supporting survey:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/unified_tool_workbench_design_survey_2026_06_18.md
```

Focus on these proposal passages:

- early "Why This Is Not Just A Prompt" discussion;
- "AI PostDoc As A Unified Research Control Plane";
- "Existing Tools, Reuse, And The 'Is This Just X?' Test";
- tool survey subsections "Selection Criteria", "Tool-Family Survey And Current Decision", and
  "Current Build Decision".

Question:

```text
Does the proposal now explicitly survey the tools, explain them to a reader who does not already
know them, and justify why the selected candidates are the best first candidates for the project's
purpose?
```

Return a concise verdict:

```text
PASS
PASS_WITH_LIMITS
BLOCK
```

Then give:

1. one paragraph on whether the discussion is prominent enough;
2. one paragraph on whether the tool choices are justified rather than name-dropped;
3. the strongest remaining skeptical objection;
4. at most three concrete must-fix edits, if any.

Do not certify funding readiness, product capability, implementation readiness, benchmark wins, or
final dependency selection.
