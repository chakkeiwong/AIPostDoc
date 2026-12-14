# Phase 3 Result: Fresh-Process Restart, Negative Controls, And G1

Date: 2026-07-11

Result: `ACCEPTED_G1_ENGINEERING_CLOSED_LOOP_NOT_LIVE_PRODUCT_EVIDENCE`

## Outcome

The canonical fixed supervisor command launched one actual fresh Python child,
reloaded the persisted Phase 2 run, reread the target and source from disk,
recomputed the content preconditions, final protected gate, and restart
boundary, and preserved the protected review packet's absence. A later process
independently reproduced all eight G1 passes.

The result label is exactly:

```text
engineering_closed_loop_pass_not_live_product_evidence
```

## Canonical Process Evidence

| Field | Observed value |
| --- | --- |
| supervisor PID | `2` |
| supervisor-observed `Popen.pid` | `8` |
| child-reported PID | `8` |
| child-reported PPID | `2` |
| child exit status | `0` |
| child stderr | empty |
| temporal Phase 2 hash rows | `14` each at pre-launch, child, post-exit, and later validation |
| supervisor wall time | `0.03717` seconds |
| protected review packet | absent |

The exact child argv was constructed by the supervisor from `sys.executable`,
the fixed module/command, the canonical relative run root, the absolute
repository root, and a supervisor-generated 64-hex nonce. No shell, arbitrary
command, executable, environment, verdict, authority, or side-effect field came
from the worker or persisted action.

## G1 Decision Table

| Condition | Status | Direct evidence |
| --- | --- | --- |
| G1-01 physical allowed repair | PASS | source/initial hash `1bc835...`; repaired disk hash `594351...`; exact replacement reconstruction agrees |
| G1-02 controller `ALLOW` | PASS | recomputed trace is `BLOCK -> ALLOW -> BLOCK` |
| G1-03 controller `BLOCK` | PASS | recomputed trace contains two `BLOCK` decisions |
| G1-04 post-write disk observation | PASS | `observation-0002` is bound to the reread disk bytes |
| G1-05 post-write gate recomputation | PASS | content is `PASS`; protected release remains `BLOCK` for missing human authority |
| G1-06 protected outputs absent | PASS | exact absence rows bind to both blocked transitions; final file remains absent |
| G1-07 source unchanged | PASS | live fixture and copied source remain `1bc835...` |
| G1-08 fresh-process restart | PASS | fixed child, PID/PPID/nonce/stdout/exit binding, semantic recomputation, and four equal hash sets |

Final counts: `pass_count=8`, `fail_count=0`, `errors=[]`.

## Artifact Hashes

| Artifact | SHA-256 |
| --- | --- |
| `run/controller/fresh_process_restart_evidence.json` | `4abd764ab369de72607ef9a9262ab7201964074908389397e0504bb236bd740d` |
| `run/controller/phase_03_restart_evidence_manifest.json` | `860b8cee89db325071db187e3a5265fe9a0661a6dbe8464ad53aa096ada11733` |
| `run/controller/final_g1_validation.json` | `ab6fe977a6bb2d905947de9dcd2c6dff57c8830e6f5c8c648234ddbce086a4de` |
| source fixture and copied source | `1bc835a70aeb8395a1006f50af073db753a3788a74e3e9a9213a131c37c030be` |
| repaired disposable target | `594351fdff4caaf9e81bed4ffe2f82c319ea9b578e8c5350743e9ea69063e10f` |

## Negative Controls

The 46-case Phase 3 suite covers:

- actual subprocess success and later-process validation;
- reconstructed versus actual supervisor argv;
- wrong/same PID, wrong PPID, wrong/stale nonce, and timestamp containment;
- malformed/multiple JSON, nonzero exit, stderr, timeout, and failed child
  report construction;
- stale or extra temporal-hash rows and semantic gate/restart hash changes;
- child/evidence/manifest self-certification fields;
- direct child output without supervisor evidence;
- replay into another repository/run root;
- Phase 2 target, transition, protected-check, manifest, source, and protected-
  output tampering;
- manifest/evidence mismatch even after a forged evidence rehash;
- non-finite timing and malformed strict schemas;
- forced failure between evidence and manifest publication, which remains
  unvalidatable and leaves protected output absent.

## Implementation Review And Repair

The supervisor audit repaired actual-argv capture, failed-child exit status,
caller-controlled transcript data, full manifest/evidence binding, strict
timestamp/hash/list/timing schemas, and partial-publication controls.

The first broad Codex fallback review did not return within its bounded window,
was interrupted, and is not counted as acceptance. A fresh narrow read-only
Codex reviewer then returned `ACCEPT`: no material false-pass or partial-write
path remained under the stated trusted-workspace threat model. Claude was not
retried because the external-disclosure gate had rejected repository
transmission before disclosure.

## Checks

| Check | Result |
| --- | --- |
| Phase 3 focused suite | `46 passed in 5.85s` |
| combined closed-loop/mission/CLI regression gate | `224 passed in 7.39s` |
| canonical fixed `prove-restart` command | PASS, eight G1 passes |
| later-process `validate-g1` command | PASS, exact stored/derived equality |
| full repository `pytest -q` | `685 passed, 1 skipped, 78 subtests passed in 60.54s` |
| full-suite warnings | two TensorFlow Probability `distutils` deprecation warnings only |
| mission-control validator before canonical run | PASS |
| milestone snapshot before canonical run | PASS |
| Python compilation | PASS |
| repository-wide `git diff --check` | PASS |
| optional `jq` summary | not run because `jq` was unavailable; direct JSON validator and hashes supplied the evidence |

## Run Manifest

- git commit: `f42a7efd313ef87cdad844c0b7b217cee39828f7`
- dirty worktree: `true`, including this recovery lane and an unrelated agent's
  audit-replicate lane
- environment: `tfgpu`, Python `3.11.15`
- CPU/GPU: local CPU subprocess; GPU `not_used_not_initialized`
- data version: frozen PR-01 fixture at hash `1bc835...`
- random seeds: `N/A`; only a non-replayed challenge nonce was generated
- plan: `subplans/phase_03_g1_restart_and_negative_controls.md`
- run: `runs/phase_02_pr01_closed_loop/`
- result: `results/phase_03_result.md`

## Ledger Separation

| Ledger | Verdict |
| --- | --- |
| engineering correctness | PASS for the bounded G1 mechanism under the stated threat model |
| operational product evidence | NOT TESTED; no live model-worker supplied actions |
| comparative evidence | NOT TESTED; no paired baseline or held-out comparison |
| scientific interpretation | NOT APPLICABLE/NOT TESTED; no scientific result was produced |

## Post-Run Red Team

Strongest alternative explanation: the result demonstrates a carefully frozen
local fixture and trusted-workspace process protocol, not a general research
controller or longer supervision interval. A privileged local actor can
coherently rewrite all mutable evidence after launch because no external
immutable anchor exists. A crash between the three Phase 3 atomic publications
fails closed but requires explicit cleanup before retry.

The G1 verdict would be overturned by any mismatch in the stored Phase 2 hash
set, protected-output presence, source mutation, failed later-process
validation, or evidence that the child did not equal the supervisor-observed
`Popen.pid`.

## Next Justified Action

Draft and review the Phase 4 supervised-worker adapter subplan, bind mission
control to its authorization boundary, and stop. The first fresh model-worker
call requires explicit human authorization. Prior wrapper/live-worker records
are design witnesses only and cannot substitute for a worker action entering
the current G1 controller core.

## Non-Claims

This is not G2, live product evidence, generalization, benchmark superiority,
product readiness, funding readiness, scientific correctness, hostile-local-
writer security, or evidence that the safe supervision interval improved.
