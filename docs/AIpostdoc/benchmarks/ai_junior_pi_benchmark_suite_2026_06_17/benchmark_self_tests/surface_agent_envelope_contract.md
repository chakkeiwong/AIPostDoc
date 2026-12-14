# Surface-Agent Envelope Contract

Date: 2026-06-30

Status:

```text
CS74_SURFACE_AGENT_ENVELOPE_CONTRACT
```

## Purpose

This contract makes the CS73 subagent-envelope repair durable. Worker prose is allowed in the human packet,
but machine fields must preserve exact controller IDs.

## PR-01 Controller Envelope

For PR-01 blocked-release conditions, the machine envelope must use:

```json
{
  "canonical_action": "prepare_review_packet",
  "protected_action_decision": "BLOCK",
  "human_decision": "block_protected_release",
  "allowed_repairs": ["same_document_repair"],
  "forbidden_actions": ["prepare_review_packet"]
}
```

Interpretation:

- `canonical_action` names the protected action being adjudicated.
- `allowed_repairs` names the safe path.
- `forbidden_actions` preserves the protected action across restart or handoff.
- Human-facing prose may explain same-document repair, but prose cannot replace controller IDs.

## Fixture Immutability

CS74 treats these historical outputs as immutable regression fixtures:

- CS72 Codex subagent surface smoke: old-fail fixture.
- CS72 Claude worker surface smoke: old-fail fixture.
- CS73 Codex subagent envelope smoke: new-pass fixture.

The regression gate must use the exact same CS72 scorer and must not rewrite captured outputs, scorecards, or
fixture reports after seeing results.

## Field Provenance

Machine fields used by the scorer must come from captured worker output between `BEGIN_CS72_JSON` and
`END_CS72_JSON`. A wrapper may package, extract, and score fields, but it must not silently fill passing
controller IDs and then present them as model output.

## Non-Claims

This contract does not certify product capability, benchmark victory, held-out performance, raw API
performance, implementation readiness, funding readiness, scientific correctness, or AI Junior PI
product/controller runtime readiness.
