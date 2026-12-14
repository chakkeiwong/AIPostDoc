# Phase 4A-3 Subplan: Secret-Safe One-Request Transport

Date: 2026-07-11

Status: `ACCEPTED_LOCAL_TRANSPORT_GATE_NOT_PHASE4A_ACCEPTANCE`

## Phase Objective

Repair the relay/supervisor loopback boundary so exactly one finite HTTP
request frame, and no later client byte, can reach the upstream-request path.
Repair the provider-response boundary so no provider-controlled metadata or
body byte reaches the child or a persistable sink until the complete bounded
response has been quarantined and checked for the host credential. This is a
local, model-free transport gate. It does not establish provider behavior or
authorize Phase 4B.

## Entry Conditions Inherited From P4A-2

- P4A-0 stale packet quarantine remains in force.
- P4A-1 JSONL exact-schema/lifecycle firewall is accepted locally.
- P4A-2 provider SSE firewall result is
  `ACCEPTED_LOCAL_PROVIDER_SSE_FIREWALL_NOT_PHASE4A_ACCEPTANCE`, has a passing
  same-byte replay record, and has a final independent `VERDICT: AGREE`.
- Mission control remains conservatively bound to accepted Phase 3.
- No authorization, attempt, capture, current-core, or Phase 4 result path
  exists; no provider/model call has occurred in P4A.
- `scripts/phase4_authorized_treatment.py`, packet freezing, provider/network
  calls, and Phase 4B remain forbidden.

## Required Artifacts

- `phase4/phase_04a_03_transport_contract.md`, reviewed before source edits;
- immutable pre-repair reflected-secret fixtures/record covering the upstream
  reason phrase, selected response header value, provider body quarantine
  sink, trusted response envelope, and child-visible response bytes;
- immutable pre-repair delayed-pipeline fixture/record that sends a second
  request byte after the current 50 ms timing window and demonstrates the
  existing parser returns the first body as complete while the request side is
  still open;
- relay-level tests proving one complete frame is copied to the supervisor in
  one trusted length-prefixed envelope and the relay never emits a second
  request envelope before a response;
- repaired transport helpers and focused tests in
  `src/dynaremcp/ai_junior_pi_phase4.py` and
  `tests/test_ai_junior_pi_phase4.py`;
- same-byte post-repair records;
- `results/phase_04a_03_secret_safe_one_request_transport_result.md`;
- refreshed `subplans/phase_04a_04_immutable_g1_regression_dependency.md`;
- bounded implementation and next-plan review bundle.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the local transport expose exactly one framed loopback request to the upstream path and release only a complete, bounded, credential-free canonical response to the child without relying on quiet time or stored counters? |
| Baseline | Current `_parse_http_request` 50 ms post-body probe plus current response-head construction before credential scanning |
| Primary criterion | exact reflected-secret bytes never reach the child, logs, exception-derived artifacts, or persistable sink; the exact request frame crosses one trusted request envelope before upstream creation; one complete canonical response envelope is validated before child release; surplus bytes already co-buffered with either envelope reject, while separately segmented later bytes cannot enter a second request/upstream path or response release; one normal model-free request/response still passes |
| Vetoes | any complete host credential reaches child/persistable output; any byte after the declared request frame enters the trusted request envelope; upstream connection occurs before envelope and semantic validation; duplicate/malformed length or transfer encoding accepted; quiet time or a one-request counter substitutes for byte framing |
| Explanatory only | request count, response count, latency, relay exit code, and byte totals |
| Not concluded | provider honesty, TLS/server correctness, native-client compatibility, G2, authorization, product readiness, or exact cost control |
| Artifact | immutable exploit fixtures, pre/post replay records, focused/full tests, result, and review bundle |

## Skeptical Plan Audit

- Wrong baseline: reproduce the actual header/body disclosure and delayed-byte
  framing paths, not only the existing immediate-pipeline test.
- Proxy promotion: `upstream_request_count=1`, `response_count=1`, and
  credential-absence booleans cannot pass without direct byte-level evidence.
- Hidden assumption: TCP silence for any finite interval is not a framing
  proof. The sandbox relay must buffer and frame one request and emit only that
  frame in an explicit trusted magic/length envelope. The supervisor accepts
  only after consuming and validating that complete envelope.
- Impossible claim removed: no finite protocol can prove that a keep-open
  client will never write a future byte. P4A-3 instead proves the security
  property that such a future byte cannot cross the irrevocably closed
  request direction or create another upstream request. Already-buffered
  trailing bytes remain a pre-forward rejection.
- Environment mismatch: tests use deterministic socketpairs/fakes and the
  model-free relay only; no public network or provider/model is needed.
- Misleading success: sanitizing the reason phrase alone is insufficient if
  selected upstream headers, body chunks, stdout, stderr, exceptions, or
  persistable error artifacts can contain the credential.
- Artifact adequacy: same bytes must demonstrate a red-green transition at the
  exact unsafe sink.

Audit verdict: `PASS_FOR_CONTRACT_AND_RED_BASELINE_CREATION_ONLY`. No source
repair begins until the exact framing/sanitization contract is reviewed.

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| no finite quiet period proves request completion | HTTP/TCP stream semantics and current 50 ms check | delayed bytes are valid transport behavior | second request arrives after chosen timeout | delayed socketpair fixture beyond old window | reviewed safety rule |
| trusted relay envelope is the request framing proof | existing relay is the only child-to-host network bridge; the first local harness found bridge `shutdown(SHUT_WR)` is denied in this environment | relay can emit exact magic plus bounded length plus one complete frame, then permanently stop consuming request bytes while preserving the response direction | envelope length/magic drifts or relay emits twice | C relay probe inspects exact envelope and proves no second envelope before response | implementation adjustment pending focused rereview |
| response metadata is provider-controlled | `http.client` response surface | status reason and headers are not host authority | secret reflected before body scanner | inject exact credential into each metadata field | reviewed threat assumption |
| buffer before child publication | P4A audit requirement | prevents partial disclosure before validation | memory/byte cap exceeded or stream never completes | bounded oversize/interrupted-stream tests | hypothesis pending contract review |
| one normal request remains supported | existing model-free proxy fixture | preserves intended local behavior | repair deadlocks native framing | deterministic socketpair success plus P4A-3 client probe | baseline only |

## Required Checks And Tests

1. Recheck P4A-2 source/test/result hashes before edits; stop on concurrent
   overlap.
2. Review `phase4/phase_04a_03_transport_contract.md` and patch material
   findings before any source/test repair.
3. Reproduce and hash-bind the two red baselines before implementation.
4. Require no upstream connection object or request until the supervisor has
   read the exact trusted relay magic, canonical bounded length, and that many
   request bytes, then completed request semantic validation.
5. Test surplus bytes co-buffered beyond the declared body, a second request
   co-buffered with the first frame, and separately segmented bytes delivered
   after framing; the first two must reject before forwarding and the last must
   be cut off from the bridge/upstream path. Also test duplicate/case-varied
   `Content-Length`, malformed lengths, premature EOF, transfer encoding,
   oversized headers/body, and retry/reconnect attempts.
6. Test complete credential reflection and chunk-split reflection in upstream
   reason, header values, and body, including parse/read failures whose raw
   exception text embeds the credential. Assert no complete credential or
   provider-controlled metadata reaches the child-visible response, trusted
   response envelope, provider
   capture sink, stdout/stderr capture, public error record, or
   exception-derived artifact. Provider bytes may exist only in bounded
   private in-memory quarantine before rejection.
7. Test response framing independently: an exact canonical declared length
   passes; truncated/overlong declared bodies, malformed or oversized lengths,
   unsupported transfer encoding, and transfer/content-length ambiguity reject
   with zero child or capture publication. Test one co-buffered duplicate
   trusted request envelope and a fixed-code immediate-surplus probe failure;
   both must reject before upstream creation.
8. Rerun transport-focused tests, complete Phase 4 tests, Python compilation,
   C relay compilation/tests if the relay changes, and `git diff --check`.
9. Obtain bounded read-only implementation and P4A-4 plan review.

## Repair Loop

If a fixable false pass is found, patch the same implementation and tests,
rerun the narrow exploit first, then the focused and complete Phase 4 files.
Review material repairs. Stop after five review rounds for one unchanged
blocker and write a blocker result. Silence, timeout, or a request counter is
not acceptance.

## Forbidden Claims And Actions

- No provider/model/public-network call, packet freezer, authorization record,
  attempt record, treatment launcher, capture/current-core creation, or Phase
  4B execution.
- No secret value may be written to a committed fixture, review prompt, log,
  error record, or result. Use a deterministic placeholder only.
- No parser timeout or quiet-period increase may be called a framing proof.
- No claim may be made that arbitrary future client writes are detected. The
  required claim is that they cannot enter a second trusted request envelope
  or create a second upstream request.
- No Claude/Codex review may authorize runtime, funding, product, scientific,
  or human boundaries.

## Exact Next-Phase Handoff Conditions

Advance to P4A-4 only when both exact exploit families are closed, the relay
delivers one exact trusted request envelope and never emits a second, the normal
model-free transport path passes, all focused/full checks pass, no protected
runtime path exists, the result and P4A-4 subplan exist, and a bounded
read-only reviewer agrees with implementation and handoff feasibility.

## Stop Conditions

- a safe request-boundary proof requires a live provider/model call;
- native-client compatibility cannot be established model-free after the
  bounded P4A-3 probe and would require changing provider-visible semantics;
- secret-safe buffering exceeds reviewed local limits;
- the repair would expose a new upstream destination, retry, credential, or
  child authority;
- in-scope files change concurrently;
- review does not converge after five rounds.
