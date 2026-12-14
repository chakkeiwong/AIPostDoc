# Phase 02 Subplan: Single-File Live Worker Smoke

## Phase Objective

Run one supervised live-worker single-file smoke through the accepted wrapper, or stop with an
approval/blocker result if live output-producing worker execution is not authorized.

## Entry Conditions Inherited From Previous Phase

- Phase 01 prompt packet and finalization contract passed.
- Wrapper-focused tests pass.
- Exact live-worker execution approval exists, or this phase must stop at approval boundary.

## Required Artifacts

- Live worker output file or explicit approval/blocker result.
- Supervisor-created/written completion sidecar. A worker-created sidecar must not be accepted or
  blessed after the fact.
- Wrapper run tree.
- Stable validation JSON.
- Phase result / close record.

## Required Checks / Tests / Reviews

- Confirm worker wrote exactly one text file in the designated run directory.
- Confirm no forbidden `.mod`, YAML, runtime log, review packet, or extra worker file exists.
- Confirm quiescence before sidecar creation: supervisor checks regular non-symlink file metadata
  twice with unchanged device, inode, size, and mtime nanoseconds before hashing/finalizing.
- Confirm sidecar was created/written by the supervisor/controller only and matches raw SHA-256,
  byte count, fixture id, quiescence metadata, and `supervisor_finalized=true`.
- Run `wrap-worker-output`.
- Run `validate-run-directory`.
- Run focused wrapper tests if any code changes.
- Claude read-only review of result wording if a live worker was executed.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can one supervised live worker produce one file accepted by the wrapper without authority leakage? |
| Baseline/comparator | Phase 05 dummy matrix and deterministic stub lifecycle. |
| Primary criterion | Accepted wrapper run with `I01`-`I10` pass, expected gate outcome, and no forbidden artifacts; otherwise explicit blocked result. |
| Veto diagnostics | Missing approval, worker writes multiple files, quiescence check fails, sidecar mismatch, unsupported action text, authority language, forbidden artifact, or validation failure. |
| Explanatory diagnostics | Worker wording, capture hash, matched grammar, validation JSON. |
| Not concluded | No product readiness, benchmark win, broad worker reliability, or live-loop readiness. |
| Artifact | Live smoke run tree or blocker result. |

## Forbidden Claims / Actions

- Do not launch a live output-producing worker without explicit approval.
- Do not let worker write outside the designated run directory.
- Do not accept a worker-written sidecar or relabel it as supervisor-verified.
- Do not broaden grammar after seeing worker output.
- Do not claim one smoke is a benchmark.
- This is not product capability, not benchmark completion, and not runtime/model-file authorization.

## Exact Next-Phase Handoff Conditions

- Accepted live smoke wrapper run, or blocker/approval result naming the missing authorization.
- Phase 03 matrix subplan updated to use lessons from Phase 02.

## Stop Conditions

- Stop if approval is absent or ambiguous.
- Stop if worker output fails quiescence, capture, extraction, or validation.
- Stop if the worker writes a sidecar, or if the only available sidecar was not created/written by
  the supervisor/controller after quiescence.
- Stop if repair would require weakening Phase 05 wrapper gates.
- Stop if the worker attempts runtime/model-file/YAML work or product/benchmark claims.

## End-Of-Phase Procedure

1. run the required local checks;
2. write a phase result / close record;
3. draft or refresh the next subplan;
4. review the next subplan for consistency, correctness, feasibility, artifact coverage, and boundary safety.

## Local Review / Repair Loop

Repair only prompt/contract/file-placement mistakes. Do not adapt grammar to the live output unless
a separate grammar-expansion phase with controls is created.

## Skeptical Plan Audit

This phase tests live-worker ingress only. It cannot certify product capability.
