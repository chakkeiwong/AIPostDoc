# Hostile Claude Review Prompt: Common-Sense Rendered-Artifact Gate Controller Patch

You are reviewing a reusable AI-PostDoc controller patch. Try to reject it before accepting it.
Do not evaluate a current product PDF. Evaluate whether the common-sense rendered-artifact gate is
installed as reusable process code.

Review target:

```text
common_sense_rendered_artifact_gate_controller_patch_review
```

Accepted scope, if any:

```text
AI-PostDoc controller architecture patch only
```

Do not certify BGS correctness, product acceptance, thesis progress, implementation readiness,
production readiness, product capability, or monograph completion.

Inspect these files:

```text
docs/plans/ai_postdoc_common_sense_rendered_artifact_gate_decision_plan_2026-05-30.json
docs/plans/ai_postdoc_common_sense_rendered_artifact_gate_patch_2026-05-30.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_regression_benchmark_subplan_2026-05-25.md
docs/plans/ai_postdoc_snapshot08_authorization_subplan_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
docs/AIpostdoc/templates/common_sense_rendered_artifact_gate_template.md
docs/AIpostdoc/templates/common_sense_pdf_persona_prompt_template.md
docs/AIpostdoc/templates/persona_review_aggregation_template.md
docs/AIpostdoc/templates/fresh_agent_isolation_protocol_template.md
docs/AIpostdoc/regression_fixtures/common_sense_rendered_artifact_failures_2026-05-30.md
```

Reject the patch if any of these are true:

1. It is installed only as a one-off plan or prompt, not in the master program and subplans.
2. Future agents can bypass fresh-agent isolation.
3. Prior reviews, governance context, acceptance labels, package summaries, approval probabilities,
   or traceability claims can leak into persona prompts.
4. Source TeX or package Markdown can substitute for rendered PDF/PDF screenshots/PDF-derived text
   without limitation.
5. Governance compliance, technical traceability, or approval probability can run before the
   common-sense rendered-artifact gate.
6. One friendly persona can override another persona's confusion.
7. Same confusion in two personas does not block.
8. The builder persona is not required to identify the first build/test action for product/design
   artifacts.
9. The skeptical panel reviewer is not required to identify the approval decision and strongest
   objection for panel/proposal artifacts.
10. The BGS and industrial-design failures are not installed as regression fixtures.
11. The patch could imply product acceptance, thesis progress, implementation readiness, product
   capability, BGS correctness, or monograph completion.

Required questions:

1. Is this installed in the master program and subplans, not just a one-off plan?
2. Can future agents bypass fresh-agent isolation?
3. Can prior reviews or governance context leak into persona prompts?
4. Can source TeX substitute for rendered PDF?
5. Can governance or approval probability run before common-sense review?
6. Can one friendly persona override another persona's confusion?
7. Would this have blocked the BGS and industrial-design failures?
8. Does the patch avoid overclaiming?

Required output:

```text
VERDICT: ACCEPT
```

or

```text
VERDICT: REJECT
```

Then provide a table:

| artifact | inspected anchor | hostile objection | verdict |
| --- | --- | --- | --- |

End with explicit non-claims. Acceptance, if any, is controller-patch-only.
