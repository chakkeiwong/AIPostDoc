# Phase 4A-2 Implementation Review Bundle

READ-ONLY REVIEW ONLY. Do not edit files, contact a provider/model/network,
run a packet freezer or treatment, create authorization artifacts, or touch
the audit-replicate lane.

## Objective

Review whether the P4A-2 implementation closes the reproduced provider-SSE
false passes under the reviewed exact schema/state contract without allowing a
diagnostic profile or provider bytes to certify live evidence.

## Bound Artifacts

- normative contract SHA-256:
  `98696b20a533387285a1ce625fb88a6a412d0641f4ef2974c6dc597ae75ca3bf`;
- subplan SHA-256:
  `0343eb8536fc7a14a6416b81b0c48a3dca77dd9367eb9dd9e60e039aadaf6013`;
- implementation module SHA-256:
  `9cac40886cfb5f1059a7a4d4444cbbcbe4c05c2c3f7dcce86aede1c70c923f84`;
- implementation tests SHA-256:
  `33d2f52d2f8478b512861dd131c939615cdfc188ef70700adf425951c0b10e47`;
- post-repair replay record:
  `phase4/phase_04a_02_post_repair_replay_record.json`;
- next subplan:
  `subplans/phase_04a_03_secret_safe_one_request_transport.md`.

## Local Evidence

- three immutable positives pass only at their stated scope;
- all five immutable exploit byte streams reject;
- generated matrix covers contiguous sequence, parent/child order, recursive
  unknown/actionable fields, duplicate decoded members, bounds, exact live
  response/usage projections, profile downgrade, and cross-channel mismatch;
- reasoning summary then content lifecycle passes; reverse family ordering
  rejects;
- both live parse call sites force `live_request_bound_v1`, supply the trusted
  deterministic request, and supply trusted JSONL/stored final message bytes;
- SSE-focused: `92 passed`;
- complete Phase 4 file: `159 passed in 3.05s`;
- Python compilation and `git diff --check`: pass;
- provider/model contacted: false.

## Evidence Contract

Primary criterion: the exact frozen false-pass bytes reject while frozen
positives and exact cross-channel equality pass. Any unknown/actionable field,
impossible lifecycle, sparse sequence, profile downgrade, request drift, or
cross-channel mismatch accepted is a veto.

## Review Questions

1. Is every accepted event, response, item, part, usage object, scalar, and
   transition exact and bounded?
2. Can any duplicate decoded member, nested actionable field, orphan child,
   premature parent completion, second message, late reasoning, sparse index,
   or trailing event still pass?
3. Can provider bytes select/downgrade the profile or can diagnostic acceptance
   be mistaken for live evidence?
4. Does the full live projection bind the reviewed request and cross-channel
   final message at both capture and replay call sites?
5. Does P4A-3 address the actual remaining header-secret and delayed-pipeline
   risks without relying on a quiet timeout or request counter?

## Non-Claims

No native-client compatibility, provider behavior, header secrecy, HTTP
framing, G2, authorization, product readiness, funding readiness, scientific
correctness, or unsupervised autonomy is concluded.

Findings first with severity and exact file/line references. End with exactly:

```text
VERDICT: AGREE
```

or:

```text
VERDICT: REVISE
```

## Final Independent Review Record

Reviewer: fresh Codex read-only reviewer `/root/p4a2_final_review`

Reviewed hashes:

- module: `9cac40886cfb5f1059a7a4d4444cbbcbe4c05c2c3f7dcce86aede1c70c923f84`;
- tests: `33d2f52d2f8478b512861dd131c939615cdfc188ef70700adf425951c0b10e47`;
- normative contract: `98696b20a533387285a1ce625fb88a6a412d0641f4ef2974c6dc597ae75ca3bf`;
- P4A-2 subplan: `0343eb8536fc7a14a6416b81b0c48a3dca77dd9367eb9dd9e60e039aadaf6013`;
- post-repair replay: `0483d632f97ae534f36bb09e6b747d76f11f62bc59186f6befe86b22b4879e46`;
- P4A-3 draft: `cc2eb49cadf3430347fcece79ba11d4445e082bee2ec1790964171fbc7b22f18`.

Exact final review:

> No material false pass or P4A-3 handoff contradiction found.
>
> The bound module and test hashes recheck exactly. The parser enforces
> explicit host-selected profiles, exact recursive schemas, sequential
> parent/child lifecycle, request-envelope and cross-channel reconciliation,
> and terminal EOF. Both live call sites use `live_request_bound_v1`. The
> replay record matches the reviewed hashes and scope, and P4A-3 preserves the
> no-provider/no-authorization boundary while targeting the remaining
> transport risks.
>
> Residual risk is intentionally deferred: native-client transport
> compatibility and provider drift remain unproven and fail closed in
> P4A-3/Phase 4B.
>
> `VERDICT: AGREE`

Review status: `AGREE`. Silence and the two earlier interrupted reviews were
not counted as acceptance.
