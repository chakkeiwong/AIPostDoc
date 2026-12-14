`★ Insight ─────────────────────────────────────`
I checked the patch the way a hostile reviewer should: not just whether the rule exists, but whether it is installed across the reusable controller surfaces that future agents will actually consult. The key failure mode here is “lesson captured, then bypassed by a tempting local next frontier,” so the decisive evidence is whether close-record/frontier execution is now subordinated to an installation gate, not whether `memory.md` says the right thing.
`─────────────────────────────────────────────────`

VERDICT: REJECT

1. Is this installed in conversation rules and reusable AI-PostDoc process code?  
Partially, but not cleanly enough to accept. The rule is present in `memory.md:56`, `docs/plans/ai_postdoc_master_program_2026-05-25.md:503`, `docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md:428`, `docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md:181`, `docs/plans/ai_postdoc_regression_benchmark_subplan_2026-05-25.md:84`, `docs/plans/ai_postdoc_snapshot08_authorization_subplan_2026-05-25.md:46`, `docs/AIpostdoc/skills/ai_postdoc/SKILL.md:21`, and the templates.  
But the required review surface is not fully patched: the hostile prompt says review prompts must know to reject the bypass, yet I do not see a patched review prompt artifact among the inspected files, only generic review-architecture prose and templates.

2. Can future agents bypass the gate via a close-record next frontier?  
Yes, still plausibly. The bad frontier remains live in `docs/AIpostdoc/reviews/proposal_front_door_repair_trial_2026_06_02/close_record.md:193`, where the “Exact Next Frontier” is still `create_decision_plan_for_artifact_level_mini_demo_or_controller_patch`. That is better than direct mini-demo execution, but it still frames the next frontier as a local-artifact-or-controller decision rather than first forcing the installation check outcome itself as the sole immediate frontier.  
A future agent could still read that close record and continue along the local mini-demo branch unless every consuming review/prompt is fail-closed on this exact ambiguity.

3. Can future agents treat `controller_lesson_capture.md` as enough?  
Yes, still too easily. `docs/AIpostdoc/reviews/proposal_front_door_repair_trial_2026_06_02/controller_lesson_capture.md:106` still ends with “Suggested Next Frontier” equal to `create_decision_plan_for_artifact_level_mini_demo_or_controller_patch`, which treats lesson capture as a sufficient bridge to local-action planning. That is exactly the confusion the patch is supposed to kill.  
The new gate says capture is not installation, but this live motivating artifact still presents the pre-patch logic.

4. Can a local repair/mini-demo run before installation/no-change verdict?  
The patched rules say no, but the motivating live artifacts still point toward that path. Since the review target is installation evidence, I have to judge whether the package closes the real bypass, not whether the abstract rules are correct. Right now the live June 2 close/capture artifacts still encode the tempting branch instead of a hard “installation decision first” frontier.

5. Are memory, master program, micro workflow, review architecture, regression benchmark, Snapshot authorization, skill, templates, and regression fixture patched?  
Mostly yes. I found the rule in:
- `memory.md:56`
- `docs/plans/ai_postdoc_master_program_2026-05-25.md:503`
- `docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md:428`
- `docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md:181`
- `docs/plans/ai_postdoc_regression_benchmark_subplan_2026-05-25.md:84`
- `docs/plans/ai_postdoc_snapshot08_authorization_subplan_2026-05-25.md:46`
- `docs/AIpostdoc/skills/ai_postdoc/SKILL.md:21`
- `docs/AIpostdoc/templates/lesson_to_controller_installation_gate_template.md:1`
- `docs/AIpostdoc/templates/controller_lesson_translation_gate_template.md:13`
- `docs/AIpostdoc/templates/experience_learning_record_template.md:72`
- `docs/AIpostdoc/templates/learning_verdict_template.md:46`
- `docs/AIpostdoc/templates/regression_fixture_delta_template.md:33`
- `docs/AIpostdoc/templates/ai_postdoc_micro_step_contract_template.md:126`
- `docs/AIpostdoc/regression_fixtures/experience_to_controller_learning_failures_2026-05-30.md:153`

But the live review-consumer artifacts are not fully repaired, and no dedicated patched review prompt file is shown among the inspected set.

6. Would this have caught the June 2 failure where the user had to ask, "is this in the master program?"  
Not reliably yet. The regression fixture names that exact failure at `docs/AIpostdoc/regression_fixtures/experience_to_controller_learning_failures_2026-05-30.md:153`, and the master/skill/templates repeat the rule. But the actual motivating June 2 artifacts still preserve the bypass shape. A real future agent consulting `close_record.md` or `controller_lesson_capture.md` could still choose the mini-demo/controller branch before explicitly producing an installation verdict artifact.

7. Does the patch avoid overclaiming?  
Yes. The non-claims are consistently narrow in `memory.md:4`, the decision validation record `docs/AIpostdoc/decision_kernel/validation_records/lesson_to_controller_installation_gate_2026-06-02.json:21`, the patch plan `docs/plans/ai_postdoc_lesson_to_controller_installation_gate_patch_plan_2026-06-02.md:35`, and the templates. Overclaiming is not the failure here.

Exact required repairs:

1. Patch the motivating live artifacts so they no longer preserve the bypass:
   - `docs/AIpostdoc/reviews/proposal_front_door_repair_trial_2026_06_02/close_record.md:193`
   - `docs/AIpostdoc/reviews/proposal_front_door_repair_trial_2026_06_02/controller_lesson_capture.md:106`  
   Replace the current next frontier with a hard gate-first frontier such as:
   - `run_lesson_to_controller_installation_decision`
   - or equivalent wording that makes local mini-demo/proposal repair non-executable until installation/no-change verdict exists.

2. Add explicit installation-status rows or pointers in those same live artifacts:
   - reusable vs local-only classification
   - installation status
   - target surfaces checked
   - whether local action is authorized after the check

3. Patch a review prompt surface, not just review-architecture prose. The hostile prompt explicitly requires that review prompts know to reject this bypass. A template or concrete prompt artifact should include the exact rejection conditions:
   - close-record frontier cannot bypass installation check
   - lesson capture is not lesson installation
   - local-only/no-change verdict requires evidence

4. Strengthen the gate language so the immediate next frontier after such a failure is not “mini-demo or controller patch decision,” but specifically “installation decision / installation verdict” first. Right now the patch still tolerates a mixed frontier in the motivating artifacts.

5. If this patch is meant to certify installation, the review package should also show one repaired live motivating artifact consuming the new rule, not only abstract controller-surface edits.

`★ Insight ─────────────────────────────────────`
The reason I reject is subtle but important: the repo-level policy is mostly patched, but the motivating June 2 artifacts still encode the old action grammar. In controller work, that matters because future agents often follow the most concrete nearby artifact, so one unpatched live frontier can override many abstract rules.
`─────────────────────────────────────────────────`

I found broad controller-surface installation, but not a fail-closed repair of the live bypass path. Next step is to patch the June 2 close/capture artifacts and at least one review-prompt surface so the installed rule is consumed, not just declared.
