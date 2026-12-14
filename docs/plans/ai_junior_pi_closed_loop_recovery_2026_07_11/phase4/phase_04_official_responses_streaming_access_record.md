# Official Responses Streaming Access Record

Date: 2026-07-11

Status: `BOUNDED_OFFICIAL_SOURCE_CAPTURE_FOR_P4A_SCHEMA_PROVENANCE`

The OpenAI developer-docs MCP was configured but not callable from the active
tool surface, so the `openai-docs` skill's official-domain fallback was used.

| Source | Stable URL | Access status | SHA-256 | Role |
| --- | --- | --- | --- | --- |
| Streaming API responses guide | `https://developers.openai.com/api/docs/guides/streaming-responses.md` | retrieved successfully | `db4422af302c16b69c6bdb44f679e9b7df80699c0bfada171f4444b22108ab9a` | establishes typed semantic SSE events and routes to the streaming API reference |
| Official OpenAI OpenAPI schema | `https://raw.githubusercontent.com/openai/openai-openapi/master/openapi.yaml` | retrieved successfully | `74cbcf73838f4cd7e209b2d3f2e9ddc9fa155f21a44360b6fac7646a6d4f5f8b` | exact field/required-property provenance for Responses events, response/message/reasoning objects, and content parts |

Relevant inspected schemas include `ResponseCreatedEvent`,
`ResponseInProgressEvent`, `ResponseCompletedEvent`,
`ResponseOutputItemAddedEvent`, `ResponseOutputItemDoneEvent`,
`ResponseContentPartAddedEvent`, `ResponseContentPartDoneEvent`, text delta/done
events, reasoning summary/text events, `Response`, `OutputMessage`,
`ReasoningItem`, and `OutputTextContent`.

The official schema describes `sequence_number` as an ordering field; it does
not state in the inspected text that every stream must be gap-free. P4A's
contiguity requirement is therefore a narrower local fail-closed contract
supported by preserved Codex streams, not an OpenAI protocol guarantee.

The official schema also states that response output length/order depends on
the model response. Consequently, P4A allows zero or more reasoning items at
contiguous output indices before exactly one assistant message at its actual
index `k`; it does not assume the message is always output index zero.

Non-claim boundary: retrieval and schema inspection do not establish provider
behavior, model availability, exact future compatibility, G2, or product
readiness. Official schema is provenance, not permission to contact a model.
