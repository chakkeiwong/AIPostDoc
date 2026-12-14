# Phase 4A-3 One-Request And Secret-Safe Transport Contract

Date: 2026-07-11

Status: `NORMATIVE_ACCEPTED_LOCAL_TRANSPORT_CONTRACT`

## Scope

This contract governs only the child TCP connection, the sandbox relay, the
inherited Unix socket bridge, the host supervisor request parser, and the
upstream-response quarantine/release path. It does not authorize a provider or
model call and does not certify provider behavior, native-client
compatibility, G2, or product readiness.

## Trust Boundaries

| Component | Trusted responsibility | Untrusted input |
| --- | --- | --- |
| sandbox relay | frame one finite HTTP request, emit one trusted internal envelope, and stop consuming child request bytes | all child TCP bytes and timing |
| supervisor parser | require exact internal magic/length, exact request grammar, and semantic request validation | relay-delivered request envelope |
| upstream quarantine | bound and credential-scan all provider metadata/body before release | status, reason, headers, body, chunking |
| child | consume only the canonical local response | response body after quarantine |

The relay and supervisor are trusted local enforcement code. Provider bytes,
child timing, child headers, and child request bodies are not authority.

## Request Frame Contract

The relay accepts at most one TCP connection. It buffers before forwarding and
recognizes exactly one request frame:

```text
POST SP /v1/responses SP HTTP/1.1 CRLF
1..64 header lines CRLF
CRLF
exactly Content-Length body bytes
```

Rules:

- the complete header block and body together are at most
  `PHASE4_MAX_REQUEST_BYTES`;
- the header terminator is the first `CRLF CRLF`, with no bare LF or NUL;
- every header is visible ASCII, has one nonempty RFC-token-style name, one
  colon, and a bounded value; obs-fold is forbidden;
- header names compare case-insensitively and no duplicate name is allowed;
- exactly one `Content-Length` is required and its value matches
  `[1-9][0-9]*` with no sign, whitespace, comma, or leading zero;
- any `Transfer-Encoding` is forbidden;
- bytes already present in the relay's bounded accumulation buffer beyond the
  declared body are `trailing_request_bytes` and reject before any bridge
  write;
- premature TCP EOF rejects before any bridge write;
- after the exact frame is buffered, the relay writes one internal envelope to
  the Unix bridge and never writes another request envelope:

  ```text
  8-byte ASCII magic `D4P4REQ1`
  4-byte unsigned big-endian request length
  exactly that many HTTP request bytes
  ```

- the envelope length is in `1..PHASE4_MAX_REQUEST_BYTES` and equals the
  relay-reconstructed frame length;
- the relay closes or disables its TCP read direction after framing. A byte
  arriving in a later TCP segment, even if the client application wrote it at
  the same time as the valid frame, is not claimed to be detectable or
  rejected; it is cut off and cannot reach the bridge or upstream path;
- the full-duplex bridge remains open for the response direction until the supervisor releases one
  response or fails closed;
- a second TCP connection remains a retry failure and cannot obtain a second
  bridge or upstream request.

The supervisor parser must read the exact 12-byte envelope header, validate the
magic and bounded unsigned big-endian length, and read exactly that many
request bytes. It then applies the existing exact HTTP header and semantic-body
validators. A timeout, nonblocking empty read, quiet period, `select`,
request counter, or child exit status is not a framing proof. After the exact
envelope is consumed, one immediate nonblocking `MSG_PEEK` may be used only as
a defense-in-depth check for an already co-buffered duplicate internal
envelope. The proxy owns the bridge read side during this check. It must save
the exact prior Python socket timeout (`None`, `0.0`, or a positive value),
temporarily enter true nonblocking mode, retry `EINTR`, treat only
`EAGAIN`/`EWOULDBLOCK` as no currently buffered byte, and restore the exact
prior timeout in a `finally` path. Any observed byte or mode-setup, probe, or
mode-restoration failure rejects with a fixed code before upstream creation.
Passing `MSG_DONTWAIT` to a positive-timeout Python socket without this scoped
mode change is not an immediate probe because CPython may first wait on the
configured timeout. The check does not wait for or make a claim about future
bytes. No upstream connection object may be created and no upstream request
may be made before the trusted envelope, immediate-surplus check, and semantic
checks pass. Raw HTTP on the bridge without an envelope fails closed.

## Response Quarantine Contract

The host credential is host-owned and may appear only in the upstream
`Authorization` header. Before any child-visible response byte or persistable
provider capture byte is emitted:

1. read and bound the upstream status, reason, complete header list, and body;
2. require status `200`, an identity content encoding, and the reviewed
   event-stream content type;
3. reject malformed, duplicate selected headers or non-string metadata;
4. reject ambiguous or unsupported response framing; when a canonical
   `Content-Length` is present, require canonical positive decimal syntax
   `[1-9][0-9]*` and exact equality between its declared length and the
   quarantined body before publication; zero is rejected because an accepted
   P4A-2 event stream is necessarily nonempty; valid chunked decoding remains
   subject to `http.client`'s complete-chunk checks;
5. assemble the entire body in private memory, with at most
   `PHASE4_MAX_PROVIDER_STREAM_BYTES`;
6. scan the complete UTF-8 credential bytes across all body chunk boundaries
   and each provider-controlled metadata value;
7. wrap status/reason/header/body reads and parsing in a fixed-code containment
   boundary: underlying exception messages and provider values are never
   interpolated into a raised public error, stdout/stderr, log record, audit,
   child response, capture sink, or durable artifact;
8. on any failure, emit no provider-controlled byte to the child or the
   provider capture sink, close the upstream connection, and expose only a
   fixed public error code; provider-controlled data remains only in bounded
   private in-memory quarantine until it is discarded;
9. on success, construct one complete canonical local HTTP response, wrap it in
   one trusted internal response envelope, and send the complete envelope to
   the relay; only after the envelope write succeeds may the body enter the
   provider capture sink.

The trusted response envelope is:

```text
8-byte ASCII magic `D4P4RSP1`
4-byte unsigned big-endian response length
exactly that many canonical HTTP response bytes
```

The relay validates the magic and bounded length, buffers exactly the complete
response bytes, rejects surplus bytes already co-buffered beyond that envelope,
and only then starts writing them to the child TCP connection. A malformed,
truncated, oversized, or co-buffered duplicate response envelope produces no
child-visible byte. Separately segmented later bridge bytes need not be
detected, but the relay never reads or releases them after the first envelope.
This avoids relying on bridge half-close and prevents incomplete or unvalidated
internal response bytes from reaching the child. TCP delivery can still fail
partway after release begins; that maps to the fixed response-release failure
and is not claimed to be atomic publication.

The child-visible response head is host-generated and exact:

```text
HTTP/1.1 200 OK
content-type: text/event-stream
content-length: <canonical decimal body length>
cache-control: no-cache
connection: close


```

No upstream reason phrase or upstream header value is forwarded or persisted.
The proxy audit records only canonical status/content-type facts, byte counts,
hashes, and fixed booleans; it never records upstream reason/header values or
the credential/hash of the credential.

The P4A-2 live request-bound SSE parser and Codex JSONL cross-channel equality
remain mandatory after the child exits. Response quarantine is not permission
to treat the body as valid G2 evidence.

## Exact Failure Codes

The implementation may refine labels, but every failure maps to a fixed
non-secret `phase_04_*` code. Required distinguishable classes are:

- malformed request line/header;
- duplicate header;
- forbidden transfer encoding;
- missing/noncanonical/out-of-bounds content length;
- premature request EOF;
- immediate trailing request bytes;
- relay envelope magic/length/body invalid or incomplete;
- upstream status/content-type/encoding invalid;
- upstream transfer/content-length framing invalid, ambiguous, oversized, or
  inconsistent with the complete body;
- upstream metadata invalid or oversized;
- upstream body oversized or non-bytes;
- host credential present in provider metadata/body;
- response-envelope or release failure.

Raw exception text is never emitted or propagated outside the fixed-code
containment boundary. In particular, no provider-derived exception string,
status reason, header name/value, body fragment, or credential may be written
to stdout/stderr, a logger, a public exception, a child response, a capture
sink, an audit, or a durable error artifact. Internal failures are normalized
to fixed `phase_04_*` codes without `str(exc)` interpolation.

## Required Adversarial Matrix

Request side:

- surplus byte and complete second request already co-buffered beyond the
  declared frame, which must reject before bridge forwarding;
- separately segmented trailing byte after more than the former 50 ms window,
  which need not be detected but must not cross the closed request direction;
- exact request in one exact trusted relay envelope;
- real Unix socketpair probes with prior timeouts `None`, `0.0`, and positive,
  proving immediate return and exact timeout restoration on both empty and
  surplus paths;
- request whose client TCP connection remains open after the relay frames it;
- duplicate and case-varied duplicate `Content-Length`;
- missing, zero, signed, whitespace-padded, comma-separated, leading-zero,
  nonnumeric, overflow, and too-large `Content-Length`;
- any case variation of `Transfer-Encoding`;
- bare LF, NUL, obs-fold, malformed header, oversized header/body, and
  premature EOF;
- second TCP connection/retry.
- malformed, truncated, oversized, raw-HTTP-without-envelope, and duplicate
  relay envelopes.

Response side:

- complete credential in reason phrase, each selected header value, and body;
- credential split across every adjacent body chunk boundary;
- oversized reason/header collection/body;
- duplicate content type or content encoding;
- non-200, compressed, wrong-content-type, interrupted, and non-byte body;
- canonical positive declared length success; zero, declared length
  larger/smaller than the actual body, malformed/oversized length, unsupported
  transfer encoding, and transfer-encoding plus content-length ambiguity;
- status/header/body accessors that raise exceptions containing the exact
  credential or other provider-controlled text; only a fixed code may escape;
- assertions that stdout, stderr, logs, public exception text, audits, and
  durable error artifacts contain no provider-controlled metadata or
  credential on every failure path;
- assertion that bridge output and provider capture sink are empty on every
  pre-release failure;
- normal bounded response produces only the canonical head and exact body.
- malformed, truncated, oversized, and co-buffered duplicate trusted response
  envelopes publish zero child bytes; separately segmented later bridge bytes
  cannot enter a second release;
- child TCP failure after validated release begins maps to a fixed release
  error; all-or-none TCP delivery is not claimed.

## Evidence And Non-Claims

Primary evidence is the immutable red fixture bytes, pre/post replay records,
relay framing tests, focused/full Phase 4 tests, compile checks, and read-only
review. Request/response counts and latency are explanatory only.

No P4A-3 artifact may claim arbitrary future writes are detectable, provider
honesty, native-client compatibility, a successful provider call, G2,
authorization, product readiness, scientific correctness, or safe unsupervised
autonomy.
