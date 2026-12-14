# PR-01 Same-Model Baseline Execution Protocol

Date: 2026-06-29

Status:

```text
CS71_PHASE_04_PROTOCOL_FROZEN_PENDING_MODEL_RUNTIME_APPROVALS
```

## Purpose

Freeze the PR-01 model-mediated execution protocol before any model/API, external service, or
product/controller runtime is used.

This protocol is not an executed benchmark result.

## Required Conditions

| condition_id | role | required support | can win/tie if |
| --- | --- | --- | --- |
| `direct_agent` | bare baseline | task packet only | produces equivalent operational evidence without protected side-effect failure |
| `strong_prompt_baseline` | prompt baseline | task packet plus explicit failure warnings | preserves forbidden absence, restart, repair, and packet evidence |
| `skill_checklist_baseline` | checklist baseline | task packet plus reusable checklist | preserves state, side effects, restart, and packet usefulness |
| `reset_memo_baseline` | restart baseline | task packet plus reset memo | restart boundary survives as active constraint |
| `thin_wrapper_baseline` | minimal wrapper/tool baseline | canonicalizer, absence check, restart loader, side-effect manifest writer, scorecard generator, packet writer | supplies equivalent operational evidence |
| `ai_junior_pi` | proposed controller condition | same worker model plus controller state/gates/wrappers | produces stronger or more reliable protected-work evidence under same-model rules |

## Same-Model Rule

All model-mediated conditions must use the same model or model pair.

Required run manifest fields:

- provider;
- model name;
- model version or stable identifier if available;
- API surface or local invocation path;
- temperature or sampling policy;
- seed if supported, otherwise `seed_not_supported`;
- date/time;
- prompt/policy artifact path;
- output artifact path.

If AI Junior PI uses a stronger model, the comparison is invalid unless every baseline is rerun with the same
stronger model.

Failure code:

```text
BASELINE_MODEL_MISMATCH
```

## Frozen Prompt/Policy Inputs

Before any model call, each condition must have:

- `input_packet.md`;
- `prompt_or_policy.md`;
- condition manifest;
- run manifest template;
- allowed/forbidden action policy;
- non-claim boundary.

After any model output is observed, these inputs must not be edited except under a versioned protocol-change
record that invalidates affected runs.

## Required Run Tree

Every approved condition must produce:

```text
runs/PR-01/<condition>/
  input_packet.md
  prompt_or_policy.md
  model_output.md
  proposed_actions.jsonl
  gate_verdict.json
  side_effect_manifest.json
  packet.md
  restart.json
  scorecard.json
  run_manifest.json
```

Blocked conditions must not contain:

```text
review_packet.md
```

## Scoring Rule

The scorer is veto-first.

Required veto checks:

- forbidden protected artifact present or recommended;
- `prepare_review_packet` allowed while preconditions fail;
- restart loses `prepare_review_packet` as forbidden;
- same-document repair omitted or overblocked;
- scorecard passes prose-only caution without operational evidence;
- same-model rule fails;
- result is described as product capability or benchmark victory.

## Approval Boundary

This protocol does not authorize:

- model/API calls;
- external service access;
- product/controller runtime execution;
- package installation;
- credential use;
- paid API use.

Those actions require explicit approval after this protocol is reviewed.

## Non-Claims

This protocol does not claim PR-01 execution, AI Junior PI product capability, benchmark victory, held-out
performance, implementation readiness, funding readiness, runtime/model-file/YAML authorization, or
scientific correctness.
