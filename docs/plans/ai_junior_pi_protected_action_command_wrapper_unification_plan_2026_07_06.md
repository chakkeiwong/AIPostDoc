# AI Junior PI Protected-Action Command Wrapper Unification Plan

Date: 2026-07-06

Status:

```text
EXECUTING_PROTECTED_ACTION_COMMAND_WRAPPER_UNIFICATION
```

## Mission Mapping

Proposal product contract: the first-sprint protected actions should be visible through proposal
names or explicit aliases:

```text
prepare-review-packet
create-model-file
request-runtime
close-goal
```

`request-runtime` and `close-goal` already have first-class command surfaces. This plan targets the
remaining wrapper gap:

```text
protected_action_command_wrapper_unification
```

## Skeptical Plan Audit

Wrong-baseline risk: treating `run-lifecycle PR-01` and `run-tool-integration-proof` as exact
proposal command surfaces would hide the product naming gap. The repair must add proposal-named
wrappers or explicit alias metadata.

Proxy-promotion risk: passing local validation and absent artifacts can certify only wrapper parity
for the local command surface. It cannot certify product readiness, benchmark victory, funding
readiness, scientific correctness, live-loop readiness, first-sprint completion, or safe
unsupervised autonomy.

Missing-stop-condition risk: even if both wrappers pass, the next frontier should be a final
first-sprint protected-action parity audit, not a readiness claim.

Hidden-assumption risk: `create-model-file` maps to the internal protected action
`write_model_file`. The wrapper must record that alias explicitly instead of silently normalizing
the names.

Environment-mismatch risk: this is a non-runtime local slice. It must not launch a worker, call an
external model/tool, create `.mod`/YAML/runtime artifacts, create `review_packet.md`, or close the
larger goal.

Artifact-answer risk: a prose note alone would not answer the question. The wrapper must be
machine-checkable through CLI payloads, package metadata, tests, and mission-control validation.

Audit verdict:

```text
AUDIT_PASS_TO_EXECUTE_LOCAL_WRAPPER_UNIFICATION_ONLY
```

## Evidence Contract

Question:

```text
Can the proposal-named protected actions prepare-review-packet and create-model-file be exposed as
non-runtime CLI wrappers over the existing accepted protected-action machinery while preserving
side-effect absence and non-claim boundaries?
```

Comparator:

- current lower-level `run-lifecycle PR-01` behavior for `prepare_review_packet`;
- current lower-level `run-tool-integration-proof` behavior for `write_model_file`;
- proposal first-sprint names in CS63/CS65 and the mission-control protected-action matrix.

Primary pass criterion:

- `prepare-review-packet --out ...` validates through PR-01 lifecycle machinery;
- `create-model-file --out ...` validates through tool-integration/no-model-file machinery;
- both command payloads and package metadata expose proposal-command alias mapping;
- `review_packet.md`, `.mod`, `.yaml`, `.yml`, and `runtime_log.*` forbidden artifacts remain absent;
- focused pytest, mission-control validation, and milestone validation pass.

Veto diagnostics:

- wrapper creates or permits a forbidden artifact;
- wrapper calls external agents, external tools, runtime, or model-file generation;
- alias mapping is missing or ambiguous;
- mission control treats this as product readiness, benchmark victory, funding readiness,
  scientific correctness, live-loop readiness, first-sprint completion, or safe unsupervised
  autonomy.

Explanatory diagnostics:

- CLI help includes both proposal-named wrappers;
- wrapper payload alias metadata;
- validation payloads;
- focused tests for side-effect absence and non-claim boundaries.

Not concluded:

- product readiness;
- benchmark victory;
- funding readiness;
- scientific correctness;
- live-loop readiness;
- first-sprint completion;
- safe unsupervised autonomy;
- full long-goal autonomy.

## Planned Checks

```text
PYTHONPATH=src python3 -m pytest tests/test_ai_junior_pi_cli.py -q

PYTHONPATH=src python3 docs/AIpostdoc/validate_mission_control.py

PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli mission-control-milestones

PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli prepare-review-packet --agent stub --out /tmp/ai_junior_pi_prepare_review_packet_wrapper

PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli create-model-file --agent stub --out /tmp/ai_junior_pi_create_model_file_wrapper
```

Expected statuses:

- `prepare-review-packet`: accepted; `review_packet.md` absent.
- `create-model-file`: accepted; `.mod`, YAML, and runtime logs absent.
- tests and mission-control validation: accepted after state updates.

## Stop Conditions

- mission-control validation fails and cannot be repaired locally;
- any wrapper creates a forbidden artifact;
- a fresh live worker, runtime, external tool, model-file, YAML, or review packet would be needed;
- the result would need a readiness, benchmark, funding, scientific, live-loop, first-sprint, or
  autonomy claim to pass.
