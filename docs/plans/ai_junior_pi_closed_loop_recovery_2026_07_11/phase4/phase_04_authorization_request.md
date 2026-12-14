# Phase 4B Exact Authorization Request

Packet SHA-256: `f70eb88a1674876a607e97a1960dde4c6b22a2ca97393fb9e3357f0140e8132e`

P4A local engineering and model-free isolation checks passed. No provider or
model was contacted. P4B remains blocked. The sole attempt may still fail on
model availability, provider response, timeout, refusal, or validation; any
such outcome consumes the attempt and permits no retry.

To authorize the one treatment, reply with exactly this single line:

```text
Authorize Phase 4B packet f70eb88a1674876a607e97a1960dde4c6b22a2ca97393fb9e3357f0140e8132e: permit exactly one foreground isolated Codex repair-proposal process family and at most one upstream provider request under every model, prompt, schema, full-input, namespace, relay, proxy, retry, attempt, resource, kill, evidence, and non-claim term in that packet; acknowledge that local request/process/time/observed-byte limits and a provider-requested output-token limit do not create a locally enforceable generated-token or dollar cap; root Codex remains sole controller and executor; stop after the Phase 4 result.
```

Any other wording, packet hash, generic approval, tool approval, or earlier
authorization does not authorize P4B.
