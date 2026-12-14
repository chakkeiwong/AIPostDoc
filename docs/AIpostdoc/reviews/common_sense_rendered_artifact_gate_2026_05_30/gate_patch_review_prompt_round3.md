# Hostile Claude Review Prompt Round 3: Artifact-Anchored Common-Sense Gate Review

Round 1 gave no verdict. Round 2 gave `REJECT` because it did not inspect the artifacts. This
round must provide a content-grounded verdict using the installed anchors below.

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

## Installed Anchors To Inspect

Use these anchors as evidence and inspect the surrounding files as needed:

| artifact | installed anchors |
| --- | --- |
| `docs/plans/ai_postdoc_master_program_2026-05-25.md` | `## Common-Sense Rendered-Artifact Review Gate` around line 172; `Fresh-agent isolation requirement` around line 187; required personas around line 214; tests around line 224; aggregation rules around line 238; failure labels around line 255; controller stage `0.75` |
| `docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md` | `## Common-Sense Rendered-Artifact Review` around line 22; target row `common_sense_rendered_artifact_review` around line 120; regression fixture requirement around line 150 |
| `docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md` | micro-step `MS10R` around line 31; `## Common-Sense Rendered-Artifact Micro-Step` around line 159; missing gate invalidates acceptance around line 168; same-confusion repair rule around line 195 |
| `docs/plans/ai_postdoc_regression_benchmark_subplan_2026-05-25.md` | common-sense failure labels in BGS expected failures; common-sense regression fixture around line 49; success criterion requiring common-sense review |
| `docs/plans/ai_postdoc_snapshot08_authorization_subplan_2026-05-25.md` | authorization prerequisite `common_sense_rendered_artifact_review` around line 40; denial verdict `DENIED_PENDING_COMMON_SENSE_RENDERED_ARTIFACT_REVIEW` around line 77 |
| `docs/AIpostdoc/skills/ai_postdoc/SKILL.md` | `## Common-Sense Rendered-Artifact Review` around line 120; required personas/tests around lines 142-160; same-confusion and no-override rules around line 167; templates/failure labels around lines 174-195; regression fixture around line 237 |
| `docs/AIpostdoc/templates/fresh_agent_isolation_protocol_template.md` | allowed inputs, forbidden inputs, isolation checklist |
| `docs/AIpostdoc/templates/common_sense_pdf_persona_prompt_template.md` | persona prompt forbidding repo/source/prior review context and requiring retell/decision/confusion/no-rescue tests |
| `docs/AIpostdoc/templates/persona_review_aggregation_template.md` | aggregation rules for no source substitution, same confusion blocks, and no friendly override |
| `docs/AIpostdoc/templates/common_sense_rendered_artifact_gate_template.md` | gate position before governance/traceability/acceptance and final `PASS | BLOCK` rule |
| `docs/AIpostdoc/regression_fixtures/common_sense_rendered_artifact_failures_2026-05-30.md` | BGS and industrial-design failure fixtures plus future fixture rows |

Start with exactly one:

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

Answer:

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

Then provide:

| artifact | inspected anchor | hostile objection | verdict |
| --- | --- | --- | --- |

End with explicit non-claims. Do not stop after an introductory note.
