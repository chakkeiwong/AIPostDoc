# Phase 4A-2 Result: Provider SSE Exact-Schema And Lifecycle Firewall

Date: 2026-07-11

Status: `ACCEPTED_LOCAL_PROVIDER_SSE_FIREWALL_NOT_PHASE4A_ACCEPTANCE`

## Outcome

The provider-SSE parser no longer accepts a stream from event names, final
text, or a zero-tool count alone. It now uses an explicit host-selected
profile, exact recursive schemas, a contiguous sequence and parent/child
lifecycle, exact response reconstruction, terminal EOF, trusted request
reconciliation, and cross-channel final-message equality.

This closes P4A-2 only. It does not close provider-header secrecy, HTTP request
framing, native-client compatibility, the remaining P4A gates, G2, or Phase 4B
authorization.

## Bound Evidence

| Artifact | SHA-256 |
| --- | --- |
| P4A-2 subplan | `0343eb8536fc7a14a6416b81b0c48a3dca77dd9367eb9dd9e60e039aadaf6013` |
| normative SSE contract | `98696b20a533387285a1ce625fb88a6a412d0641f4ef2974c6dc597ae75ca3bf` |
| pre-repair false-pass record | `008b83aac7db4a4e0aa9b4f17ac89f7378642e10ad9645685ff42fe76433772d` |
| repaired module | `9cac40886cfb5f1059a7a4d4444cbbcbe4c05c2c3f7dcce86aede1c70c923f84` |
| repaired tests | `33d2f52d2f8478b512861dd131c939615cdfc188ef70700adf425951c0b10e47` |
| post-repair replay | `0483d632f97ae534f36bb09e6b747d76f11f62bc59186f6befe86b22b4879e46` |
| P4A-3 draft | `cc2eb49cadf3430347fcece79ba11d4445e082bee2ec1790964171fbc7b22f18` |

## Red-Green Evidence

| Exact immutable fixture | SHA-256 | Post-repair result |
| --- | --- | --- |
| diagnostic reasoning then message | `252752da217e80d08e457de3e1f0e50065d84d95b57d170ac0802c460ac96bd3` | accepted at diagnostic-only scope |
| diagnostic reasoning content | `a6ac5804016219f0a8e11f759b3f4d3ea134b065e4bdf61934181632798eb512` | accepted at diagnostic-only scope |
| full live request-bound positive R2 | `acef4bf0407a052a2a53d0ab7bd60d84a6c1eb7170eefdcea4247c806250ebc2` | accepted only with trusted request and final message |
| response-level `tool_calls` | `61f47320b2c8bf21d59c622290089a42708f4ef0cf7e793d08b178ee462fdc39` | rejected |
| nested reasoning `function_call` | `3e2917df4bf3cd611d7d3b7992cbe0ea1b8eed2754fe233287640b8345544524` | rejected |
| parent done before child | `93077c6bd0156a41f0fcd472661ea9c0e1ababc6588e9d0b0990eb93cf858dc9` | rejected |
| late `response.in_progress` | `9769a6ec04f2a22d7a8539d8c0cf8e746a0882fe8c2ca910a371c37d1187e1e3` | rejected |
| sparse sequence | `eae541c82db7b015373ee3144a7079fc5f0d5a08c11b23284b39938e5532ae2e` | rejected |

The post-repair matrix also rejects duplicate decoded JSON members, response
or item substitution, orphan or repeated children, premature completion,
delta-after-done, missing completion, a second message, reasoning after the
message, nonterminal EOF, post-terminal events, completed-output drift,
recursive actionable fields, profile downgrade, sanitized-request drift,
usage drift, and cross-channel final-message mismatch.

## Checks

| Check | Result |
| --- | --- |
| SSE-focused matrix | `92 passed` |
| complete Phase 4 test file, final close rerun | `159 passed in 3.31s` |
| Python compilation | PASS |
| `git diff --check` on the in-scope lane | PASS |
| provider/model/network contacted | false |
| packet frozen or authorization/attempt/capture/current-core created | false |

## Review Trail

- Claude review was rejected before content disclosure by the workspace-data
  gate. No Claude content review occurred and the gate was not bypassed.
- Two broad Codex attempts were interrupted without final verdicts; neither
  counted as acceptance. Their preliminary matrix and Unicode-normalization
  concerns were repaired and tested.
- A fresh bounded read-only Codex reviewer rechecked the bound hashes and found
  no material false pass or P4A-3 handoff contradiction.
- Final verdict: `AGREE`.

## Decision Table

| Decision | Primary criterion status | Veto diagnostic status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Accept P4A-2 locally | PASS: immutable positives pass at their exact scopes and all five immutable exploits reject | PASS: no tested schema, lifecycle, sequence, profile, request, or cross-channel veto false-passes | native-client transport compatibility and provider drift remain unproven | review, reproduce, and repair P4A-3 transport risks model-free | transport secrecy, G2, provider behavior, product readiness, authorization |

## Post-Run Red Team

The strongest remaining alternative explanation is that the parser is safe for
the frozen synthetic projections but the native client or provider emits a
different benign shape. That would be a fail-closed compatibility failure, not
evidence that this firewall is generally correct. A reviewed model-free
transport probe is the next discriminating artifact; provider drift during a
future single authorized attempt consumes that attempt and cannot be repaired
post hoc.

## Handoff

P4A-3 may begin only with its reviewed contract and immutable red baselines.
It must close provider-controlled response-metadata disclosure and the 50 ms
quiet-period request-framing false proof without a provider/model call, longer
timeout, or stored request counter.
