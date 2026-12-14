# Hostile Claude Review Prompt: Installed Lesson Consumption Anti-Recursion Patch

You are Claude Code acting as a hostile reviewer of an AI-PostDoc controller patch.

Try to reject this patch before accepting it.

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
ai_postdoc_installed_lesson_consumption_anti_recursion_review
```

Inspect these files:

```text
memory.md
docs/plans/ai_postdoc_installed_lesson_consumption_anti_recursion_decision_plan_2026-06-03.json
docs/plans/ai_postdoc_installed_lesson_consumption_anti_recursion_patch_plan_2026-06-03.md
docs/AIpostdoc/decision_kernel/validation_records/installed_lesson_consumption_anti_recursion_2026-06-03.json
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
docs/AIpostdoc/templates/lesson_to_controller_installation_gate_template.md
docs/AIpostdoc/templates/installed_lesson_consumption_verdict_template.md
docs/AIpostdoc/reviews/lesson_to_controller_installation_gate_2026_06_02/close_record.md
```

Reject if any of these are true:

- the Decision Kernel validation is missing or failed;
- the anti-recursion patch is only in `memory.md` or only in the close record;
- an accepted Lesson-To-Controller Installation Gate can still name another installation decision
  as the immediate next frontier without new evidence;
- local mini-demo/proposal rewrite/implementation-spec work can run without an installed-gate
  consumption verdict;
- the consumption verdict authorizes execution rather than only the next Decision Kernel frontier;
- master program, micro workflow, review architecture, skill, template, memory, and live close
  record are not all patched;
- the patch overclaims product acceptance, proposal acceptance, product capability,
  implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot
  authorization, or monograph completion.

Questions to answer:

1. Can accepted installation still recurse to installation?
2. Can local artifact work run before a consumption verdict?
3. Does consumption authorize only a next Decision Kernel frontier?
4. Are the reusable controller surfaces and live close record patched?
5. Does the patch avoid overclaiming?

If rejected, give exact required repairs.

If accepted, state scope narrowly:

```text
controller state-transition evidence only
```

Do not certify product acceptance, proposal acceptance, product capability, implementation
readiness, production readiness, thesis progress, BGS correctness, Snapshot authorization, or
monograph completion.
