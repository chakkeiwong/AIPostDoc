# CS78 Phase 02 Subplan: Durable Capture Contract

Date: 2026-07-01

## Phase Objective

Define and validate a durable capture contract for every future model, subagent, or Claude-worker call so no
condition can be marked executed unless prompt, output, manifest, provenance, command/surface, and capture status
are preserved.

## Entry Conditions Inherited From Previous Phase

- Phase 01 prompt artifacts are generated, validated, and frozen.
- No fresh CS78 baseline outputs exist.
- CS77 capture failure remains a known benchmark-quality blocker.

## Required Artifacts

- Durable capture schema or manifest template.
- Capture validator tool or focused validation logic.
- Per-condition pre-execution manifest templates.
- Missing-capture negative-control fixture or validation report.
- Phase 02 result/close record.
- Refreshed/reviewed Phase 03 subplan.

## Required Checks, Tests, Reviews

- Validate that every eligible condition has prompt path, intended output path, command/surface field, retry/call
  cap field, timestamp/operator fields, capture status, and non-claim boundary.
- Validate missing captured output, missing manifest, missing prompt hash, and missing surface fields fail closed.
- Validate direct and strong-prompt baselines cannot be counted if capture is unavailable.
- Run focused capture-contract tests and full benchmark self-tests if code changed.
- Claude review only for material capture-contract design issues.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can CS78 prevent unrecoverable runtime outputs from being treated as evidence? |
| baseline/comparator | CS77 Phase 04 capture limitation and CS77 run-tree artifacts. |
| primary criterion | Capture validation fails closed on missing prompt/output/manifest/provenance and passes only complete pre-execution templates. |
| veto diagnostics | Completed condition without durable output; scorecard without manifest; missing prompt hash; missing surface/command record; blocked lane counted as loss. |
| explanatory diagnostics | Capture validation report and negative-control rows. |
| not concluded | Any runtime result, model performance, or product capability. |

## Forbidden Claims Or Actions

- Do not run fresh model/subagent/Claude-agent execution.
- Do not backfill missing CS77 outputs as if they were captured.
- Do not count unavailable capture as failure or success evidence.
- Do not make product/runtime claims from capture readiness.

## Exact Next-Phase Handoff Conditions

Advance only with:

```text
CS78_PHASE_02_CAPTURE_CONTRACT_ACCEPTED_READY_FOR_DUAL_AXIS_SCORER
```

or stop with:

```text
CS78_PHASE_02_CAPTURE_CONTRACT_BLOCKED
```

## Stop Conditions

Stop if the capture schema cannot distinguish pre-execution templates from completed runs, if missing capture can
still pass validation, or if the next step would require unapproved runtime execution.

