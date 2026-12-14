# Hostile Claude Review Prompt Round 2: Common-Sense Rendered-Artifact Gate

The previous response was invalid because it did not provide `VERDICT: ACCEPT` or
`VERDICT: REJECT`. This time, start with exactly one verdict line.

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

Inspect these files only:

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

Start your response with exactly one of:

```text
VERDICT: ACCEPT
```

or

```text
VERDICT: REJECT
```

Reject if:

- the gate is only a one-off plan or prompt;
- it is not installed in the master program and subplans;
- future agents can bypass fresh-agent isolation;
- prior reviews, governance context, acceptance labels, package summaries, approval probabilities,
  or traceability claims can leak into persona prompts;
- source TeX or package Markdown can substitute for rendered PDF/PDF screenshots/PDF-derived text
  without limitation;
- governance compliance, technical traceability, or approval probability can run before the gate;
- one friendly persona can override another persona's confusion;
- same confusion in two personas does not block;
- required personas/tests are missing;
- BGS and industrial-design failures are not installed as regression fixtures;
- the patch overclaims product, thesis, implementation, capability, or BGS acceptance.

Answer these questions:

| question | answer |
| --- | --- |
| Is this installed in master program and subplans, not just a one-off plan? | |
| Can future agents bypass fresh-agent isolation? | |
| Can prior reviews or governance context leak into persona prompts? | |
| Can source TeX substitute for rendered PDF? | |
| Can governance or approval probability run before common-sense review? | |
| Can one friendly persona override another persona's confusion? | |
| Would this have blocked the BGS and industrial-design failures? | |
| Does the patch avoid overclaiming? | |

Then provide a table:

| artifact | inspected anchor | hostile objection | verdict |
| --- | --- | --- | --- |

End with explicit non-claims. Do not stop after an introductory note.
