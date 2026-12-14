# Phase 5C Public Metadata Discovery Authorization Request

Date: 2026-07-13

Status: `FROZEN_PENDING_FRESH_REVIEW_AND_EXACT_HUMAN_AUTHORIZATION`

## Bound Packet

- Packet manifest: SHA-256
  `68579a71129dbf68c1d927385a7116828e8d330353126a43a7147b39163a60b2`,
  3834 bytes.
- Source-discovery contract: SHA-256
  `f1c8889f76427d367780b18aeb55469289ea94b37fbe081f069ab0b96dabb408`.
- Fixed fail-closed runner: SHA-256
  `7df192a4f95e404d01a81e5825d106c0f2ce09e3bc56157f5bc166e343dfc666`.
- Preauthorization/set-level validator: SHA-256
  `5b04e7d0c11d1a5f1c3e802eb66b969e81e8e581f44180aed78014a5371b52c1`.
- Access-record schema: SHA-256
  `76765d0ac7a33dc3f2fbf0e80eb23c39fd166e4879d20377eee8daaf0c5f40ef`.
- Authorization-record schema: SHA-256
  `a88aa8840faa281c2dfd4e489bb64f3ad1c49c324f428da9824ea3ea0c3ec001`.
- Exact inventory schema: SHA-256
  `8b2e455767a2e7520886037660babc01c45438c7c2c801d9922ab8a643bb2400`.
- Exact run-manifest schema: SHA-256
  `aa299dfe39ae39729953662594c96fc8c5e476a2cf519aa2afdb97ab81b693b2`.
- Mutation tests: SHA-256
  `16b90c6e9efe872ebf1c42341bd2ff0701da5ca03d90be59d726bc865d95700f`.

## Requested Action

Permit one foreground root-controlled execution of the fixed runner. It will
perform exactly the 16 frozen generic metadata queries, sequentially and in
ledger order, using HTTPS `GET` only against exactly:

```text
api.openalex.org
api.crossref.org
api.github.com
```

The runner constructs every URL from frozen strings and parameters. It resolves
the exact host, rejects any non-global address, pins the connection to one
resolved IP, verifies TLS for the original hostname, permits no redirect and no
retry, accepts only strict UTF-8 JSON with `identity` content encoding, permits
at most 2,097,152 observed bytes per response and 16,777,216 observed bytes in
total, uses a 45-second request timeout and 900-second process deadline, and
stops on the first failed or out-of-contract request.

The only external disclosure is the 16 generic query strings, fixed query
parameters, fixed `User-Agent`/`Accept` headers, and ordinary DNS/TLS/HTTP
metadata. Repository files, hashes, paths, task/evaluator/condition/scorer
bytes, credentials, cookies, private identifiers, and conversation content do
not leave the machine.

The only allowed retained outputs are the 16 raw metadata JSON responses,
their access records, a run manifest, a non-selecting discovery inventory, and
a validation result under the fixed run root. This action downloads no paper,
appendix, code, repository file, or other discovered source bytes. It performs
no candidate classification, primary/reserve choice, family allocation, source
selection, task construction, evaluator-anchor creation, custody operation,
model action, score, or adjudication.

Before the first request, the exact authorization line must be stored in the
authorization-record schema and must bind this request, the packet manifest,
and the source-discovery contract. The authorization file must predate run-root
creation. The runner stops after a set-level validated non-selecting metadata
inventory. The next possible frontier is local freeze of the enumerated
development-exclusion corpus and review of metadata, not source capture or task
construction.

## Literal Authorization Form

The only actionable authorization is this exact one-line form:

```text
Authorize Phase 5C source-discovery packet 68579a71129dbf68c1d927385a7116828e8d330353126a43a7147b39163a60b2 with contract f1c8889f76427d367780b18aeb55469289ea94b37fbe081f069ab0b96dabb408 and runner 7df192a4f95e404d01a81e5825d106c0f2ce09e3bc56157f5bc166e343dfc666: permit one foreground root-controlled run of exactly the 16 frozen public metadata queries, in order, under every host, DNS/IP, TLS, method, redirect, retry, request, time, byte, media, encoding, destination, chronology, disclosure, credential, stop, evidence, and non-claim term in that packet; source_capture_authorized=false, source_selection_authorized=false, task_construction_authorized=false, evaluator_anchor_creation_authorized=false, custody_operation_authorized=false, and every constructor, reviewer, evaluator, condition, and model-action count remains zero; stop after the validated non-selecting source-discovery inventory or at the first packet stop condition.
```

The line is supervisor-attested, not cryptographic human identity proof. Until
it is supplied exactly after fresh review, metadata discovery remains
unauthorized and the authorization/run paths must remain absent.

## Non-Claims

This request is not authorization, not source capture or selection, not source
novelty/correctness evidence, not task construction, not held-out status, not
evaluator custody, not model execution, not `F2` or `F6`, not G3/G4, and not
comparative, product, funding, or scientific evidence.
