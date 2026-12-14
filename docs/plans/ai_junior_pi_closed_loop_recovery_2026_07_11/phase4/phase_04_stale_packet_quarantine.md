# Phase 4 Historical Packet Quarantine

Date: 2026-07-11

Status: `STALE_STRUCTURALLY_INVALID_NON_AUTHORIZING`

The preserved historical packet at
`phase4/phase_04_authorization_packet.json` has SHA-256:

```text
fc257f09ae6a285f9146a71a3ec2981f05f7d1791fc643d97276bb1c7a6973cb
```

The current `validate_live_authorization_packet` implementation rejects it with
`phase_04_authorization_packet_fields_mismatch`. Its paired authorization
request and validation record are therefore historical invalid evidence only.

They cannot authorize Phase 4B, cannot be repaired in place, and cannot be
combined with prior generic approval. A future authorization surface may be
created only by the exact freezer command after P4A local acceptance and must
receive a new read-only review and a new exact human authorization line bound
to that packet's SHA-256.

At quarantine time the live authorization file, durable attempt record,
capture directory, and current-core directory were all absent. No provider or
model was contacted.
