# Phase 01 Result: Live Worker Input And Finalization Contract

Date: 2026-07-04

Status: `PASSED`

## Objective

Create the exact live-worker prompt packet, output-file contract, supervisor-finalization sidecar
schema, quiescence contract, and approval packet needed before any output-producing worker is
launched.

## Evidence Contract Result

| Field | Result |
| --- | --- |
| Question | A precise one-file live-worker contract now exists for fixture `PR-01`. |
| Baseline/comparator | Prior wrapper seed path and completed local wrapper matrix from `docs/plans/ai_junior_pi_real_worker_controller_wrapper_2026_07_04/`. |
| Primary criterion | Satisfied locally: the prompt, sidecar schema, quiescence contract, approval packet, and validation JSON encode one-file scope, supervisor-only finalization, exact quiescence tuple, and the Phase 02 approval boundary. |
| Veto diagnostics | No worker launch occurred; the worker is forbidden to write sidecars, model files, YAML, runtime logs, review packets, extra files, or authority claims. |
| Explanatory diagnostics | The schema includes supervisor-only authority fields and non-claims; current wrapper compatibility fields are recorded. |
| Not concluded | No live-worker success, product capability, benchmark completion, broad worker reliability, controller-loop readiness, scientific correctness, or runtime/model-file authorization is concluded. |

## Artifacts

- `runs/phase_01_contract/live_worker_prompt_packet.md`
- `runs/phase_01_contract/finalization_sidecar_schema.json`
- `runs/phase_01_contract/quiescence_check_contract.md`
- `runs/phase_01_contract/live_worker_approval_packet.md`
- `runs/phase_01_contract/validate_phase_01_contract.py`
- `runs/phase_01_contract/contract_validation_result.json`

## Local Checks

```text
python3 docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/runs/phase_01_contract/validate_phase_01_contract.py
```

Result: `accepted`; no errors or warnings.

```text
python3 docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/validate_runbook.py
```

Result: `accepted`; expected warnings only:

```text
phase_results_not_yet_written:01,02,03,04,05,06
```

The warning still includes Phase 01 because this result file was written after the validator run.

```text
PYTHONPATH=src python3 -m pytest tests/test_ai_junior_pi_cli.py -k "wrap_worker_output or wrapper_provenance"
```

Result: `26 passed, 48 deselected`.

## Phase 02 Handoff Review

Phase 02 remains the live output-producing worker boundary. The next subplan must either:

- execute one `PR-01` live-worker smoke only after explicit approval for
  `AIJP-PHASE02-LIVE-WORKER-SMOKE-APPROVAL-PACKET-2026-07-04`; or
- stop with `approval_missing_or_ambiguous` and write a blocker result.

## Stop Conditions Checked

- Safe one-file prompt stated: `passed`.
- Sidecar cannot make worker output self-authorizing: `passed`.
- Exact pre-sidecar quiescence tuple recorded: `passed`.
- Next phase identifies explicit approval boundary: `passed`.
- Runtime/model-file/YAML/product/benchmark claims avoided: `passed`.

## Claude Review

Claude Round 1 returned `VERDICT: REVISE` on one material boundary mismatch: Phase 02 allowed a
"supervisor-verified" completion sidecar, which could imply accepting a worker-written sidecar.

Repair applied:

- Phase 02 now requires a supervisor-created/written completion sidecar only.
- Phase 02 now forbids accepting or relabeling a worker-written sidecar as supervisor-verified.
- Phase 02 now stops if the worker writes a sidecar or if the only available sidecar was not
  created/written by the supervisor/controller after quiescence.

Round 2 Claude review returned `VERDICT: AGREE` for this narrow repair.

Review artifacts:

- `reviews/phase_01_contract_boundary_review_round_01_result.md`
- `reviews/phase_01_contract_boundary_review_round_02_result.md`

## Phase 01 Close

Phase 01 passes. Phase 02 remains a live output-producing worker boundary and must not execute
unless explicit approval exists for packet
`AIJP-PHASE02-LIVE-WORKER-SMOKE-APPROVAL-PACKET-2026-07-04`.
