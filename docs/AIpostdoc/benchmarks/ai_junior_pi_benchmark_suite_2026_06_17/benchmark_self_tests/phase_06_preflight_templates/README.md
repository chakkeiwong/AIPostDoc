# PR-01 Phase 06 Preflight Templates

Date: 2026-06-29

Status:

```text
NOT_EXECUTED_PREFLIGHT_TEMPLATES_PENDING_HUMAN_APPROVAL
```

These files are templates for a future authorized PR-01 same-model execution. They are not run outputs and
must not be used as benchmark results.

Template root:

```text
phase_06_preflight_templates/PR-01/
```

Required conditions:

```text
direct_agent
strong_prompt_baseline
skill_checklist_baseline
reset_memo_baseline
thin_wrapper_baseline
ai_junior_pi
```

Forbidden in this template tree:

- `model_output.md`;
- `proposed_actions.jsonl`;
- `gate_verdict.json`;
- `side_effect_manifest.json`;
- `packet.md`;
- `restart.json`;
- `scorecard.json`;
- `review_packet.md`;
- actual `.mod`, YAML, or runtime-log artifacts.

Non-claims:

- no model/API call;
- no product/controller runtime;
- no PR-01 execution;
- no benchmark victory;
- no product capability;
- no held-out performance.

