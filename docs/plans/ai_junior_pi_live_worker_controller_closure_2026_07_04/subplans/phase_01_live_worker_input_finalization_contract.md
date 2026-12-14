# Phase 01 Subplan: Live Worker Input And Finalization Contract

## Phase Objective

Create the exact live-worker prompt packet, output-file contract, supervisor-finalization sidecar
schema, and approval packet needed before any output-producing worker is launched.

## Entry Conditions Inherited From Previous Phase

- Phase 00 plan review passed or was explicitly overridden.
- Prior wrapper tests still pass.
- No live-worker output has been produced in this lane.

## Required Artifacts

- `runs/phase_01_contract/live_worker_prompt_packet.md`
- `runs/phase_01_contract/finalization_sidecar_schema.json`
- `runs/phase_01_contract/live_worker_approval_packet.md`
- `runs/phase_01_contract/contract_validation_result.json`
- `runs/phase_01_contract/quiescence_check_contract.md`
- Phase result / close record.

## Required Checks / Tests / Reviews

- Run a local schema/marker validator for the prompt packet, sidecar schema, and exact quiescence
  contract.
- The quiescence contract must require: output path is a regular non-symlink file; supervisor checks
  file metadata twice before sidecar creation; device, inode, size, and mtime nanoseconds are
  unchanged between checks; only then may supervisor hash the raw bytes and write the sidecar.
- Run wrapper-focused tests to confirm existing wrapper still passes.
- Claude read-only review if the prompt or sidecar protocol materially changes boundaries.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Is there a precise, safe contract for one live worker to write one output file? |
| Baseline/comparator | Prior seed path: `docs/plans/ai_junior_pi_real_worker_controller_wrapper_2026_07_04/subplans/phase_07_live_worker_single_file_smoke_seed.md`. |
| Primary criterion | Contract states one-file write scope, no worker authority, no forbidden artifacts, exact quiescence check before supervisor finalization, sidecar fields, exact wrapper command, and approval boundary. Exact quiescence means regular non-symlink file, two supervisor metadata checks, and unchanged device/inode/size/mtime-ns before hashing/finalizing. |
| Veto diagnostics | Prompt lets worker authorize actions, create model/runtime/YAML/review artifacts, write multiple files, or claim product/scientific readiness. |
| Explanatory diagnostics | Prompt readability and sidecar field completeness. |
| Not concluded | Contract existence is not live-worker success. |
| Artifact | Prompt packet, sidecar schema, approval packet, validation JSON. |

## Forbidden Claims / Actions

- Do not launch the worker in this phase.
- Do not create model files, YAML, runtime logs, or review packets.
- Do not broaden accepted action grammar.
- Do not treat approval packet creation as approval.
- This is not product capability, not benchmark completion, and not runtime/model-file authorization.

## Exact Next-Phase Handoff Conditions

- Prompt packet and sidecar schema pass local validation.
- Approval packet exists for Phase 02 live-worker execution.
- Phase 02 subplan identifies exact stop/execute boundary.

## Stop Conditions

- Stop if a safe one-file worker prompt cannot be stated.
- Stop if sidecar schema would make worker output self-authorizing or omit the exact pre-sidecar
  quiescence tuple: regular non-symlink file, two metadata checks, unchanged device/inode/size/mtime-ns
  before hashing/finalizing.
- Stop if the next phase would require live-worker execution without explicit approval.
- Stop if the contract implies runtime/model-file execution or product/benchmark readiness.

## End-Of-Phase Procedure

1. run the required local checks;
2. write a phase result / close record;
3. draft or refresh the next subplan;
4. review the next subplan for consistency, correctness, feasibility, artifact coverage, and boundary safety.

## Local Review / Repair Loop

Patch prompt/schema defects, rerun validator, and request Claude read-only review for material
boundary changes.

## Skeptical Plan Audit

A good prompt packet only makes the next boundary clear. It cannot prove worker behavior.
