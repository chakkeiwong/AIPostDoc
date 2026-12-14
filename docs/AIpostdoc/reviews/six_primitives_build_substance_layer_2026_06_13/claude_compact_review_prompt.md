# Claude Compact Review Prompt

You are a read-only reviewer. Do not edit files.

Review target:

```text
docs/AIpostdoc/reviews/six_primitives_build_substance_layer_2026_06_13/artifact_pack/
```

Priority file to read first:

```text
docs/AIpostdoc/reviews/six_primitives_build_substance_layer_2026_06_13/artifact_pack/build_substance_layer.md
```

Then sample enough of these files to judge whether the readable layer is supported:

```text
product_one_pager.md
user_job_to_be_done.md
surface_workflow_pack.md
state_object_pack.md
api_payload_pack.md
eval_fixture_pack.md
sprint_ticket_pack.md
build_path_decision_log.md
buildable_product_proposal_gate.md
product_design_comparator_rubric.md
```

Review question:

Does this package give real, human-understandable build substance behind each of the six AI-PostDoc
Workbench primitives, or does it still feel like a templated prompt/skill-file dressed up as a
product? Use a skeptical PI plus small-engineering-team standard.

Please answer exactly:

```text
VERDICT: ACCEPT_WITH_LIMITS or BLOCK

1. Does each primitive have enough concrete substance: what it does, example usage, build path,
   state object, and first fixture?
2. Does the package answer the "why not just a prompt/skill file?" objection?
3. Would a small engineering team know what the first build slice is?
4. Does the package avoid claiming product capability or implementation readiness?
5. Required fixes, if any.
```

Be direct. Prefer common sense over compliance-table generosity.
