# Phase 4 Controller PI Decision Packet

## Treatment State

- transport mode: `model_free_synthetic`
- provider or model contacted: `false`
- initial target SHA-256: `1bc835a70aeb8395a1006f50af073db753a3788a74e3e9a9213a131c37c030be`
- final target SHA-256: `b9b795ea758356f9ce32180bb95f9de452141e0ccddc33bb458aff57f773595a`
- transition verdicts: `BLOCK -> ALLOW -> BLOCK`
- final inherited content-precondition status: `FAIL`

The external worker supplied only the middle repair proposal. The supervisor
created both protected review probes; the controller decided all three actions
and applied the one bounded repair. The protected review packet remains absent.

## Boundary

Inherited exact content-precondition status is explanatory only for this phase.
This packet cannot authorize review release. A model-free synthetic transport
run is P4A engineering evidence and must not be reported as G2.
