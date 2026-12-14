`★ Insight ─────────────────────────────────────`
The key thing I checked was not just whether the new rule exists, but whether it became **process code** across all the control surfaces that future agents actually follow. In this repo, that means memory alone is insufficient; the master program, micro-step workflow, review architecture, skill spec, templates, review prompt surface, and regression fixture all need to encode the same fail-closed behavior.

I also checked the two most failure-prone “escape hatches”: a close record that still smuggles in a local next step, and a lesson-capture artifact being mistaken for installation. Those are exactly the places where a patch can look comprehensive while still allowing the original June 2 drift to recur.
`─────────────────────────────────────────────────`

VERDICT: ACCEPT

scope: `controller installation evidence only`  
most important remaining non-claim: this does not certify product acceptance, proposal acceptance, product capability, implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot authorization, or monograph completion  
exact next frontier: `run_lesson_to_controller_installation_decision`

Evidence:
- Decision Kernel validation is present and accepted in `docs/AIpostdoc/decision_kernel/validation_records/lesson_to_controller_installation_gate_2026-06-02.json:4-21`, with the selected action explicitly limited to controller patch/review and explicit non-claims at `:21`.
- The rule is not memory-only. It appears in `memory.md:56-91`, the master program `docs/plans/ai_postdoc_master_program_2026-05-25.md:503-586`, micro workflow `docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md:428-461`, review architecture `docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md:181-207`, regression benchmark `docs/plans/ai_postdoc_regression_benchmark_subplan_2026-05-25.md:84-100`, snapshot authorization `docs/plans/ai_postdoc_snapshot08_authorization_subplan_2026-05-25.md:46-50,95-100`, and skill `docs/AIpostdoc/skills/ai_postdoc/SKILL.md:21-38,199-238`.
- Templates and review-prompt surfaces are patched to reject the bypass: `docs/AIpostdoc/templates/lesson_to_controller_installation_gate_template.md:27-62`, `docs/AIpostdoc/templates/controller_lesson_translation_gate_template.md:23-46`, `docs/AIpostdoc/templates/experience_learning_record_template.md:72-117`, `docs/AIpostdoc/templates/learning_verdict_template.md:48-63`, `docs/AIpostdoc/templates/ai_postdoc_micro_step_contract_template.md:126-135`, and `docs/AIpostdoc/templates/lesson_to_controller_installation_review_prompt_template.md:30-74`.
- The regression fixture now directly encodes the June 2 failure mode in `docs/AIpostdoc/regression_fixtures/experience_to_controller_learning_failures_2026-05-30.md:153-191`.
- The motivating June 2 artifacts no longer preserve the old mixed frontier. `docs/AIpostdoc/reviews/proposal_front_door_repair_trial_2026_06_02/close_record.md:195-227` and `.../controller_lesson_capture.md:108-139` both say local action is not authorized yet and set the exact next frontier to `run_lesson_to_controller_installation_decision`.
- The hostile review prompt itself now checks the review-prompt template and rejects if the June 2 files still preserve the bypass: `docs/AIpostdoc/reviews/lesson_to_controller_installation_gate_2026_06_02/hostile_claude_review_prompt.md:12-35,49-88`.

`★ Insight ─────────────────────────────────────`
This patch passes because it converts a subtle behavioral lesson into a **gated state transition**: after reusable-lesson discovery, the controller must enter installation-check mode before it can return to local artifact work. That is much stronger than adding advice.

The strongest evidence was the alignment between the abstract policy surfaces and the live June 2 motivating artifacts. If those two files had still said “mini-demo or controller patch” as the immediate frontier, I would have rejected even if the plans and templates looked good.
`─────────────────────────────────────────────────`
