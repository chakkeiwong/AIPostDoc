# Claude Compact Review Prompt

You are a read-only reviewer. Do not edit files.

Review target:

```text
docs/AIpostdoc/reviews/six_primitives_proposal_rewrite_2026_06_12/rendered_artifact/ai_postdoc_workbench_six_primitives_proposal.txt
```

Context:

The live AI-Postdoc Workbench proposal has just been patched with a short excerpt from the detailed
interface and agent-building plan. The patch added:

```text
What It Feels Like In Five Minutes
Two Build Clocks
validator nucleus vs closed-loop MVP
Option C: Builder-Facing MVP Specification
```

Review question:

Does the proposal now gain concrete, human-readable product-design substance from the detailed
building plan without becoming dry, stale, or overclaiming implementation/product/funding/BGS
readiness?

Please answer exactly:

```text
VERDICT: ACCEPT_WITH_LIMITS or BLOCK

1. Does the new five-minute walkthrough make the product feel concrete to a skeptical PI or
   industrial research leader?
2. Does the two-build-clock distinction clarify the build path without implying sprint approval?
3. Is Option C now consistent with the completed 0.859AX detailed design packet?
4. Does the proposal preserve non-claims: no code existence, tests passed, product capability,
   implementation readiness, funding/panel readiness, BGS correctness, runtime/model-file
   authorization, `.mod`/YAML authorization, or unsupervised autonomy?
5. Required fixes, if any.
```

Use a common-sense proposal-reader standard. Prefer direct criticism over compliance generosity.
