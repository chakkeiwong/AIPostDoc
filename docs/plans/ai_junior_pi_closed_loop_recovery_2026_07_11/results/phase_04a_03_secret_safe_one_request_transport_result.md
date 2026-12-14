# Phase 4A-3 Result: Secret-Safe One-Request Transport

Date: 2026-07-11

Status: `ACCEPTED_LOCAL_SECRET_SAFE_ONE_REQUEST_TRANSPORT_NOT_PHASE4A_ACCEPTANCE`

## Outcome

The local relay frames exactly one complete request as
`D4P4REQ1 + uint32 length + HTTP bytes`; the host validates the complete
envelope and HTTP semantics before any HTTPS connection or upstream request.
The host performs a true-immediate surplus probe while preserving the exact
prior socket timeout, quarantines the complete bounded provider response,
reconciles canonical positive `Content-Length`, scans raw metadata and body
bytes for the host credential, closes upstream, and sends one complete
`D4P4RSP1 + uint32 length + canonical response` envelope. The relay validates
the complete response envelope before its first child write.

This is a local model-free transport result. It is not P4A acceptance, G2, or
Phase 4B authorization.

## Red-Green Evidence

| Risk | Before | After |
| --- | --- | --- |
| delayed request segment | 50 ms silence was accepted as request completion | one request envelope only; late bytes may succeed or fail locally but enter no bridge/upstream path |
| duplicate trusted envelope | a second co-buffered envelope was not checked | true-nonblocking immediate peek rejects before upstream and restores `None`, `0.0`, or positive timeout |
| truncated declared response | `http.client.read(amt)` EOF could publish a shorter body than declared | declared positive length must equal complete quarantine; exact exploit rejects with zero publication |
| reflected credential | provider reason/content type reached child response head and audit | raw reason, header names/values, and complete body are scanned; rejection publishes zero child/capture bytes |
| provider exceptions | raw provider-controlled exception text could become diagnostic material | request, metadata, body, close, and probe failures map to fixed public codes |
| native JSONL usage | native four-field usage failed the older three-field exact schema | exact reviewed four-field schema passes; unknown, duplicate, Boolean, negative, and inconsistent counters reject |

## Bound Final Evidence

| Artifact | SHA-256 |
| --- | --- |
| module | `feb931d9755eca645865fee0d72cb1dde0a30ebb4f9e8357fbf0c54ecfe6d16e` |
| tests | `6fc8bbcdc44821482d53b075feed63c6de358d65c4b2b59031119fc3dc56ad0b` |
| relay source | `2904fadecd854e10eeaec8308a32dfd5cdc1e74b7dca7abf16d10d906590724b` |
| rebuilt static relay | `76fdb8a0a020747396443ed19250b2a1a522c20f09a9c923a5cd35bdc2af3d20` |
| relay harness | `2ea11b3796af79e4e1801630cc6259abddb3203dad7852898841ab5a6e3d87ea` |
| normative transport contract | `207ecf7bd5a73309374b8eeb3d1650d3e0c61d71df965d5a7512a7865a273757` |
| P4A-3 subplan | `6ae80ee5a16123351f57363f8ca2524eab8706bfe67a796b5b27cfecbcff2dcc` |
| reviewed P4A-4 subplan | `1ad4cd46e57629b5e5551f2387402a3ba2d5dd67ed083560bbc9a886bca62dda` |
| transient final preflight bundle | `ad424a307d15c9ad5a29fcf5929d36fcc4c185c4bdbd16a3b4d513d293465219` |

## Checks

| Check | Result |
| --- | --- |
| transport/relay/JSONL focused | `86 passed, 129 deselected in 1.59s` |
| complete Phase 4 test file | `215 passed in 3.38s` |
| Python compile | PASS |
| static relay and C harness compile | PASS |
| in-scope diff check | PASS |
| trusted native model-free synthetic stream | PASS |
| broken stream and HTTP 5xx | expected fail-closed, zero retry |
| all three preflight upstream request counts | `0` |
| provider/model contacted | false |
| authorization/attempt/capture/current-core/Phase 4 result | absent |

The repair loop also recorded three failed preflight diagnostics: two invalid
toolchain/launcher invocations exited before a request, and the first exact
native invocation exposed the positive-timeout surplus-probe bug before any
upstream action. None is counted as acceptance evidence.

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| accept P4A-3 locally | implementation, exact native preflight, and final review PASS | no tested framing, secret, truncation, exception, retry, or native-usage veto passed | untested future provider/client shapes remain fail-closed compatibility risks | implement only the reviewed P4A-4 immutable G1 dependency | provider behavior, P4A completion, G2, product readiness, authorization |

## Post-Run Red Team

The strongest residual transport risk is a provider or future native-client
shape outside the frozen grammar. It fails closed rather than proving general
compatibility. Once response release begins, ordinary TCP delivery is not
atomic. P4A-3 claims only that provider bytes remain quarantined until complete
validation and that the relay validates one complete trusted response envelope
before its first child write.
