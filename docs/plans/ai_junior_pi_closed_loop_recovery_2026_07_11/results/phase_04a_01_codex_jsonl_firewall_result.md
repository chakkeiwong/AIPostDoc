# Phase 4A-1 Result: Codex JSONL Exact-Schema And Lifecycle Firewall

Date: 2026-07-11

Status: `ACCEPTED_LOCAL_JSONL_FIREWALL_NOT_PHASE4A_ACCEPTANCE`

## Outcome

The parser no longer infers a safe tool-free stream from coarse event and item
types. It accepts only the pinned model-free four-stage success grammar, uses
exact recursive schemas, rejects duplicate decoded JSON member names, requires
unique completed-item IDs, and treats the single completed agent message as
the only final payload.

## Red-Green Evidence

| Evidence | Before repair | After repair |
| --- | --- | --- |
| fixture SHA-256 | `77b754f6...` | same exact bytes |
| module SHA-256 | `bf24e82a...` | `cb0e0b43...` |
| parser result | `accepted=true` | rejected |
| tool counter | `0` despite nested commands | no audit emitted |
| fail-closed code | none | `codex_event_3_item_fields_mismatch` |

The immutable fixture contains direct and nested `command`/`tool_call`
material inside a nominal reasoning item. It is preserved alongside exact
pre-repair and post-repair records.

## Implemented Invariants

- exact `thread.started -> turn.started -> completed items -> turn.completed -> EOF`;
- exact schemas at event, item, and usage levels;
- zero or more atomic completed reasoning items, followed by exactly one
  completed agent message;
- unique nonempty bounded item IDs;
- nonnegative, non-Boolean exact usage counters;
- recursive duplicate decoded member-name rejection before mapping
  materialization;
- all unobserved update/start/error/trailing shapes fail closed.

## Checks

| Check | Result |
| --- | --- |
| same-byte exploit replay | PASS, rejected |
| JSONL-focused parser tests | `20 passed` after focused repairs |
| complete Phase 4 test file | `77 passed in 3.11s` |
| Python compilation | PASS |
| `git diff --check` | PASS |
| provider/model contacted | false |
| authorization/attempt/capture/current-core created | false |

## Review Trail

- Claude gate: rejected before disclosure by external-workspace-data policy;
  no Claude review occurred.
- Fresh read-only Codex fallback Round 1: `REVISE` for underspecified grammar,
  evidence, matrix, provenance, and hash binding.
- Round 2: `REVISE` for duplicate-member last-key-wins bypass.
- Round 3 plan verdict: `AGREE` against subplan SHA-256 `a3463b68...`.
- Final implementation rereview: no material finding; `VERDICT: AGREE`.

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| JSONL firewall accepted locally | PASS | reproduced exploit closed; rereview agreed | future CLI event drift | repair and review P4A-2 plan | SSE, transport, G2, product evidence |

## Non-Claims

This result does not establish provider-SSE correctness, transport
confidentiality, G2, worker reliability, product readiness, or authorization.
