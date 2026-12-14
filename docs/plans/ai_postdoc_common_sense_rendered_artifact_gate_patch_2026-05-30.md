# AI-PostDoc Common-Sense Rendered-Artifact Gate Patch

Date: 2026-05-30

Status: controller patch under review

Controlling Decision Kernel record:

```text
docs/plans/ai_postdoc_common_sense_rendered_artifact_gate_decision_plan_2026-05-30.json
```

## Objective

Install a reusable Common-Sense Rendered-Artifact Review Gate into the AI-PostDoc controller stack.
The gate is intended for future BGS, product-design, thesis-synthesis, paper-reconstruction, and
serious research/document tasks. It is not a one-off review of the current document.

Core rule:

```text
A document is not reader-facing if it requires governance history to understand why it exists.
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the controller force isolated fresh-persona common-sense review of the rendered artifact before governance, traceability, approval probability, or acceptance claims? |
| baseline/comparator | Current controller has fresh-reader review order and rendered-PDF recovery lessons, but no reusable multi-persona fresh-agent gate across master program, subplans, templates, and skill spec. |
| primary pass criterion | The master program and subplans make the gate mandatory after Phase 0.5 and rendered artifact production, before stronger reviews or claims; templates and fixtures exist. |
| veto diagnostics | Veto if future agents can show prior reviews/governance to personas, use source TeX instead of rendered artifacts, run approval probability first, let one persona override another confusion, or omit BGS/industrial-design fixtures. |
| explanatory diagnostics | Wording, persona names, or template layout comments are explanatory unless they expose a bypass. |
| non-conclusions | No BGS correctness, product acceptance, thesis progress, implementation readiness, production readiness, product capability, or monograph completion. |
| preserved artifact | Decision Kernel JSON, patch plan, patched controller files, templates, regression fixture, review prompt, and Claude review result or review-pending note. |

## Skeptical Plan Audit

| risk | audit verdict | control |
| --- | --- | --- |
| wrong baseline | PASS | baseline is the current Phase -1/0/0.5 master program and rendered-PDF recovery plan |
| proxy metric as promotion | PASS | persona comments can block; they cannot certify stronger product/thesis claims |
| missing stop condition | PASS | stop after validation, patches, templates, fixture, review prompt, Claude review, and next frontier |
| unfair comparison | PASS | old BGS and industrial-design PDFs are negative controls, not approval targets |
| hidden assumption | PASS with control | gate requires a rendered artifact; if absent, it cannot pass |
| stale context | PASS | uses the 2026-05-30 controller state |
| artifacts would not answer question | PASS | patch touches master program, subplans, templates, skill spec, and fixture record |

The plan survives audit because it changes the reusable process code rather than producing a single
review comment.

## Patch Scope

Patch these controller surfaces:

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_regression_benchmark_subplan_2026-05-25.md
docs/plans/ai_postdoc_snapshot08_authorization_subplan_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
```

Create reusable templates:

```text
docs/AIpostdoc/templates/common_sense_rendered_artifact_gate_template.md
docs/AIpostdoc/templates/common_sense_pdf_persona_prompt_template.md
docs/AIpostdoc/templates/persona_review_aggregation_template.md
docs/AIpostdoc/templates/fresh_agent_isolation_protocol_template.md
```

Create regression fixture record:

```text
docs/AIpostdoc/regression_fixtures/common_sense_rendered_artifact_failures_2026-05-30.md
```

## Review Budget

Maximum Claude review rounds: 4. Rounds 3-4 are allowed only for infrastructure-style invalid
responses: no-verdict, refusal to inspect specified artifacts, or Claude file-read/tool failure
rather than a content-grounded accept/reject verdict. Round 4 must embed the relevant installed
excerpts directly in the prompt.

Review target:

```text
common_sense_rendered_artifact_gate_controller_patch_review
```

Stop conditions:

- `ACCEPT` under controller-patch-only scope;
- `REJECT` after round 2 with no safe same-turn repair;
- review infrastructure unavailable after retry, recorded as `review_pending`.

## Non-Claims

This patch is reusable AI-PostDoc controller architecture repair only. It does not claim:

- BGS correctness;
- product acceptance;
- thesis progress;
- implementation readiness;
- production readiness;
- AI-PostDoc product capability;
- monograph completion.
