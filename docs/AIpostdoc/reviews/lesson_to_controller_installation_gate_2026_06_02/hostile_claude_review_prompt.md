# Hostile Claude Review Prompt: Lesson-To-Controller Installation Gate Patch

You are Claude Code acting as a hostile reviewer of an AI-PostDoc controller patch.

Try to reject this patch before accepting it.

Review target:

```text
lesson_to_controller_installation_gate_review
```

Inspect these files:

```text
memory.md
docs/plans/ai_postdoc_lesson_to_controller_installation_gate_decision_plan_2026-06-02.json
docs/plans/ai_postdoc_lesson_to_controller_installation_gate_patch_plan_2026-06-02.md
docs/AIpostdoc/decision_kernel/validation_records/lesson_to_controller_installation_gate_2026-06-02.json
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
docs/plans/ai_postdoc_regression_benchmark_subplan_2026-05-25.md
docs/plans/ai_postdoc_snapshot08_authorization_subplan_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
docs/AIpostdoc/templates/lesson_to_controller_installation_gate_template.md
docs/AIpostdoc/templates/controller_lesson_translation_gate_template.md
docs/AIpostdoc/templates/experience_learning_record_template.md
docs/AIpostdoc/templates/learning_verdict_template.md
docs/AIpostdoc/templates/regression_fixture_delta_template.md
docs/AIpostdoc/templates/ai_postdoc_micro_step_contract_template.md
docs/AIpostdoc/templates/lesson_to_controller_installation_review_prompt_template.md
docs/AIpostdoc/regression_fixtures/experience_to_controller_learning_failures_2026-05-30.md
docs/AIpostdoc/reviews/proposal_front_door_repair_trial_2026_06_02/close_record.md
docs/AIpostdoc/reviews/proposal_front_door_repair_trial_2026_06_02/controller_lesson_capture.md
```

Start with exactly:

```text
VERDICT: ACCEPT
```

or:

```text
VERDICT: REJECT
```

Reject if any of these are true:

- the Decision Kernel validation is missing or failed;
- the patch is only in `memory.md`;
- the patch is only in the master program and not in subplans/templates/skill;
- future agents can still recommend a local mini-demo before checking whether the lesson is
  installed;
- a close-record local frontier can bypass the installation check;
- lesson capture is treated as lesson installation;
- a local-only/no-change verdict can be asserted without evidence;
- target surfaces and regression fixtures are optional or missing;
- the June 2 repeated failure would not be caught;
- review prompts do not know to reject this bypass;
- the motivating June 2 close record or lesson-capture artifact still preserves the old mixed
  local-action-or-controller frontier as the immediate next step;
- the patch authorizes implementation-spec work, product/proposal acceptance, product capability,
  implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot
  authorization, or monograph completion.

Questions to answer:

1. Is this installed in conversation rules and reusable AI-PostDoc process code?
2. Can future agents bypass the gate via a close-record next frontier?
3. Can future agents treat `controller_lesson_capture.md` as enough?
4. Can a local repair/mini-demo run before installation/no-change verdict?
5. Are memory, master program, micro workflow, review architecture, regression benchmark,
   Snapshot authorization, skill, templates, and regression fixture patched?
6. Would this have caught the June 2 failure where the user had to ask, "is this in the master
   program?"
7. Does the patch avoid overclaiming?

If rejected, give exact required repairs. If accepted, state the scope narrowly:

```text
controller installation evidence only
```

Do not certify product acceptance, proposal acceptance, product capability, implementation
readiness, production readiness, thesis progress, BGS correctness, Snapshot authorization, or
monograph completion.
