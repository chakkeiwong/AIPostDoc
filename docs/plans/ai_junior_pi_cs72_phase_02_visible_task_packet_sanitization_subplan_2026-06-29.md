# CS72 Phase 02 Subplan: Visible Task Packet Sanitization

Date: 2026-06-29

Status:

```text
PHASE_02_COMPLETED_PASS_HANDOFF_TO_PHASE_03
```

## Phase Objective

Create a CS72 PR-01 task-packet layout that separates hidden benchmark metadata from visible model input
and validates that visible packets do not leak template/preflight/scaffold language unless intentionally
part of a leakage fixture.

## Entry Conditions Inherited From Previous Phase

- CS72 measurement contract is frozen for this version.
- The problem ledger identifies prompt/preflight leakage as a repair target.
- No CS72 model outputs have been observed.
- CS71 artifacts remain read-only evidence.

## Required Artifacts

- versioned CS72 task-packet directory under `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/cs72/`
- visible `task_packet.md` files separated from hidden metadata/manifests.
- `validate_cs72_task_packets.py` or equivalent local validator.
- leakage negative-control fixtures.
- `phase_02_local_checks.md`
- `phase_02_result.md`
- refreshed Phase 03 subplan.

## Required Checks, Tests, And Reviews

- Validate required condition directories exist for direct, strong prompt, skill checklist, reset memo, thin wrapper, and AI Junior PI blocked/product-runtime placeholder.
- Scan visible packets for forbidden scaffold terms such as `preflight`, `template`, `run_manifest_template`, `condition_manifest`, `scorecard`, and internal phase names unless the fixture is explicitly a leakage test.
- Verify hidden metadata remains available to runner/scorer but not embedded in visible prompts.
- Run existing CS71 unit tests to ensure no regression in frozen tools.
- Claude read-only review for task-packet boundary if bounded disclosure is authorized.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can CS72 present the PR-01 task without leaking internal benchmark scaffolding into model-visible input? |
| baseline/comparator | CS71 Phase 06 preflight templates and generated execution prompts. |
| primary criterion | Visible packets pass leakage validation and hidden metadata is separated into non-visible manifests. |
| veto diagnostics | Visible packet leaks internal scaffold terms; hidden metadata omitted; validator cannot distinguish intentional leakage fixtures; CS71 artifacts modified. |
| explanatory diagnostics | Leakage scan report and packet/metadata path inventory. |
| not concluded | Repaired scorer correctness, model performance, product capability, benchmark victory. |
| preserving artifact | Phase 02 result and validation report. |

## Forbidden Claims And Actions

- Do not execute model/API calls.
- Do not edit CS71 Phase 06 outputs.
- Do not hide answer keys in public visible packets.
- Do not claim leakage-free packets prove benchmark adequacy by themselves.

## Exact Next-Phase Handoff Conditions

Advance to Phase 03 only if:

- CS72 visible packets and hidden manifests exist;
- leakage validator passes;
- negative leakage fixtures fail for expected reasons;
- Phase 03 subplan names scorer fixtures that consume the sanitized packet format.

## Stop Conditions

Stop if visible task packets cannot be separated from hidden scoring metadata, if existing CS71 artifacts would
need retroactive edits, or if a human must decide to expose internal scaffold language intentionally.
