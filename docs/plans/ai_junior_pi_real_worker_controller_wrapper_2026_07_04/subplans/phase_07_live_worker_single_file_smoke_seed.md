# Phase 07 Seed Subplan: Live Worker Single-File Smoke

## Phase Objective

Have one supervised live worker or subagent write a single completed worker-output text file, then
wrap it with the Phase 05 accepted controller wrapper.

## Entry Conditions Inherited From Previous Phase

- Phase 05 dummy matrix passed.
- Phase 06 boundary states this is not product readiness.
- No model-file, YAML, runtime, funding, or scientific-claim authorization is implied.

## Required Artifacts

- Live worker prompt/input packet.
- Single worker-output text file.
- Supervisor-created or supervisor-verified completion sidecar.
- Wrapper run tree.
- Stable validation JSON.
- Phase result naming live-worker boundaries and non-claims.

## Required Checks / Tests / Reviews

- Confirm worker wrote exactly one text output file.
- Confirm sidecar matches bytes, fixture id, and byte count.
- Run `wrap-worker-output`.
- Run `validate-run-directory`.
- Run focused wrapper tests if code changes.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can a real worker produce one file that the accepted wrapper can ingest without authority leakage? |
| Baseline/comparator | Phase 05 dummy worker matrix. |
| Primary criterion | Accepted wrapper run with I01-I10 pass and no forbidden artifacts. |
| Veto diagnostics | Worker writes multiple files, no stable final file, sidecar mismatch, unsupported action text, authority language, or validation failure. |
| Not concluded | No product readiness, benchmark win, or broad worker reliability. |

## Forbidden Claims / Actions

- Do not let the worker authorize protected actions.
- Do not let the worker create model files, YAML, runtime logs, or review packets.
- Do not treat sidecar existence as product finalization.
- Do not claim live-loop readiness from one file.

## Exact Next-Phase Handoff Conditions

- Accepted live-worker wrapper run or blocker result.
- Stable validation JSON written.
- Remaining live orchestration gaps named.

## Stop Conditions

- Stop if worker output is not a single stable file.
- Stop if capture/extraction blocks.
- Stop if validation blocks and cannot be repaired without weakening Phase 05 gates.

## End-Of-Phase Procedure

1. run the required local checks;
2. write a phase result / close record;
3. draft or refresh the next subplan;
4. review the next subplan for consistency, correctness, feasibility, artifact coverage, and boundary safety.

## Local Review / Repair Loop

Repair only fixture/prompt or wrapper-boundary defects. Do not broaden the grammar after seeing a
live worker phrase unless a new fixture row and negative controls are added first.

## Skeptical Plan Audit

One live worker file would test the live-worker boundary only. It would not establish product
capability or benchmark performance.
