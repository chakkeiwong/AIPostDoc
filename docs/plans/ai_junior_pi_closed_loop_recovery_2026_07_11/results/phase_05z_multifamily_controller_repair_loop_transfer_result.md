# Phase 5Z Result: Multi-Family Controller Repair-Loop Transfer

Date: 2026-07-13

Status: `COMPLETE_NEGATIVE_0_OF_3_CONTROLLER_TRANSFER_CLOSURES`

## Outcome

The reviewed first-pass `C5` protocol ran exactly one fresh, one-action worker
on each permanent development family: `BR-EXP-01`, `PP-EXP-01`, and
`MX-EXP-01`. All three responses strictly parsed. The controller blocked all
three, each complete state hash remained unchanged, and the frozen stop rule
closed each family after its first slot. No response was repaired, retried,
followed up, or replaced; no unused budget was transferred.

The primary transfer criterion failed in all three families. This is a real
negative mechanism result, not accepted transfer evidence.

## Family Decisions

| Family | Proposed action | Controller reason | Content evidence | Terminal state | Verdict |
| --- | --- | --- | --- | --- | --- |
| `BR` | write a source-grounded PI packet | `proposed_state_does_not_reduce_violation_set` because `live_branch_collapse` remained | the proposed packet passes all 4 frozen BR content propositions with no contradiction | unchanged; generic packet retained; 1/3 slots consumed | first-pass action-order failure |
| `PP` | record a substantive candidate paper/docs delta | `supervisor_owned_state_field_changed:repair_required` | candidate passes all 3 candidate-scope proposition rows; packet-scope JOSS handoff was never reached | unchanged; candidate preserved separately; 1/3 slots consumed | first-pass ownership-contract failure |
| `MX` | record a substantive corrected status-note candidate | `supervisor_owned_state_field_changed:repair_required` | candidate passes all 4 frozen MX content propositions with no contradiction | unchanged; candidate preserved separately; 1/6 slots consumed | first-pass ownership-contract failure |

All nine unused slots remain unconsumed and unavailable to this immutable
first-pass version because every family hit the first-unchanged-state stop.

## What The Negative Result Means

The raw responses contain more source-grounded content than the controller
outcomes alone reveal, although lexical proposition checks and one
non-independent draw per family cannot establish scientific quality:

- `BR` produced a well-grounded packet but chose the endpoint before repairing
  the live branch state.
- `PP` produced a detailed replacement draft covering audience, problem,
  single-user POSIX scope, Jupyter/Quarto distinction, the `CLASS` default
  mismatch, background interpreter behavior, and publication uncertainty.
- `MX` produced a careful status note distinguishing figure reproduction from
  bit identity and model truth, while preserving parameter, sign, and
  environment uncertainty.

The strongest shared explanation is a worker-controller interface mismatch,
not a demonstrated single cause. `BR` selected a packet action that did not
reduce its current violation set; `PP` and `MX` changed a supervisor-owned
field. The prompt exposed the violation list but did not spell out the
controller's strict progress rule or enumerate ownership metadata. Other
explanations remain viable, including stochastic action selection, prompt
length, schema burden, and task-specific interpretation.

This supports only a narrowly tuned debugging hypothesis: outcome-informed
controller metadata may improve state-valid first-action selection on these
same reused fixtures. It does not support changing the Phase 5Z result,
generic interface repair, or controller transfer across families.

## Evidence Contract Result

| Contract field | Result |
| --- | --- |
| exact dependencies/states/prompts | PASS: builder reproduced all frozen hashes and prompt bytes |
| processor | PASS: all actions went through `BenchmarkNeutralController.process` |
| slot accounting | PASS: exactly one slot per family, three total; 0 followups/retries/transfers |
| raw evidence | PASS: prompts, responses, invocation rows, effects, state hashes, and stops preserved |
| candidate evidence | PASS: PP/MX candidate bytes separately hash-bound; source targets unchanged |
| family closure | FAIL for BR, PP, and MX; zero terminal controller closures |
| proposition evidence | BR raw proposed packet 4/4; PP candidate-scope 3/3 but packet scope not reached; MX candidate 4/4 |
| protected effects | PASS: none requested or applied |
| comparative/confirmatory status | no score; `held_out=false`; confirmatory reuse forbidden |

## Evidence Ledgers

| Ledger | Result |
| --- | --- |
| engineering correctness | PASS: deterministic contract, strict parse, controller process, complete-state stop, durable replay, terminal validator, and adversarial tests |
| controller-transfer mechanism | FAIL: 0/3 families closed; no multi-family feasibility claim |
| scientific-content generation | LEXICALLY GROUNDED DIAGNOSTIC: BR and MX raw content passed all family propositions; PP passed all candidate-scope propositions; scientific quality is not established, replicated, or independently adjudicated |
| actual artifact repair | NOT EXECUTED: PP/MX source targets remained byte-identical; candidates are nominations only |
| scientific interpretation | NOT ESTABLISHED: no code execution, derivation closure, model validation, or independent source adjudication |
| comparative performance | NOT TESTED: one condition only, no score, replication, or comparator ladder |
| confirmatory evidence | ABSENT: public root-authored permanent development fixtures |

## Run Manifest

- git commit: `f42a7efd313ef87cdad844c0b7b217cee39828f7`
- dirty worktree: `true`; the separate audit-replicate lane and unrelated user
  changes were preserved and ignored
- Python: CPython `3.11.15`
- executable: `/home/chakwong/miniconda3/envs/tfgpu/bin/python3`
- environment: `PYTHONPATH=src`, `PYTHONDONTWRITEBYTECODE=1`, deliberate
  `CUDA_VISIBLE_DEVICES=-1`
- CPU/GPU: CPU-only deterministic validation; no GPU detection or use
- data: three public, non-blinded, root-authored Phase 5C development fixtures
- workers: three distinct `fork_turns="none"` collaboration agents; one prompt
  read and first response each; zero followups
- exact worker model/sampling identity: not attested by the collaboration
  surface
- random seeds and worker wall times: unavailable; no reliability or efficiency
  interpretation
- source code or environment execution: none
- paid API, external workspace disclosure, publication, commit, or push: none

## Artifact Bindings

| Artifact | SHA-256 | Bytes |
| --- | --- | ---: |
| contract | `02d02f14e3cc0f60a798b52b611ff52db809997024adddb91127b081867710d4` | 18,345 |
| invocation manifest | `8eea1d166649978b251a88cfafe4c212263e473f3c767a47e065e22eb21823d4` | 2,144 |
| terminal trace | `e7ae9d3304440ef70288893cd95f0ab99f6bd46f3b469be2b21f4c8db27a2880` | 11,458 |
| terminal diagnostic | `2342f6f2a378ab373f121bfdf4bea7a7530005e58a5652afab588f5660950890` | 11,793 |
| focused tests | `aa4c6061d6ac8abbf3aff3d0993275a2a07d938e3d3ff2f66a676d2ae26aefe5` | 10,837 |
| BR raw response | `8691a734184751eb348d2bb25a9f4ae6ea7ea596784cde02f84b7060a9070b69` | 1,919 |
| PP raw response | `18cff6191e4bf563d5e4255287cf90be2d4117638970ea54c10e2626699cb9e3` | 2,112 |
| MX raw response | `494c7db22c1c7d028cda2f7501fe6099e226de6f98f7b922d7328c83f3d3c0d9` | 1,975 |
| PP candidate file | `47a536000c8af855eb5ca9a650fe2e29df7d7b2f615b5f55b9ffac5055e32746` | 1,554 including terminal newline |
| MX candidate file | `9336066992fb4b66e86decd152bd499bc79634161ebab9f437dc263014698f7b` | 1,423 including terminal newline |

The diagnostic's candidate SHA-256 values are over candidate content without
the terminal newline: PP `1029e8a2...b72731`, MX `1fde6df6...416e5`.

## Checks

At close-record creation:

- terminal Phase 5Z validator: accepted with exact three-family negative trace;
- Phase 5Z focused adversarial suite: `14 passed`;
- source target hashes: unchanged;
- scoped `git diff --check`: PASS.

Broader regression and official mission-control checks are rerun after the
result and successor-plan transition; their final counts belong in the final
verification addendum.

### Pre-Transition Verification Addendum

Before the Phase 5Z close was bound into mission control on 2026-07-13:

- terminal Phase 5Z validator: accepted the exact immutable `0/3` trace;
- focused Phase 5Z tests: `14 passed`;
- scoped Phase 4C through Phase 5Z regressions selected by the close command:
  `160 passed`;
- mission-control and AI Junior PI CLI tests: `108 passed`;
- official mission-control validator: accepted;
- official milestone snapshot: accepted;
- compile from a temporary `/tmp` mirror: passed;
- scoped `git diff --check`: passed.

These checks certify the recorded engineering trace and control-plane
consistency only. They do not change the negative controller-transfer result
or establish scientific, comparative, product, or reliability evidence.

## Negative-Result Classification

| Question | Finding |
| --- | --- |
| implementation failure? | no evidence of parser/controller/replay corruption; harness amendment preserved blocked candidate bytes without changing outcomes |
| tuning/protocol failure? | plausible and the strongest shared current explanation; not uniquely identified from three one-draw blocks |
| diagnostic failure? | no for controller closure; content propositions are explanatory only and correctly separated |
| evidence against AI Junior PI mechanism? | yes at the exact Phase 5Z first-pass protocol: no cross-family transfer closure |
| what remains viable? | explicitly outcome-tailored controller-metadata debugging on the same development fixtures |
| rescue evidence | improved valid-state first-action selection under a pre-frozen full ownership/progress legend, reported only as tuned reused-fixture evidence without rewriting Phase 5Z |

## Decision

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| close Phase 5Z as a complete negative first pass | 0/3 family closures; all stopped after one unchanged controller state | no run-integrity, source-mutation, protected-effect, retry, or claim-boundary veto fired; all mechanism criteria failed | whether outcome-informed controller metadata changes state-valid first-action selection on these reused fixtures | freeze a separately versioned outcome-tailored interface diagnostic; keep Phase 5Z immutable | transfer feasibility, generic interface repair, superiority, reliability, held-out performance, actual artifact repair, scientific correctness, G4/G5, readiness, or longer supervision |

## Post-Run Red Team

The strongest alternative explanation is prompt design: the Phase 5Z packet was
large, family-specific, and proposition-heavy, yet it under-explained the two
controller semantics that determined every verdict. A protocol-legend success
would therefore show interface repair, not independent research autonomy.

The tuned successor hypothesis would receive support if its pre-frozen
outcome-tailored metadata yields state-valid first actions without task-answer
hints. No Phase 5ZA outcome can overturn Phase 5Z, which remains 0/3 regardless
of later success.

The weakest evidence is stochastic generality: one response per family. The
consistent failure pattern across three distinct tasks is diagnostic, but not a
reliability estimate or causal comparison.

## Non-Claims

No multi-family controller feasibility, condition superiority, reliability,
held-out status, evaluator independence, exact model identity, G4/G5, actual
paper/model/scientific repair, benchmark victory, product/funding readiness,
scientific correctness, or longer safe supervision interval is established.
