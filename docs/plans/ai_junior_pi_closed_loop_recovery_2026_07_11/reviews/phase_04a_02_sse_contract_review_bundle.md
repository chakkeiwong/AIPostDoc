# Phase 4A-2 SSE Contract Pre-Implementation Review Bundle

READ-ONLY REVIEW ONLY. Do not edit files, run provider/model calls, execute the
Phase 4 packet, create authorization artifacts, or launch the treatment.

## Objective

Review whether the exact P4A-2 schema/state contract and immutable fixtures are
sufficient to repair five reproduced provider-SSE false passes without
broadening worker authority or pretending that provider metadata is a gate.

## Bound Artifacts

- subplan SHA-256:
  `0343eb8536fc7a14a6416b81b0c48a3dca77dd9367eb9dd9e60e039aadaf6013`;
- normative contract SHA-256:
  `98696b20a533387285a1ce625fb88a6a412d0641f4ef2974c6dc597ae75ca3bf`;
- pre-repair record SHA-256:
  `008b83aac7db4a4e0aa9b4f17ac89f7378642e10ad9645685ff42fe76433772d`;
- pre-repair module SHA-256:
  `cb0e0b43c0412df6fea2c2b2ea3bd81b9e6597ac71e83e3faf797ab303a551a8`;
- pre-repair test SHA-256:
  `4b17e8cd4727bdb6b8850adcc208ecd0d6cb891bc2203d2f8b5d257b44240c02`;
- positive fixture:
  `252752da217e80d08e457de3e1f0e50065d84d95b57d170ac0802c460ac96bd3`;
- response-tool-calls exploit:
  `61f47320b2c8bf21d59c622290089a42708f4ef0cf7e793d08b178ee462fdc39`;
- reasoning-function-call exploit:
  `3e2917df4bf3cd611d7d3b7992cbe0ea1b8eed2754fe233287640b8345544524`;
- parent-before-child exploit:
  `93077c6bd0156a41f0fcd472661ea9c0e1ababc6588e9d0b0990eb93cf858dc9`;
- late-in-progress exploit:
  `9769a6ec04f2a22d7a8539d8c0cf8e746a0882fe8c2ca910a371c37d1187e1e3`;
- sparse-sequence exploit:
  `eae541c82db7b015373ee3144a7079fc5f0d5a08c11b23284b39938e5532ae2e`.

## Reproduced Baseline

Under the bound pre-repair module, the positive and all five exploit streams
return `accepted=true`, one reasoning item, message output index 1, and
`tool_event_count=0`. No provider/model was contacted. This demonstrates that
the current parser's zero tool count and end-state reconciliation are
insufficient.

## Round 1 Fallback Review

- Reviewer: fresh read-only Codex fallback, explicitly weaker than Claude.
- Claude review: unavailable because the disclosure gate rejected the workspace
  review before content disclosure; no routing around that policy occurred.
- Verdict: `REVISE`.
- Finding 1: the minimal positive could not satisfy a universal 35-field
  response contract.
- Finding 2: the event table omitted required `logprobs=[]` on text deltas.
- Finding 3: the original reasoning mutation violated the empty-added/content
  lifecycle independently of its nested `function_call`.
- Finding 4: subplan and contract disagreed about reasoning `status` and
  `encrypted_content`.
- Finding 5: pinned-client structural assertions lacked a durable redacted
  evidence record.
- Finding 6: response normalization alternatives lacked projection-specific
  provenance and non-claim boundaries.

## Round 2 Bound Revision

- revised subplan SHA-256:
  `0343eb8536fc7a14a6416b81b0c48a3dca77dd9367eb9dd9e60e039aadaf6013`;
- revised normative contract SHA-256:
  `98696b20a533387285a1ce625fb88a6a412d0641f4ef2974c6dc597ae75ca3bf`;
- revised pre-repair record SHA-256:
  `008b83aac7db4a4e0aa9b4f17ac89f7378642e10ad9645685ff42fe76433772d`;
- pinned structural evidence SHA-256:
  `2915e856fb58097aa209228d44069abf584297df0994e3a1de7a0aff5463340e`;
- model-free client-probe record SHA-256:
  `9f4851a569d8c8e401708d3f9294bc7153cfe102cbb680f880fdca97affd73d2`;
- isolated reasoning-content positive SHA-256:
  `a6ac5804016219f0a8e11f759b3f4d3ea134b065e4bdf61934181632798eb512`;
- isolated nested-function exploit SHA-256:
  `3e2917df4bf3cd611d7d3b7992cbe0ea1b8eed2754fe233287640b8345544524`;
- normative full request-bound parser positive SHA-256:
  `acef4bf0407a052a2a53d0ab7bd60d84a6c1eb7170eefdcea4247c806250ebc2`.

Round 2 must verify that the host-selected diagnostic profile cannot certify
live evidence, the live profile cannot be selected or downgraded by SSE bytes,
the isolated reasoning pair differs only by its nested `function_call`, and
the full-profile parser positive is not misreported as native-client/provider
compatibility. The client probe was inconclusive with no provider/model contact
and is explicitly deferred to the P4A-3 transport boundary.

## Round 2 Fallback Review Record

- Reviewer: same fresh read-only Codex fallback, explicitly weaker than Claude.
- Reviewed subplan SHA-256:
  `0343eb8536fc7a14a6416b81b0c48a3dca77dd9367eb9dd9e60e039aadaf6013`.
- Reviewed normative contract SHA-256:
  `98696b20a533387285a1ce625fb88a6a412d0641f4ef2974c6dc597ae75ca3bf`.
- Reviewed pre-repair record SHA-256:
  `008b83aac7db4a4e0aa9b4f17ac89f7378642e10ad9645685ff42fe76433772d`.
- Verdict: `AGREE`.
- Findings: none material. All six Round 1 findings were closed; the
  `live_request_bound_v1` overfit risk can cause a benign false rejection but
  cannot produce a false pass or authority expansion; native-client
  consumption remains an explicit P4A-3 prerequisite before packet freezing or
  Phase 4B authorization.

## Review Questions

1. Is every accepted response/event/item/part/usage field exact, typed,
   bounded, and recursively closed?
2. Does the state machine reject each reproduced exploit at the transition or
   schema boundary that makes it invalid?
3. Are official and pinned-client projections finite and separated clearly
   enough that diagnostic fixtures cannot certify live compatibility?
4. Are request reconciliation, output-index/message placement, parent-child
   completion, duplicate-member rejection, same-byte replay, and cross-channel
   equality complete?
5. Do any defaults, proxy metrics, environment assumptions, or missing stop
   conditions allow an unsupported P4B/G2/product claim?

Findings first. Review skeptically for wrong baseline, proxy promotion, hidden
assumption, stale context, environment mismatch, missing stop condition,
unsupported claim, artifact mismatch, feasibility, and boundary safety.

End with exactly one line:

```text
VERDICT: AGREE
```

or:

```text
VERDICT: REVISE
```
