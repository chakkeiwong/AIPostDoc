# Hostile Claude Plan Review Prompt: Artifact-Level Mini-Demo Exhibit

You are Claude Code acting as a hostile reviewer of an AI-PostDoc plan.

Try to reject this plan before accepting it.

Start with exactly:

```text
VERDICT: ACCEPT
```

or:

```text
VERDICT: REJECT
```

Review target:

```text
ai_postdoc_artifact_level_mini_demo_exhibit_plan_review
```

Inspect:

```text
docs/plans/ai_postdoc_artifact_level_mini_demo_exhibit_decision_plan_2026-06-03.json
docs/plans/ai_postdoc_artifact_level_mini_demo_exhibit_plan_2026-06-03.md
docs/AIpostdoc/decision_kernel/validation_records/artifact_level_mini_demo_exhibit_plan_2026-06-03.json
docs/AIpostdoc/reviews/installed_lesson_consumption_2026_06_03/installed_gate_consumption_verdict.md
docs/AIpostdoc/reviews/proposal_front_door_repair_trial_2026_06_02/reader_pull_aggregation_round_01.md
```

Reject if any are true:

- Decision Kernel validation is missing or failed;
- the plan creates the mini-demo instead of planning it;
- the plan omits any required component: Objective Contract, failing excerpt, BLOCK output,
  repaired excerpt, PASS output, saved-next-step resume example;
- the planned exhibit can expand into implementation spec or broad product demo;
- the plan treats synthetic future BLOCK/PASS outputs as current product evidence;
- the plan does not say what review order follows artifact creation;
- the plan claims product acceptance, proposal acceptance, product capability, implementation
  readiness, production readiness, thesis progress, BGS correctness, Snapshot authorization, or
  monograph completion.

Questions to answer:

1. Does the plan follow the installed consumption verdict and stop before artifact creation?
2. Does it directly address `first_proof_described_but_not_demonstrated`?
3. Are all six exhibit components required?
4. Are review order, stop conditions, and non-claims clear?
5. Would this prevent another prose-only repair from substituting for the proof exhibit?

If rejected, give exact repairs.

If accepted, state scope narrowly:

```text
plan acceptance only
```
