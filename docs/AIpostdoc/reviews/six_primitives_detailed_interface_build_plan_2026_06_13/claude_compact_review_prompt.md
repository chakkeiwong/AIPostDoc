# Claude Compact Review Prompt

You are a read-only reviewer. Do not edit files.

Review target:

```text
docs/AIpostdoc/reviews/six_primitives_detailed_interface_build_plan_2026_06_13/artifact_pack/detailed_interface_build_plan.md
```

Context:

The AI-Postdoc Workbench proposal previously introduced six primitives and then added a compressed
"What We Would Actually Build" layer. The current artifact is a deeper implementation-precondition
design packet. It should specify interface, usage, state, failure recovery, and first build path
for each primitive, but it must remain design-only and human-readable.

Review question:

Does this artifact give a concrete, credible, human-readable building plan for each Workbench
function, without becoming a dry table dump or implying code/product/implementation/funding/BGS
readiness?

Please answer exactly:

```text
VERDICT: ACCEPT_WITH_LIMITS or BLOCK

1. Does each primitive have a concrete interface/use/build design?
2. Does the artifact answer the skeptical "why not just a prompt/skill file/checklist?" objection?
3. Would a senior academic/industrial reviewer understand the product and want at least to inspect
   the next layer, or is it still too dry/private?
4. Does it preserve design-only boundaries and avoid claiming code exists, tests pass, product
   capability, implementation readiness, funding/panel readiness, BGS correctness, runtime/model-file
   authorization, `.mod`/YAML authorization, or unsupervised autonomy?
5. Required fixes, if any.
```

Use a common-sense product-reader standard. Prefer direct criticism over compliance generosity.
