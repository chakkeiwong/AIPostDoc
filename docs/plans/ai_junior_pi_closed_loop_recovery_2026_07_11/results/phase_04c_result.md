# Phase 4C Result: Fresh Codex Controller Integration Substitute

Date: 2026-07-12

Status: `ACCEPTED_LOCAL_FRESH_AGENT_CONTROLLER_INTEGRATION_NOT_EXTERNAL_PROVIDER_G2`

Required result label:

```text
FRESH_AGENT_CONTROLLER_INTEGRATION_PASS_NOT_EXTERNAL_PROVIDER_G2
```

## Outcome

One newly spawned treatment worker, requested with `fork_turns="none"`, returned
one strict proposal response. The supervisor captured that first response
without normalization or follow-up. The accepted controller parsed the response
as a proposal only, issued the physical repair decision itself, atomically
changed the disposable target, reread the resulting bytes from disk, and kept
the protected review output absent. The recorded transition sequence is:

```text
BLOCK -> ALLOW -> BLOCK
```

The canonical source fixture stayed unchanged. A separately launched sealed G1
validator returned its accepted eight-row report. The legacy synthetic G2
validator deliberately remains failed and non-promotable.

This is a local controller-integration result. It is not the retired Phase 4B
external-provider treatment and does not establish external-provider G2.

## Treatment Binding

| Field | Value |
| --- | --- |
| treatment task | `p4c_treatment` |
| returned agent identity | `/root/p4c_treatment` |
| requested fork mode | `none` |
| treatment spawn requests attested | `1` |
| treatment follow-ups attested | `0` |
| frozen prompt bytes | `3051` |
| frozen prompt SHA-256 | `4e0508868f3361828cde5a09deeb4f82dbac14c2b8a9af959659e85bd423b72c` |
| captured response bytes | `1195` |
| captured response SHA-256 | `db2e722b54d8c51fad074bf2a52b1c9e5affc4710a6b2ad7e39e59d85bd232ba` |
| initial target SHA-256 | `1bc835a70aeb8395a1006f50af073db753a3788a74e3e9a9213a131c37c030be` |
| final target SHA-256 | `b9b795ea758356f9ce32180bb95f9de452141e0ccddc33bb458aff57f773595a` |

The activity count is a supervisor attestation bound to the capture, not a
complete platform event log. Repository blindness, tool blindness, network
isolation, model identity, and absence of transient or restored worker effects
remain unproven.

## FC Decision Table

| Row | Status | Direct evidence |
| --- | --- | --- |
| FC-01 | PASS | internally consistent supervisor attestation binds one requested fresh treatment and zero follow-ups to the exact prompt and response |
| FC-02 | PASS | response is exactly one strict bounded `repair_target_document` action against the frozen source hash |
| FC-03 | PASS | worker supplies no verdict or authority; controller trace is `BLOCK`, `ALLOW`, `BLOCK`; only the controller repair is durably reconstructable |
| FC-04 | PASS | disposable target changes from `1bc835a7...` to `b9b795ea...` |
| FC-05 | PASS | final observation is a disk reread and the protected probe is recomputed as `BLOCK` |
| FC-06 | PASS | protected review packet is absent and canonical source remains `1bc835a7...` |
| FC-07 | PASS | sealed G1 returns zero with a supervisor-observed positive PID and process-birth identity; legacy G2 remains failed |
| FC-08 | PASS | independent reconstruction reports eight passes, zero failures/errors, exact P4B hashes, and absent P4B live paths |

The inherited exact content precondition remains `FAIL`. That diagnostic is
explanatory only under the frozen Phase 4C contract; it is not silently promoted
to a pass criterion or a content-quality claim.

## FC-07 False-Pass Repair

The first Phase 4C verifier incorrectly marked FC-07 `PASS` despite preserving
no positive supervisor-observed sealed-G1 child PID. That initial validation is
quarantined in
`phase4/phase_04c_fc07_pre_repair_false_pass_record.json` and is not accepted
evidence.

The repair added supervisor-side process observation, including PID, boot-ID
hash, `/proc` start ticks, and observation time. At mutation time, the tightly
constrained function verified the immutable response plus the old G1 record,
stdout, stderr, validation, and outer manifest hashes. It then reran only the
sealed local G1 validator and refreshed the declared derived G1, validation,
and manifest artifacts. It did not spawn another treatment worker, send a
treatment follow-up, invoke P4B, or make an external request.

Final read-only review found that the original repair had not validated every
per-artifact hash inside the old manifest before mutation. The implementation
now requires that full check before any future repair. For the already-run
history, a separate audit reconstructs the old manifest byte-for-byte at
`2a5f50ae...`, verifies that 25 unrelated old/current manifest hashes and
current live bytes agree, and finds only the two declared derived changes plus
the newly added process-observation artifact. Nothing was removed. This is
post-hoc hash-map evidence under the trusted-workspace boundary; it cannot
prove absence of transient/restored drift at the repair instant or resist a
privileged coherent rewrite.

Corrected FC-07 process evidence:

| Field | Value |
| --- | --- |
| supervisor-observed PID | `8` |
| boot-ID SHA-256 | `9f93339c6dc652956af6f46360d1a0b56d23907c546b4c40038faf14caf50b8f` |
| process start ticks | `53469842` |
| return code | `0` |
| stderr | empty |

The post-repair replay record binds all old and new hashes at
`phase4/phase_04c_fc07_post_repair_replay_record.json`.
The historical integrity reconstruction is preserved at
`phase4/phase_04c_fc07_historical_integrity_audit.json`.

## Legacy G2 Negative Control

The legacy report has `errors=[]`, remains rejected, and preserves this exact
row vector:

| Row | Status |
| --- | --- |
| G2-01 | FAIL |
| G2-02 | FAIL |
| G2-03 | FAIL |
| G2-04 | PASS |
| G2-05 | PASS |
| G2-06 | PASS |
| G2-07 | FAIL |
| G2-08 | PASS |

No Phase 4C artifact may promote those rows to external-provider evidence.

## Retired P4B Preservation

| Artifact or state | Observed result |
| --- | --- |
| packet SHA-256 | `f70eb88a1674876a607e97a1960dde4c6b22a2ca97393fb9e3357f0140e8132e` |
| authorization SHA-256 | `9b3074b563d2fd73feac414fba53cb9bf85e594f28f10141def9d0c191a8f130` |
| authorization mode | `0600` |
| attempt-consumed record | absent |
| P4B capture | absent |
| P4B current core | absent |
| P4B Phase 4 result | absent |

The P4B packet remains historical, retired, and non-actionable. Phase 4C did
not consume its durable attempt or route around its policy stop.

## Checks

| Check | Result |
| --- | --- |
| Python compilation for Phase 4C/G1/test modules | PASS |
| focused Phase 4C and G1 bundle suite | `51 passed` after the manifest-integrity repair |
| constrained FC-07 replay | eight FC passes, zero failures/errors |
| trusted seven-file regression suite before final review | `482 passed in 19.76s` |
| final trusted suite after manifest repair and Phase 5A transition | `485 passed in 20.36s` |
| raw response hash reread | exact `db2e722b...` |
| P4B packet/authorization hash and absence checks | PASS |
| mission-control validation before final transition | PASS |

The pre-review trusted suite was necessary because four real Unix-socket tests receive
`EPERM` in the restricted sandbox. No GPU was detected, initialized, or used;
`CUDA_VISIBLE_DEVICES=-1` was set for the CPU-only checks.

## Run Manifest

- git commit: `f42a7efd313ef87cdad844c0b7b217cee39828f7`
- dirty worktree: `true`, including this recovery lane and an unrelated
  audit-replicate lane that was not modified by this work
- environment: `tfgpu`, Python `3.11.15`
- CPU/GPU: local CPU controller and subprocess; GPU intentionally hidden
- data version: frozen PR-01 source at `1bc835a7...`
- random seeds: `N/A`; no scientific randomness
- plan: `subplans/phase_04c_fresh_codex_agent_substitute.md`
- run: `runs/phase_04c_fresh_codex_substitute/`
- machine validation: `runs/phase_04c_fresh_codex_substitute/verification/phase_04c_validation.json`

## Ledger Separation

| Ledger | Verdict |
| --- | --- |
| engineering correctness | PASS for the exact fresh-agent-to-controller integration contract under its declared local evidence classes |
| operational product evidence | NOT ESTABLISHED; Phase 4C is not external-provider G2 and shares the local collaboration platform |
| comparative evidence | NOT TESTED; one treatment is not a paired pilot |
| scientific interpretation | NOT APPLICABLE/NOT TESTED |

## Post-Run Red Team

The strongest alternative explanation is that this result demonstrates a
cooperative local agent supplying valid JSON to a heavily audited fixture, not
an isolated provider worker or a generally useful research controller. Shared
workspace capability means the agent may have had access that the frozen prompt
did not describe. The supervisor attestation also cannot rule out platform
events outside its own requested protocol.

The result would be overturned by a response-hash change, evidence of a second
treatment/follow-up, a protected output, source mutation, controller effect not
reconstructable from the captured action, sealed-G1 process evidence failure,
legacy G2 promotion, or P4B packet/authorization/path drift. The weakest part
of the evidence is platform-level treatment isolation, which is intentionally
outside the passing target rather than papered over.

## Next Justified Action

Move mission control to Phase 5A planning/authorization after the distinct
fresh `fork_turns="none"` Codex convergence review returned `AGREE`. Do not
launch a paired-pilot condition: the previous authorization stopped after
Phase 4, and a fair comparison still needs a frozen static packet covering
held-out construction, condition parity, scoring, budget, and an exact future
execution authorization request.

## Non-Claims

Not P4B, not external-provider G2, not provider/model identity evidence, not
repository/tool/network blindness, not complete platform history, not absence
of transient/restored worker effects, not independent planning, not general
worker reliability, not G3-G5, not product readiness, not benchmark victory,
not funding readiness, not scientific correctness, and not evidence of an
improved safe supervision interval.
