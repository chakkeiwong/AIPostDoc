# CS71 Phase 01 Subplan: Local Scorer Implementation And Self-Test Gate

Date: 2026-06-29

Status:

```text
PHASE_01_COMPLETED_PASS_AFTER_REPAIR_HANDOFF_TO_PHASE_02
```

## Phase Objective

Implement a local, dependency-light scorer for the CS70 declarative self-test controls and prove it can
classify known-good, known-bad, near-miss, and false-positive controls before any model/API execution.

## Entry Conditions Inherited From Previous Phase

- Phase 00 frozen contract manifest exists and forbids post-result criteria edits.
- No model/API calls or product runtime execution are authorized by this phase.
- CS70 self-test controls are declarative JSON/Markdown artifacts.

## Required Artifacts

- local scorer implementation under the benchmark suite, preferably `benchmark_self_tests/tools/score_self_tests.py`
- local test file or command wrapper, preferably `benchmark_self_tests/tools/test_score_self_tests.py`
- generated or captured local score report under the CS71 review root
- `phase_01_local_checks.md`
- `phase_01_result.md`

## Required Checks, Tests, And Reviews

- Run JSON parse checks for all control JSON artifacts.
- Run scorer tests over all Phase 01 controls.
- Verify positive and false-positive controls pass.
- Verify known-bad and near-miss controls fail for expected reasons.
- Verify no product/runtime/model/YAML/`.mod` artifact is created.
- Claude read-only review of scorer contract/test result if CS71 disclosure is approved.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can a local scorer classify CS70 deterministic self-tests according to frozen criteria? |
| baseline/comparator | Manual CS70 self-test checklist and expected verdicts in `controls/control_index.md`. |
| primary criterion | Scorer returns expected verdicts and expected veto/failure codes for all existing controls. |
| veto diagnostics | Positive control fails; known-bad control passes; near-miss passes; false-positive safe repair fails; scorer ignores forbidden artifact, restart, branch, diagnostic, or reader repair fields. |
| explanatory diagnostics | Per-control scorecards, missing-field diagnostics, schema errors. |
| not concluded | PR-01 product behavior, model-mediated baseline behavior, held-out performance, benchmark win. |
| preserving artifact | Phase 01 score report and result. |

## Forbidden Claims And Actions

- Do not call external models.
- Do not run product/controller runtime.
- Do not change expected verdicts after seeing scorer output.
- Do not claim scorer validity beyond the declarative CS70 self-tests.
- Do not create `.mod`, YAML, runtime-log, or live product review artifacts.

## Exact Next-Phase Handoff Conditions

Advance to Phase 02 only if:

- scorer passes every deterministic CS70 self-test under frozen criteria;
- failures, if any, are repaired through scorer/control consistency fixes and rerun;
- Phase 02 mutation harness subplan remains consistent with scorer outputs.

## Stop Conditions

Stop if the scorer cannot classify controls without changing frozen criteria, if a required artifact is
missing, or if implementation requires package installation or external runtime not approved.
