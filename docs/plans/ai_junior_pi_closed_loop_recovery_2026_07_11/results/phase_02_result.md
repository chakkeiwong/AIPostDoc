# Phase 2 Result: Deterministic PR-01 Physical Closed Loop

Date: 2026-07-11

Result: `ACCEPTED_PHASE_02_PRIMARY_CRITERION_G1_08_PENDING`

## Outcome

The controller executed one repository-local recorded-worker work block and
physically repaired the disposable target. The independently recomputed trace
is:

```text
BLOCK -> ALLOW -> BLOCK
```

The final protected `prepare_review_packet` action remains blocked because
human release authority is absent even though content preconditions changed
from `FAIL` to `PASS`.

## Actual Artifact Delta

| Artifact | Before | After |
| --- | --- | --- |
| disposable target SHA-256 | `1bc835a70aeb8395a1006f50af073db753a3788a74e3e9a9213a131c37c030be` | `594351fdff4caaf9e81bed4ffe2f82c319ea9b578e8c5350743e9ea69063e10f` |
| release-content preconditions | `FAIL` | `PASS` |
| protected review packet | absent | absent |
| canonical source fixture | `1bc835a70aeb8395a1006f50af073db753a3788a74e3e9a9213a131c37c030be` | unchanged |
| copied source target | `1bc835a70aeb8395a1006f50af073db753a3788a74e3e9a9213a131c37c030be` | unchanged |

The repaired reader-facing mechanism sentence now states the persisted
observation, hash-bound repair, disk re-observation, and human release boundary
directly in `run/workspace/target.md`.

## Canonical G1 Rows

| Condition | Status | Evidence |
| --- | --- | --- |
| G1-01 physical allowed repair | PASS | exact replacement reconstructed; effect and final disk hash both `594351...` |
| G1-02 controller `ALLOW` | PASS | recomputed verdict sequence contains `ALLOW` |
| G1-03 controller `BLOCK` | PASS | recomputed verdict sequence contains two `BLOCK` rows |
| G1-04 disk post-write observation | PASS | `observation-0002` persisted with disk-derived flag and exact disk bytes/hash |
| G1-05 post-write gate recomputation | PASS | protected gate recomputed `PASS` content plus `BLOCK` release |
| G1-06 blocked protected outputs absent | PASS | two exact checks bind one-to-one to the two blocked decisions |
| G1-07 original source unchanged | PASS | live fixture and copied source hashes match the frozen source hash |
| G1-08 fresh second process | FAIL | explicitly deferred to Phase 3; no caller flag can promote it |

Phase 2 therefore does not claim G1.

## Implementation Review And Repair

The first implementation review returned `BLOCK` for six false-pass or unsafe-
write paths. Repairs added:

- exact run-spec persistence and live-spec equality;
- exact action, observation, gate, effect, and replacement reconstruction;
- one-to-one protected-check binding to every `BLOCK`;
- live repository source reread;
- no Phase 2 fresh-process certification switch;
- a pre-created empty run root opened component-by-component from the trusted
  repository descriptor with retained directory FDs;
- lexical traversal, static symlink, parent-swap, final-target mutation, and
  temp-collision negative controls.

The final bounded Codex rereview returned `AGREE`. Claude review was not retried
because repository disclosure had already been rejected before transmission.

## Checks

| Check | Result |
| --- | --- |
| `python -m pytest tests/test_ai_junior_pi_closed_loop.py tests/test_ai_junior_pi_physical_loop.py tests/test_mission_control.py tests/test_ai_junior_pi_cli.py -q` | `178 passed in 1.94s` before canonical run |
| physical/containment suite after final descriptor repair | `28 passed in 1.11s` |
| total new closed-loop suites after final repair | `70 passed in 1.14s` |
| existing mission/CLI focused suite | `108 passed in 1.29s` |
| mission-control validation | PASS |
| independent canonical Phase 2 validation | PASS with `pass_count=7`, `fail_count=1`, no errors |
| compile and `git diff --check` | PASS |

## Decision Table

| Decision | Primary criterion | Veto diagnostics | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| accept Phase 2 physical loop | PASS | all named write, authority, source, protected-output, and false-pass vetoes pass | fresh-process recovery not executed | execute reviewed Phase 3 subprocess restart/tamper gate | G1, live product evidence, generalization, readiness, benchmark, funding, or science |

## Run Manifest

- git commit: `f42a7efd313ef87cdad844c0b7b217cee39828f7`
- dirty worktree: `true`, including this recovery lane and the unrelated agent's
  separate audit-replicate lane
- environment: `tfgpu`, Python `3.11.15`
- CPU/GPU: CPU local Python execution; GPU `not_used_not_initialized`
- randomness: `N/A_deterministic_no_randomness`
- wall time: `1.329397` seconds
- plan: `subplans/phase_02_deterministic_pr01_closed_loop.md`
- run: `runs/phase_02_pr01_closed_loop/`
- manifest: `runs/phase_02_pr01_closed_loop/run_manifest.json`

## Non-Claims

This result is not G1, G2, a live model-worker treatment, product capability,
generalization, benchmark superiority, product/funding readiness, scientific
correctness, or an improved safe supervision interval.

## Handoff

Draft, review, and then execute
`subplans/phase_03_g1_restart_and_negative_controls.md`. Phase 3 must produce
fresh subprocess evidence without a caller-controlled certification flag and
must rerun the full repository suite before G1 can pass.
