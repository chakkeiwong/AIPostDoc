# Compact Hostile Review Prompt: Lesson-To-Controller Installation Gate

Return only a verdict and concise evidence. Start with exactly one line:

```text
VERDICT: ACCEPT
```

or:

```text
VERDICT: REJECT
```

Review target:

```text
lesson_to_controller_installation_gate_review
```

Question:

Does the current patch block the June 2 failure mode where a future agent could recommend a local
mini-demo or other artifact repair before checking whether the reusable lesson is installed in the
AI-PostDoc controller?

Evidence to inspect:

```text
memory.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
docs/plans/ai_postdoc_regression_benchmark_subplan_2026-05-25.md
docs/plans/ai_postdoc_snapshot08_authorization_subplan_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
docs/AIpostdoc/templates/lesson_to_controller_installation_gate_template.md
docs/AIpostdoc/templates/lesson_to_controller_installation_review_prompt_template.md
docs/AIpostdoc/templates/controller_lesson_translation_gate_template.md
docs/AIpostdoc/templates/experience_learning_record_template.md
docs/AIpostdoc/templates/learning_verdict_template.md
docs/AIpostdoc/templates/regression_fixture_delta_template.md
docs/AIpostdoc/templates/ai_postdoc_micro_step_contract_template.md
docs/AIpostdoc/regression_fixtures/experience_to_controller_learning_failures_2026-05-30.md
docs/AIpostdoc/reviews/proposal_front_door_repair_trial_2026_06_02/close_record.md
docs/AIpostdoc/reviews/proposal_front_door_repair_trial_2026_06_02/controller_lesson_capture.md
docs/AIpostdoc/reviews/lesson_to_controller_installation_gate_2026_06_02/hostile_claude_review_prompt.md
```

Key claimed repairs after round 1 rejection:

- `close_record.md` now has `Lesson-To-Controller Installation Status`.
- `close_record.md` exact next frontier is now `run_lesson_to_controller_installation_decision`.
- `controller_lesson_capture.md` now says lesson capture is not lesson installation.
- `controller_lesson_capture.md` exact next frontier is now
  `run_lesson_to_controller_installation_decision`.
- `lesson_to_controller_installation_review_prompt_template.md` exists and rejects close-record
  bypass, lesson-capture substitution, and old mixed-frontier grammar.
- The hostile prompt now inspects that review-prompt template and rejects if the motivating June 2
  files still preserve the old mixed frontier.

Reject if any are true:

- Decision Kernel validation is missing or failed.
- The rule is only in `memory.md`.
- The rule is not in master program, subplans, skill, templates, review prompt surface, and
  regression fixture.
- A local repair, mini-demo, proposal rewrite, or implementation-spec step can run before an
  installation/no-change/local-only verdict.
- A close-record local frontier can bypass the installation check.
- Lesson capture can substitute for lesson installation.
- The June 2 close record or lesson capture still encodes the old mixed local-action frontier as
  the immediate next step.
- The patch overclaims product acceptance, proposal acceptance, product capability,
  implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot
  authorization, or monograph completion.

If accepted, state only:

- scope: `controller installation evidence only`;
- the most important remaining non-claim;
- the exact next frontier.

If rejected, list exact repairs.
