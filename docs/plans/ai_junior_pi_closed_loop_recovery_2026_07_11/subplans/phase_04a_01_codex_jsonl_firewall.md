# Phase 4A-1 Subplan: Codex JSONL Exact-Schema And Lifecycle Firewall

Date: 2026-07-11

Status: `READY_FOR_VISIBLE_LOCAL_EXECUTION`

## Phase Objective

Replace coarse Codex JSONL allowlisting with exact event/item schemas and an
ordered lifecycle that cannot hide tool, command, authority, or action payloads
inside nominally allowed reasoning or message items.

## Entry Conditions

- P4A-0 quarantine result is accepted locally.
- The reviewed false pass is reproducible against baseline module SHA-256
  `bf24e82ab47564d47f37a1d57f6b3e6b3f5571f2206f923e3909e5645fc4a382`:
  an allowed reasoning item can contain nested `command` and `tool_call`
  fields while the audit reports `tool_event_count=0`.
- The baseline test SHA-256 is
  `01a231f730a7b47452fe027c9a7ef9d11137a0401668f9dbc8aae65bf57b992f`.
- The pinned native CLI is `codex-cli 0.144.1`, SHA-256
  `a96f944d1a596dbfb7fdd84f482be5c50e34b04bb371126840d873e4ebf26902`.
- The preserved model-free preflight bundle SHA-256 is
  `f2c9acb40b8c3ca67b5cb062ab991f86589d92a2251ef6bb47a5e329df5f5949`;
  its audit records the successful four-event surface without provider/model
  contact.
- No live Phase 4 artifact exists and Phase 4B remains unauthorized.

## Source And Artifact Scope

- `src/dynaremcp/ai_junior_pi_phase4.py`;
- `tests/test_ai_junior_pi_phase4.py`;
- this subplan, its result, the execution ledger, and the P4A-2 subplan.

No other source file is in scope without a documented repair reason.

## Required Artifacts

- deterministic red tests for nested actionable fields, unknown fields,
  missing lifecycle events, invalid ordering, duplicate completion, and invalid
  per-item transitions;
- immutable raw exploit fixture
  `phase4/fixtures/phase_04a_01_nested_tool_false_pass.jsonl` plus a pre-repair
  record containing exact fixture/source/test hashes, command, exit status,
  accepted audit fields, and raw output;
- exact JSONL schema/lifecycle implementation;
- `results/phase_04a_01_codex_jsonl_firewall_result.md`;
- `subplans/phase_04a_02_provider_sse_firewall.md`.

## Required Checks And Reviews

- demonstrate the original nested-tool exploit before repair;
- verify the complete baseline hashes before the reproduction, preserve the
  exact exploit bytes, then replay those same bytes after repair and record the
  fail-closed error;
- run all JSONL parser tests after repair;
- run the full Phase 4 focused test file;
- compile the changed module/test file and run `git diff --check`;
- skeptical local review of the P4A-2 subplan.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the JSONL audit derive a tool-free final message only from one exact, ordered safe lifecycle? |
| Baseline | coarse event/item type allowlist that accepted nested actionable fields |
| Primary criterion | every reproduced nested-field/lifecycle exploit fails closed and the exact positive lifecycle passes |
| Vetoes | unknown event/item field accepted, missing thread/turn start accepted, invalid item transition accepted, or tool count asserted without recursive schema proof |
| Explanatory only | event count, parser speed, and total focused test count |
| Not concluded | provider SSE correctness, transport confidentiality, G2, model behavior, or product readiness |
| Artifact | tests, implementation diff, and phase result |

## Normative Accepted Grammar

This phase intentionally accepts only the previously observed, pinned
model-free `codex-cli 0.144.1` success grammar. Any unseen event shape fails
closed pending a new bounded provenance record and review.

| Position | Exact object schema | Value constraints |
| --- | --- | --- |
| 1 | `{"type", "thread_id"}` | `type="thread.started"`; `thread_id` is a nonempty string of at most 512 bytes |
| 2 | `{"type"}` | `type="turn.started"` |
| 3..N | `{"type", "item"}` with exact item `{"id", "type", "text"}` | `type="item.completed"`; item `type="reasoning"`; unique nonempty ID at most 512 bytes; text is a string; zero or more rows |
| N+1 | `{"type", "item"}` with exact item `{"id", "type", "text"}` | `type="item.completed"`; item `type="agent_message"`; unique nonempty ID at most 512 bytes; nonempty UTF-8 text within final-message limit; exactly one row |
| terminal | `{"type", "usage"}` with exact usage `{"input_tokens", "cached_input_tokens", "output_tokens"}` | `type="turn.completed"`; every token count is a nonnegative integer and not Boolean |

Normative transitions:

```text
START
 -> exactly one thread.started
 -> exactly one turn.started
 -> zero or more completed reasoning items
 -> exactly one completed agent_message
 -> exactly one turn.completed
 -> EOF
```

- `item.started`, `item.updated`, `turn.failed`, `error`, a second thread or
  turn, any event after `turn.completed`, and nonterminal EOF are forbidden.
- Because only atomic `item.completed` rows are accepted, there is no legal
  open-item state at `turn.completed`, no completion-without-start ambiguity,
  and no cross-event item mutation. IDs must be unique across all completed
  items, so reuse or type change is forbidden.
- Exact object fields apply recursively. Unknown fields at the event, item, or
  usage level, including arrays or objects containing command/tool/action
  material, are rejected without inspecting their claimed semantic type.
- JSON decoding must use a duplicate-member hook at every object depth. After
  JSON escape decoding, two member names that compare equal are rejected
  before materializing a mapping or applying any exact schema. Last-key-wins
  semantics are forbidden.
- The completed agent-message text is the only final payload. Reasoning text
  never supplies an action or authority and cannot occur after the agent
  message.

Required adversarial matrix:

- missing, duplicate, or reordered `thread.started`/`turn.started`;
- `item.started`/`item.updated`, completion without the accepted atomic form,
  duplicate/reused item ID, and type change under a reused ID;
- second agent message, reasoning after the message, turn completion before
  the message, duplicate completion, trailing event, and premature EOF;
- unknown fields at every event, item, and usage nesting level;
- raw duplicate `type`, `item`, item-field, and usage-field member names,
  including an actionable first value hidden behind a safe second value and
  duplicate names expressed with equivalent JSON escapes;
- direct and array/object-nested `command`, `tool_call`, `function_call`,
  authority, verdict, and side-effect payloads;
- Boolean, negative, missing, extra, or noninteger usage values.

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| exact observed Codex event schemas | pinned CLI `0.144.1` plus preserved model-free preflight bundle `f2c9acb4...` and immutable local fixtures | closes nested unknown-field channels without live schema discovery | installed CLI emits an unreviewed legitimate shape | model-free preflight fails closed and requires a new provenance record/review | reviewed hypothesis |
| one thread and one turn | single ephemeral `codex exec` contract | the packet permits one proposal only | implicit multi-turn stream is accepted | duplicate/missing lifecycle tests | reviewed default |
| agent message only at completed item | current positive fixture | final payload must be immutable and unique | partial text is treated as final | started/updated message negative tests | reviewed default |
| reasoning text non-authoritative | proposal-only contract | reasoning is not executed or persisted as action | actionable nested structure evades type check | recursive exact-field tests | reviewed default |

## Forbidden Claims And Actions

- No provider/model, network, freezer, authorization, or treatment command.
- No acceptance based only on `tool_event_count=0`.
- No weakening schemas to preserve an unreviewed fixture.
- No claim about SSE, transport, G2, or product capability.

## Exact Next-Phase Handoff Conditions

P4A-2 may begin only after the original exploit and lifecycle mutations fail
closed, the valid fixture passes, focused checks pass, the phase result exists,
and the next subplan has a skeptical audit.

## Stop Conditions

- the installed model-free CLI requires a materially different event contract
  that cannot be justified from bounded evidence;
- safe parsing would require contacting a provider/model;
- concurrent edits change either in-scope file;
- a fix would broaden worker authority or weaken fail-closed behavior.

## Skeptical Plan Audit

- Wrong baseline: the comparator is the exact raw false-pass fixture under the
  full reviewed source/test hashes, not the prior `64 passed` count.
- Proxy promotion: `tool_event_count=0`, parser acceptance, and a green focused
  suite cannot pass the phase without same-byte exploit replay failing closed.
- Hidden assumption: the accepted grammar is deliberately limited to the
  pinned, previously captured model-free surface; legitimate future drift is a
  blocker, not evidence that the parser should be permissive.
- Stale context: source/test hashes are verified immediately before the
  pre-repair reproduction; any mismatch requires a new baseline record.
- Environment: all work is local parsing and pytest; no provider/model,
  network, freezer, or treatment command is needed.
- Artifact adequacy: the pre-repair record and post-repair same-byte replay
  directly demonstrate the false-pass delta.

Audit verdict: `PASS_FOR_LOCAL_RED_GREEN_EXECUTION_AFTER_PLAN_REREVIEW`.
