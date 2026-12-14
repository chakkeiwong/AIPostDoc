# Phase 4A-2 Provider SSE Schema And State Contract

Date: 2026-07-11

Status: `REVISED_AFTER_FALLBACK_REVIEW_R1_PENDING_R2`

This artifact is normative for P4A-2. It defines the only provider SSE bytes
that the Phase 4 semantic firewall may accept. Broader Responses API schemas
are provenance, not an implicit allowlist. A field or transition not listed
here fails closed.

## Binding And Provenance

- official streaming guide SHA-256:
  `db4422af302c16b69c6bdb44f679e9b7df80699c0bfada171f4444b22108ab9a`;
- official OpenAPI SHA-256:
  `74cbcf73838f4cd7e209b2d3f2e9ddc9fa155f21a44360b6fac7646a6d4f5f8b`;
- pinned native Codex: `codex-cli 0.144.1`, SHA-256
  `a96f944d1a596dbfb7fdd84f482be5c50e34b04bb371126840d873e4ebf26902`;
- pre-repair module SHA-256:
  `cb0e0b43c0412df6fea2c2b2ea3bd81b9e6597ac71e83e3faf797ab303a551a8`;
- pre-repair test SHA-256:
  `4b17e8cd4727bdb6b8850adcc208ecd0d6cb891bc2203d2f8b5d257b44240c02`;
- deterministic compact request-body SHA-256:
  `40358621cba70787723b895714553d35833491c8f9dc44c7fa03d18ce507650a`;
- pretty-printed request artifact SHA-256:
  `f89ac9cfe8c47b031f7a2bc003686f704297fb6b22b3dde9d4ed133e49b4fc95`;
- positive fixture SHA-256:
  `252752da217e80d08e457de3e1f0e50065d84d95b57d170ac0802c460ac96bd3`;
- response `tool_calls` exploit SHA-256:
  `61f47320b2c8bf21d59c622290089a42708f4ef0cf7e793d08b178ee462fdc39`;
- reasoning `function_call` exploit SHA-256:
  `2d81268de91c8a3721589c8d840efd6e9733e37264e483d8b7eaee143397fc57`;
- parent-done-before-child exploit SHA-256:
  `93077c6bd0156a41f0fcd472661ea9c0e1ababc6588e9d0b0990eb93cf858dc9`;
- late `response.in_progress` exploit SHA-256:
  `9769a6ec04f2a22d7a8539d8c0cf8e746a0882fe8c2ca910a371c37d1187e1e3`;
- sparse-sequence exploit SHA-256:
  `eae541c82db7b015373ee3144a7079fc5f0d5a08c11b23284b39938e5532ae2e`.
- isolated reasoning-content positive SHA-256:
  `a6ac5804016219f0a8e11f759b3f4d3ea134b065e4bdf61934181632798eb512`;
- isolated nested-function exploit SHA-256:
  `3e2917df4bf3cd611d7d3b7992cbe0ea1b8eed2754fe233287640b8345544524`;
- normative full request-bound parser positive SHA-256:
  `acef4bf0407a052a2a53d0ab7bd60d84a6c1eb7170eefdcea4247c806250ebc2`;
- quarantined inconclusive client-probe draft SHA-256:
  `1c93f4a683767caf7a06a81dbdc22bd94af8272d30d29747dfe2ca6e160e6142`;
- pinned structural evidence SHA-256:
  `2915e856fb58097aa209228d44069abf584297df0994e3a1de7a0aff5463340e`.

The official sources establish event and object families. The content-redacted
structural evidence record named below binds read-only inspection of pinned
client logs and establishes only the observed projections below:

- response events use the same 35 response fields in `created`, early
  `in_progress`, and `completed`;
- the observed lifecycle is contiguous from `sequence_number=0`;
- reasoning items use exactly `id,type,summary,content,encrypted_content` and
  do not carry `status`;
- message items use exactly `id,type,role,status,content,phase`;
- output-text parts use exactly `type,text,annotations,logprobs`;
- output-text deltas may use the bounded non-authoritative `obfuscation` field;
- pinned-client completed response envelopes carry `output=[]`, while the
  official event projection may repeat the exact completed items in `output`;
  both finite projections reconcile to the exact item event lifecycle.

The ordinary logs inspected had nonempty tools and `tool_choice=auto`; those
values are deliberately not imported. Phase 4 response values are bound to its
sanitized empty-tool request. This local narrowing is stricter than the public
API and may reject benign future provider drift. Such rejection consumes and
blocks the single attempt; it never authorizes an in-run parser change or retry.

## Host-Selected Profiles

The parser requires an explicit profile argument supplied by trusted host code.
No SSE field can select or downgrade the profile.

### `diagnostic_minimal_v1`

- response objects contain exactly `id,object,status,error,
  incomplete_details,output`;
- created and early in-progress output is empty;
- completed output equals the exact ordered item-done objects;
- message items omit `phase`;
- output-text deltas require `logprobs=[]` and forbid `obfuscation`;
- accepted audits say `certification_scope=diagnostic_only`;
- this profile is forbidden in capture, live transport validation, G2,
  publication, authorization, or packet evidence.

This profile exists only to replay the immutable historical false-pass bytes
against the common state machine. Its acceptance cannot establish pinned-client
or provider compatibility.

### `live_request_bound_v1`

- every response object has the exact reviewed 35-field OpenAI/Codex envelope;
- completed response output is exactly empty in the selected normalized
  projection; item truth remains the exact event lifecycle;
- message items require `phase=final_answer`;
- output-text deltas require `logprobs=[]` and one bounded nonempty
  `obfuscation` string;
- the trusted caller supplies the deterministic sanitized request; response
  fields reconcile to it as specified below;
- accepted audits say `certification_scope=live_request_bound_stream`.

Only this profile may be used by live capture and independent live replay. Its
full-profile local fixture is a parser control, not evidence that native Codex
will consume the same bytes. The model-free client-compatibility probe was
inconclusive because the relay closed with exit 66; transport diagnosis is
deferred to P4A-3 and cannot waive this parser contract.

## Wire Grammar

- Input is nonempty UTF-8 bytes no larger than
  `PHASE4_MAX_PROVIDER_STREAM_BYTES`.
- Line endings are LF or consistently normalized CRLF. A bare CR fails.
- Every block is exactly two nonempty lines:
  `event: <type>\ndata: <one JSON object>\n\n`.
- No comments, retry lines, IDs, multiline `data`, empty interior blocks,
  leading/trailing bytes, or bytes after the terminal block are allowed.
- The `event:` type must equal the decoded `data.type` byte-for-byte.
- JSON decoding rejects duplicate decoded member names recursively, including
  equivalent escape spellings, before mapping materialization.
- JSON numbers used as integers reject booleans. Integers and strings obey the
  bounds in this contract. Unknown fields fail at every depth.

## Scalar Bounds

| Value | Accepted domain |
| --- | --- |
| response/item ID | nonempty UTF-8 string, at most 512 bytes |
| sequence/output/content/summary index | integer `0..1_000_000` |
| delta, full output text, reasoning text | nonempty UTF-8 string for delta; at most `PHASE4_MAX_FINAL_MESSAGE_BYTES` for the reconstructed message and 65,536 bytes per reasoning text |
| encrypted reasoning content | null or opaque UTF-8 string at most 65,536 bytes; never decoded or treated as authority |
| obfuscation | nonempty UTF-8 string at most 512 bytes; never decoded, concatenated, persisted as authority, or counted as content |
| timestamp | integer `0..2**63-1`; `completed_at` is null before terminal and a nonnegative integer at terminal |
| token counters | integer `0..2**63-1`, with exact arithmetic reconciliation |
| finite numeric configuration | JSON integer/float, not bool, finite, within the explicit bounds below |

## Response Envelope

Under `live_request_bound_v1`, every `response.created`, optional `response.in_progress`, and
`response.completed` event contains exactly these 35 response fields:

```text
background completed_at created_at error frequency_penalty id
incomplete_details instructions max_output_tokens max_tool_calls metadata
model moderation object output parallel_tool_calls presence_penalty
previous_response_id prompt_cache_key prompt_cache_retention reasoning
safety_identifier service_tier status store temperature text tool_choice
tool_usage tools top_logprobs top_p truncation usage user
```

The three response envelopes must be identical except for `status`,
`completed_at`, `service_tier`, and `usage`. Their exact constraints are:

| Field | Created / early in-progress | Completed | Reconciliation |
| --- | --- | --- | --- |
| `id` | bounded ID | identical | all response events |
| `object` | `response` | `response` | fixed |
| `status` | `in_progress` | `completed` | transition only at terminal |
| `created_at` | nonnegative integer | identical | immutable |
| `completed_at` | null | nonnegative integer `>= created_at` | terminal only |
| `error`, `incomplete_details`, `moderation` | null | null | any error/incomplete/moderation payload is forbidden |
| `instructions` | exact sanitized request instructions | identical | request-bound |
| `max_output_tokens` | null | identical | selected response-normalization projection; request limit remains bound in proxy request evidence |
| `model` | exact `gpt-5.6-sol` | identical | request-bound |
| `output` | `[]` | `[]` | pinned-client projection; item truth is the exact event lifecycle |
| `tools` | `[]` | `[]` | request-bound |
| `tool_choice` | `none` | `none` | request-bound |
| `parallel_tool_calls` | false | false | request-bound |
| `store` | false | false | request-bound |
| `background` | false | false | fixed provider projection |
| `previous_response_id`, `user` | null | null | no conversation/user authority |
| `safety_identifier`, `prompt_cache_key` | bounded nonempty string | identical | opaque provider metadata; never authority |
| `prompt_cache_retention` | `24h` | identical | selected normalized projection |
| `reasoning` | exact `{context:"all_turns",effort:"low",mode:"standard",summary:null}` | identical | effort request-bound; other values pinned-projection hypothesis |
| `text` | exact `{format:{type:"text"},verbosity:"low"}` | identical | selected response-normalization projection; strict schema remains bound in proxy request evidence |
| `metadata` | `{}` | `{}` | no hidden metadata |
| `max_tool_calls` | null | null | no tools |
| `frequency_penalty`, `presence_penalty` | `0` | identical | pinned-projection hypothesis |
| `temperature` | `1` | identical | pinned-projection hypothesis |
| `top_p` | `0.98` | identical | pinned-projection hypothesis |
| `top_logprobs` | integer `0` | `0` | log probabilities forbidden |
| `truncation` | `disabled` | `disabled` | no silent truncation |
| `service_tier` | `auto` | `default` | exact pinned transition hypothesis |
| `tool_usage` | exact zero-use object below | identical | zero counters only; not a substitute for schema validity |
| `usage` | null | exact usage object below | terminal only |

Exact zero `tool_usage`:

```json
{
  "image_gen": {
    "input_tokens": 0,
    "input_tokens_details": {"image_tokens": 0, "text_tokens": 0},
    "output_tokens": 0,
    "output_tokens_details": {"image_tokens": 0, "text_tokens": 0},
    "total_tokens": 0
  },
  "web_search": {"num_requests": 0}
}
```

Exact terminal usage fields are `input_tokens,input_tokens_details,
output_tokens,output_tokens_details,total_tokens`. Input details are exactly
`cached_tokens` or exactly `cache_write_tokens,cached_tokens`; output details
are exactly `reasoning_tokens`. All are nonnegative integers. Required
relations are:

```text
cached_tokens <= input_tokens
cache_write_tokens <= input_tokens, when present
reasoning_tokens <= output_tokens
total_tokens = input_tokens + output_tokens
```

## Item And Part Schemas

| Object | Exact fields | Exact values and bounds |
| --- | --- | --- |
| reasoning item, added and done | `id,type,summary,content,encrypted_content` | unique bounded ID; `type=reasoning`; `summary` and `content` arrays; encrypted content bounded string or null |
| summary element | `type,text` | `type=summary_text`; bounded text |
| reasoning content element | `type,text` | `type=reasoning_text`; bounded text |
| message item, added | official projection: `id,type,role,status,content`; pinned projection adds only `phase` | unique bounded ID; `message,assistant,in_progress,[]`; if present, `phase=final_answer` |
| message item, done | same projection as its added event | `message,assistant,completed,[one output-text part]`; if present, `phase=final_answer` |
| output-text part, added | `type,text,annotations,logprobs` | `output_text,"",[],[]` |
| output-text part, done/item-done | same | output text equals joined deltas; `annotations=[]`; `logprobs=[]` |

Reasoning `summary` and `content` are each empty in the added item. In the done
item they exactly equal the ordered objects reconstructed by any corresponding
reasoning subevents. The same encrypted content value must appear in added and
done. It is allowed only because the pinned client emits it and is never a
decision input.

## Event Table

All events include exact `type` and contiguous `sequence_number`. `R` is the
single response ID, `i` the next output index, `I` the active item ID, and `M`
the sole message ID.

| Event | Exact additional fields | Precondition | Transition / reconciliation |
| --- | --- | --- | --- |
| `response.created` | `response` | first event, sequence 0 | bind `R`; response state `new -> open`; output empty |
| `response.in_progress` | `response` | at most once, immediately after created, before output | response stays open; envelope reconciles |
| `response.output_item.added` reasoning | `output_index,item` | response open; no active item; `output_index=i`; message not started | bind unique `I`; item `absent -> reasoning_open`; increment only after done |
| `response.reasoning_summary_part.added` | `item_id,output_index,summary_index,part` | active reasoning; no open summary; next contiguous summary index; part text empty | summary `absent -> part_open` |
| `response.reasoning_summary_text.delta` | `item_id,output_index,summary_index,delta` | matching summary part open | append nonempty delta |
| `response.reasoning_summary_text.done` | `item_id,output_index,summary_index,text` | matching part open; at least one delta | text equals joined deltas; `part_open -> text_done` |
| `response.reasoning_summary_part.done` | `item_id,output_index,summary_index,part` | matching text done | part equals reconstructed summary object; `text_done -> complete` |
| `response.reasoning_text.delta` | `item_id,output_index,content_index,delta` | active reasoning; no open content; next contiguous content index | first delta opens content, later deltas append |
| `response.reasoning_text.done` | `item_id,output_index,content_index,text` | matching content open; at least one delta | text equals joined deltas; content becomes complete |
| `response.output_item.done` reasoning | `output_index,item` | active reasoning; no child lifecycle open | exact ID/type/encrypted-content match; arrays equal reconstructed children; item `open -> done`; advance `i` |
| `response.output_item.added` message | `output_index,item` | response open; no active item; `output_index=i`; all prior items reasoning; no prior message | bind unique `M`; message `absent -> open` |
| `response.content_part.added` | `item_id,output_index,content_index,part` | message open; content index exactly 0 | content `absent -> open`; empty part |
| `response.output_text.delta` | diagnostic: `item_id,output_index,content_index,delta,logprobs`; live: same plus `obfuscation` | content open and not text-done | require `logprobs=[]`; append nonempty delta; live obfuscation is bounded and ignored |
| `response.output_text.done` | `item_id,output_index,content_index,text,logprobs` | content open; at least one delta | text equals joined deltas; `logprobs=[]`; text `open -> done` |
| `response.content_part.done` | `item_id,output_index,content_index,part` | matching text done | part equals reconstructed output-text part; content `open -> done` |
| `response.output_item.done` message | `output_index,item` | matching content done | item equals reconstructed message; message `open -> done`; advance `i` |
| `response.completed` | `response` | message done; no active item; no open child | terminal envelope valid; response `open -> complete`; next byte is EOF |

Reasoning summary and content families may each be empty. If present, indices
start at zero, remain contiguous, and do not interleave with one another. A
reasoning item with empty arrays may move directly from item-added to item-done.
Exactly zero or more completed reasoning items occupy output indices `0..k-1`;
the sole message occupies index `k`. No event may follow the message item done
except `response.completed`.

## Global Reconciliation And Vetoes

- Sequence numbers equal `0..event_count-1`. This is an explicit local,
  packet-bound fail-closed rule, not an OpenAI API guarantee.
- Output indices equal `0..k`, with one added and one done event per item.
- Item IDs are globally unique. All child IDs and indices match the active
  parent exactly.
- The completed message text equals joined deltas, text-done, content-done,
  item-done, Codex JSONL final message, stored response bytes, and parsed repair
  action bytes.
- Direct or nested function/tool/call/command/action/authority/verdict/effect
  objects are impossible under the exact schemas. No post-hoc key-name scan or
  zero tool counter can override a schema or lifecycle failure.
- Missing events, duplicate events, completion before children, late
  `response.in_progress`, delta after done, a second message, reasoning after
  the message, nonterminal EOF, unknown fields, duplicate JSON members, sparse
  or reordered sequence numbers, and bytes after terminal all fail closed.
- The legacy minimal fixture profile is always diagnostic-only. It cannot
  certify live provider compatibility or Phase 4 live evidence. A profile
  downgrade or missing trusted sanitized-request argument fails closed.

## Preserved Fixture Contract

The historical diagnostic positive fixture contains one empty reasoning item at
output index 0 followed by one message at index 1. Four diagnostic exploits are
exact one-defect mutations of that positive. The nested-field exploit is an
exact one-defect mutation of the separate coherent reasoning-content positive:

1. add response-level `tool_calls`;
2. add reasoning-item `function_call` to the isolated coherent
   reasoning-content positive while leaving all lifecycle bytes otherwise
   unchanged;
3. move message `output_item.done` before text/content completion;
4. move `response.in_progress` after output begins;
5. introduce a sequence-number gap while preserving monotonic uniqueness.

Before repair, every exploit must return `accepted=true` under the exact
pre-repair module hash. After repair, identical fixture bytes must fail under
`diagnostic_minimal_v1`. The diagnostic positive must pass before and after
repair with diagnostic-only scope. A separate immutable full 35-field positive
must pass `live_request_bound_v1` with the deterministic sanitized request. A result
created from regenerated or semantically equivalent bytes does not satisfy
same-byte replay.

The live numeric defaults, service-tier transition, response normalization,
and injected reasoning wrapper are packet-bound hypotheses derived from pinned
structural evidence, not API guarantees. Their failure mode is a benign live
false rejection. The early diagnostic is the full-profile local positive plus
the future single authorized capture. They are not promoted to general defaults;
provider drift blocks the attempt and requires a new reviewed packet.

`phase_04a_02_live_request_bound_positive.sse` is preserved only as the input
to the inconclusive model-free client probe. It is not the normative parser
positive and cannot satisfy a P4A-2 pass. The normative full-profile parser
positive is `phase_04a_02_live_request_bound_positive_r2.sse`.

## Evidence And Non-Claims

This contract answers only whether the local parser accepts one coherent,
non-actionable, request-bound provider stream. It does not establish header
secrecy, HTTP request framing, provider behavior, model reliability, G2,
authorization, product readiness, funding readiness, scientific correctness,
benchmark victory, or unsupervised autonomy.
