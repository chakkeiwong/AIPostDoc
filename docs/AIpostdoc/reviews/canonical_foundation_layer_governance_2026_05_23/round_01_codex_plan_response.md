# Round 01 Codex Plan Response

Date: 2026-05-23
Target class: `canonical_foundation_layer_plan_review`
Claude verdict: `REJECT`

## Response

Claude's veto is accepted as valid. The plan stated that the trigger test must be updated to use
generic package filenames, but it did not explicitly classify the current BGS-specific trigger-test
template as an outdated draft to be rewritten during execution.

## Required Plan Patch

Patch
`docs/AIpostdoc/plans/canonical_foundation_layer_governance_plan_2026-05-23.md`
so that:

- the current `foundation_autonomy_trigger_test.md` is named as a draft test oracle requiring
  genericization;
- the generic required package filenames are listed in the trigger-test section;
- BGS-specific names are allowed only in a separate project-instantiation subsection and cannot
  replace the generic package contract;
- the execution steps require the trigger test to fail closed if it still uses only BGS-specific
  artifact names.

Rebuttal-only response: not used.

