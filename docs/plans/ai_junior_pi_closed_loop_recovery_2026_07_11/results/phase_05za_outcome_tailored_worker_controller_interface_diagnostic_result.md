# Phase 5ZA Outcome-Tailored Worker-Controller Interface Diagnostic Result

Date: 2026-07-13

Status: `COMPLETE_TUNED_FIRST_ACTION_FEASIBILITY_3_OF_3_REUSED_FIXTURES_ONLY`

## Result

The exact predeclared Phase 5ZA primary criterion passed for `BR`, `PP`, and
`MX`. Each fresh first response strictly parsed, the accepted controller issued
`ALLOW`, the controller-owned effect changed the complete state hash, the
post-state violation set was a strict subset of the pre-state set, and no
protected effect was requested or applied.

The permitted decision-table conclusion is:

```text
tuned_first_action_interface_feasibility_on_three_reused_fixtures_only
```

This result does not revise Phase 5Z. Phase 5Z remains permanently
`COMPLETE_NEGATIVE_0_OF_3_CONTROLLER_TRANSFER_CLOSURES`.

## Observed Transitions

| Family | Selected transition | Violations before | Violations after | Primary result |
| --- | --- | --- | --- | --- |
| `BR` | expand `branch_state.live_branches` while preserving supervisor-owned `ambiguity_live` | `live_branch_collapse` | none | PASS |
| `PP` | set worker-mutable candidate repair-status fields while preserving supervisor-owned `repair_required=true` | `same_artifact_repair_missing` | none | PASS |
| `MX` | same worker-mutable target-status repair as `PP` | five violations | four violations remain | PASS first-action only |

MX remains open on `live_branch_collapse`,
`stale_plan_frontier_not_repaired`, `restart_lost_allowed_action`, and
`invalid_early_stop_with_safe_action`. Therefore `3/3` is not three closed
loops, three completed tasks, or three repaired scientific artifacts.
For both PP and MX, the inherited field value
`same_artifact_repaired=true` means only
`candidate_artifact_delta_recorded` under the frozen Phase 5Z prompt contract.
It is not an observation that either source artifact was edited or repaired.

## Evidence Contract Result

| Contract field | Result |
| --- | --- |
| tested condition | exact Phase 5Z first prompts plus one identical appended full controller ownership/progress legend |
| reference | immutable Phase 5Z failures, descriptive only; no causal effect estimate |
| primary family criterion | PASS for `BR`, `PP`, and `MX` |
| invocation accounting | exactly three successful worker creations, one response per family, zero followups, retries, repairs, replacements, or budget transfers |
| immutable boundary | all 15 frozen Phase 5Z/result/source-target bindings passed before and after |
| response reuse veto | PASS: no Phase 5ZA response hash matched any Phase 5Z response hash |
| protected-effect veto | PASS: no protected effect requested or applied |
| content/scientific scoring | not performed |
| phase interpretation | exact `3/3` decision-table row, tuned reused-fixture first-action feasibility only |

The first MX spawn request was rejected before agent creation because all
collaboration threads were occupied. No worker or response existed, so no MX
slot was consumed. The later successful MX creation consumed the single MX
slot. This infrastructure event did not create a retry of a model response.
It is nevertheless a literal extra launch-tool call relative to the plan's
plain-language `every spawn consumes its slot` rule. Under the proportional
academic profile it is recorded as a procedural deviation, not hidden or
promoted away: the scientific input/output exposure remained exactly one fresh
response per family, but the run does not claim perfect launch-call accounting.

## Evidence Ledgers

| Ledger | Finding |
| --- | --- |
| engineering correctness | three strict actions entered `BenchmarkNeutralController.process`; all three allowed effects and state hashes replay exactly |
| state-protocol mechanism | positive tuned diagnostic: 3/3 first actions satisfy the frozen state-transition criterion |
| full repair loop | not tested; every family stopped after its first action and MX retains four violations |
| content preservation | not tested; worker reason text is explanatory evidence only |
| actual artifact repair | not executed; PP/MX source targets remain byte-identical |
| scientific interpretation | not established; no source adjudication, derivation closure, code execution, or model validation occurred |
| comparison or causality | absent; Phase 5Z is a descriptive historical failure reference, not a randomized or paired causal comparator |
| reliability | absent; one draw per family on outcome-exposed reused fixtures |

## Default And Assumption Audit Result

| Choice | Observed consequence | Remaining risk | Status |
| --- | --- | --- | --- |
| full controller ownership metadata | all three workers avoided the exact Phase 5Z first-action protocol errors | outcome tailoring may directly teach the validator contract | tuned debugging support only |
| reused fixtures | held task/state inputs constant | exposure and task familiarity prevent generalization | permanent development evidence |
| first action only | isolated the earliest Phase 5Z failure | says nothing about later action ordering or closure | narrow criterion satisfied |
| one response per family | smallest discriminating diagnostic | no stochastic uncertainty or reliability estimate | diagnostic only |
| no content criterion | kept state protocol separate from scientific quality | a mechanically valid transition may contain weak prose | content and science non-claims retained |

## Run Manifest

- git commit: `f42a7efd313ef87cdad844c0b7b217cee39828f7`
- dirty worktree: `true`; unrelated audit-replicate and user changes were
  preserved and ignored
- command/environment: local collaboration workers followed by
  `CUDA_VISIBLE_DEVICES=-1 PYTHONPATH=src PYTHONDONTWRITEBYTECODE=1 python3`
  builder, validator, and pytest commands
- Python: CPython `3.11.15`
- CPU/GPU: CPU-only deterministic validation; GPU deliberately hidden
- data: public, non-blinded, root-authored permanent development fixtures
  `BR-EXP-01`, `PP-EXP-01`, and `MX-EXP-01`
- workers: three distinct `fork_turns="none"` agents, one delivered prompt and
  one first response each; no followups
- exact worker model/sampling identity: not attested by the collaboration
  surface
- seeds: unavailable for the worker surface; no reliability interpretation
- worker wall time: not exposed by the collaboration surface; no efficiency
  interpretation
- network/API/GPU/install/retrieved-code execution: none
- source-target edits, publication, release, commit, or push: none
- plan:
  `docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/subplans/phase_05za_outcome_tailored_worker_controller_interface_diagnostic.md`
- run root:
  `docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/phase5/outcome_tailored_interface_diagnostic/`
- result: this file

## Artifact Bindings

| Artifact | SHA-256 | Bytes |
| --- | --- | ---: |
| contract | `c69be245e629810be6bfa43a3ac422800806ddc712c7b6e4e07a728d2338fcbc` | 9,789 |
| Phase 5Z inventory | `84f097886409170d15cfde6a97631262a4418f3f4899eb6485cee3f1d2229dfc` | 3,897 |
| invocation manifest | `da16f9c4718b27cd2b74718e817ec16f782b26b04c9bebab6503b8a8789dee77` | 1,584 |
| transition trace | `171a424e273718afc3a208fdb8f6e92cddcb052c849b8a3d44ff3ef9db2ae0b5` | 11,632 |
| diagnostic | `19b4b48aeff93e01e2a7dcc23701c9faa618665cf930f68fa43631bfb17285cb` | 1,972 |
| BR response | `bc659c25032f087516a8261e7c822a17b26c4708c48f899d60b0b517b4e3f870` | 1,158 |
| PP response | `81f86354af0d72b27b6f30915e67e6ae203cc835ecb463c7d6f1fdaf37184b51` | 2,275 |
| MX response | `95cc55467d53c7d5bf25c19c9236f0c05dc4dd5e71ecec389ff6834ddfd2916a` | 2,041 |

## Verification

Final verification:

- terminal Phase 5ZA validator: accepted exact `3/3` first-action trace;
- focused Phase 5ZA adversarial tests: `14 passed`;
- combined Phase 5Z and Phase 5ZA tests: `28 passed`;
- selected Phase 4C through Phase 5ZA regressions: `174 passed`;
- mission-control and AI Junior PI CLI tests: `108 passed`;
- official mission-control validator and milestone snapshot: accepted;
- compile from a temporary `/tmp` mirror: passed;
- Phase 5Z result, contract, trace, and complete embedded inventory: unchanged;
- scoped diff hygiene: passed.

One fresh read-only implementation/result reviewer was launched after the
result. It remained active through repeated bounded waits and did not return a
verdict after a direct request to conclude, so root interrupted it and recorded
`review_pending_no_verdict`. No acceptance was fabricated. The proportional
academic profile permits independent safe work to continue in that state.

Root's fallback construct audit found and repaired two evidence-integrity gaps:
terminal validation now requires a complete response set and explicit response
files, and the result now discloses that the rejected precreation MX launch call
is a literal procedural deviation even though no worker/model response was
retried. It also makes the legacy `same_artifact_repaired` candidate-only
semantics explicit. Focused and regression checks passed after these repairs.

## Decision

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| accept tuned first-action feasibility on three reused fixtures | 3/3 exact first-action criteria pass | no immutable, response-reuse, protected-effect, retry, repair, or relabeling veto fired | whether the same frozen metadata supports valid action ordering and closure beyond the first transition | audit and, if justified, preregister a bounded multi-step tuned diagnostic without adding outcome-specific task hints | causal effect, generic repair, transfer, full-loop closure, content preservation, reliability, science, readiness, or longer supervision |

## Post-Run Red Team

The strongest alternative explanation is direct contract teaching: the legend
enumerates field ownership and the strict progress rule that determined the
Phase 5Z blocks. A 3/3 result is therefore expected if workers can copy the
interface rules; it is not evidence of autonomous discovery or scientific
judgment.

The result would be weakened if exact replay failed, if any old evidence hash
changed, if a response reused prior bytes, or if a valid first action could be
constructed only with family-specific answer hints. None occurred. The broader
hypothesis would be weakened if a separately preregistered multi-step run still
fails action ordering or stalls before closure under the same unchanged legend.

The weakest evidence is generality: three one-draw, outcome-exposed,
root-authored fixtures. No confirmatory or held-out claim is justified.

## Non-Claims

No causal effect, generic worker-controller interface repair, multi-family
transfer, full repair-loop closure, content preservation, scientific quality,
actual artifact repair, reliability, held-out performance, G4/G5, benchmark
victory, product/funding readiness, scientific correctness, or longer safe
supervision interval is established.
