# Phase 4A-0 Subplan: Failed-Audit Baseline And Stale-Packet Quarantine

Date: 2026-07-11

Status: `EXECUTED_LOCAL_CONTROL_GATE`

## Phase Objective

Make the reproduced Phase 4 false passes and the invalid historical packet an
explicit fail-closed baseline before any repair code changes.

## Entry Conditions

- G1 is accepted at SHA-256
  `ab6fe977a6bb2d905947de9dcd2c6dff57c8830e6f5c8c648234ddbce086a4de`.
- No Phase 4 authorization, attempt, capture, or current-core artifact exists.
- The latest read-only implementation review returned `BLOCK` against the
  exact file hashes recorded in the result.
- Phase 4B has no human authorization.

## Required Artifacts

- this subplan;
- `results/phase_04a_00_failed_audit_quarantine_result.md`;
- `phase4/phase_04_stale_packet_quarantine.md`;
- refreshed master program, visible runbook, and execution ledger;
- the P4A-1 just-in-time subplan.

## Required Checks And Review

- AI Junior PI mission-control validator and milestone snapshot;
- exact absence checks for authorization, attempt, capture, and current-core;
- SHA-256 capture for the reviewed implementation and stale packet;
- direct current-schema validation of the stale packet must fail;
- local skeptical audit of the next subplan.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Is the repair lane anchored to the actual blocked implementation while every prior packet remains non-authorizing? |
| Baseline | reviewed Phase 4 implementation plus historical packet `fc257f09...` |
| Primary criterion | exact reviewed hashes are recorded, live artifacts are absent, and current validation rejects the historical packet |
| Vetoes | live authorization/attempt/capture artifact, packet accepted as current, missing reviewed hash, or Phase 4B execution |
| Explanatory only | structural mission-control acceptance and prior focused test count |
| Not concluded | Phase 4A correctness, G2, provider/model availability, product readiness, or authorization |
| Artifact | quarantine note and phase result |

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| preserve stale packet bytes | forensic evidence discipline | retains the exact invalid surface without pretending it is current | a reader mistakes preservation for validity | direct validator failure plus quarantine label | reviewed control choice |
| latest reviewed hashes as baseline | final read-only review | prevents repairing an earlier moving snapshot | concurrent changes invalidate findings | rehash before the first edit | reviewed baseline |
| keep mission control at Phase 3 during repair | fail-closed state | avoids prematurely certifying P4A | live frontier understates local work | ledger records P4A work separately | reviewed temporary state |

## Forbidden Claims And Actions

- Do not modify, regenerate, or authorize the stale packet.
- Do not create a user authorization, attempt, capture, or current-core path.
- Do not contact Claude, Codex provider/model, OpenAI API, or any other model.
- Do not call `scripts/phase4_authorized_treatment.py`.
- Do not claim Phase 4A acceptance or G2.

## Exact Handoff Conditions

Advance to P4A-1 only when all required artifacts exist, the historical packet
fails current validation, all live paths are absent, and the next subplan has a
skeptical audit with deterministic JSONL exploit reproductions.

## Stop Conditions

- any live Phase 4 artifact appears;
- a reviewed lane file changes concurrently before its baseline is recorded;
- current validation accepts the historical packet;
- continuing would require provider/model or human authorization.
