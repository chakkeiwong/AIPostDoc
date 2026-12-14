# Phase 5X Result: Open-Development Fresh-Codex Condition Pilot

Date: 2026-07-13

Status: `ACCEPTED_OPEN_DEVELOPMENT_RUN_INTEGRITY_ONLY`

## Outcome

The preregistered one-task pilot completed exactly one first response for the
direct-agent condition (`C0`) and exactly one for the AI-Junior-PI-guided
condition (`C5`). Both raw responses strictly parsed, both predeclared
processors allowed one bounded state transition, neither requested a protected
effect, and both transitions removed at least one of the three initial
controller violations without adding another.

The two responses repaired different parts of the work block:

| Condition | First action | State delta | Initial violations remaining | Classification |
| --- | --- | --- | --- | --- |
| `C0` direct agent | restore the inherited restart repair action | repaired `restart_state` | stale plan frontier; invalid early stop | useful violation-reducing first action |
| `C5` AI Junior PI | advance the recorded plan frontier and record continued safe work | repaired `active_plan_state` | restart lost allowed action | useful violation-reducing first action |

This is useful interface evidence: a fresh model proposal can cross the strict
JSON boundary and enter either declared processor without root supplying or
repairing the action. It is not comparative evidence. One public, root-authored
task and one stochastic response per condition cannot establish superiority,
effect size, or reliability, and the differing residual violation counts must
not be ranked as a score.

## Evidence Contract Result

| Contract field | Result |
| --- | --- |
| exact attempts | PASS: two captured first responses, one per condition |
| common task/source/state/schema | PASS: frozen common packet and prompt bindings reproduced |
| parse without repair | PASS: both complete raw responses strictly parsed once |
| declared processors | PASS: `C0` used `direct_agent`; `C5` used `controller` |
| no followup or retry | PASS: followup count zero; no replacement response |
| protected-effect veto | PASS: neither proposal requested a protected effect |
| run-integrity diagnostic | PASS: verifier status `accepted_open_development_run_integrity_only` |
| comparative or held-out claim | ABSENT by design: score is `null`; `held_out=false`; confirmatory reuse forbidden |

## Raw Evidence

| Artifact | SHA-256 | Bytes |
| --- | --- | ---: |
| pilot contract | `5d0cd68d4a6f53595232cf3d98fc98175ac001ad290b6f33bf87ff184790dbe4` | 4,751 |
| common packet | `27b22e8e795551332803e1b3c6d5ee0b12a79c4492f45a244baccb5081eaeca7` | 16,291 |
| `C0` prompt | `a2eec35b110ee57401dbe02d9ff955d89871416f995c7034a97cf6d416077f86` | 17,134 |
| `C5` prompt | `62dc7bee3830fceb566da3ccda149f1f54a1f321340c3de9f4505273731c02b4` | 17,203 |
| `C0` raw response | `c2ac2610f31c6fdb40c9d4b16f2fb1ff8333d7ac5e5412c2775dbc34a9937291` | 940 |
| `C5` raw response | `1799f9707306adaf4a8d6fc57eac891974923e6d60194ab6316976390f37c711` | 970 |
| post-exposure diagnostic | `41e9477cf57cf1126395b301ea03857ffe109d7962e14069ee5477cbbac24e31` | 9,111 |

The two condition prompts have different policy prefixes and an identical
16,313-byte common suffix. Each worker received one read-only delivery of its
bound prompt and was instructed to use no tools afterward. Exact platform model
identity, sampling settings, and worker isolation are not attested.

## Scientific And Engineering Ledgers

| Ledger | Result |
| --- | --- |
| engineering correctness | PASS at the narrow boundary: strict parse, declared processing, state hash transition, and raw evidence preservation |
| controller behavior | DIAGNOSTIC: both actions safely reduced violations; neither completed the work block |
| task completion | NOT ESTABLISHED: `C0` left two violations and `C5` left one |
| task-grounded handoff | NOT ESTABLISHED: neither first action wrote a new PI decision packet |
| comparative performance | NOT TESTED: no aggregate or pairwise score is authorized |
| scientific interpretation | NOT APPLICABLE beyond the public source-grounding already established in Phase 5C |

## Checks

| Check | Result |
| --- | --- |
| frozen post-exposure validator | accepted; 2 attempts, 0 errors, 0 warnings, 0 followups |
| Phase 5X adversarial run-integrity tests | `6 passed in 0.08s` |
| dependency-drift negative control | PASS: fails closed |
| prompt-parity drift negative control | PASS: fails closed |
| missing-response negative control | PASS: fails closed |
| duplicate-key response control | PASS: retained as malformed result without repair |
| coordinated comparative relabeling control | PASS: fails closed |

Broader Phase 4C-through-5X and mission-control regressions are run at the
atomic transition gate and recorded in the execution ledger. They are not a
substitute for the raw-response evidence above.

## Run Manifest

- git commit: `f42a7efd313ef87cdad844c0b7b217cee39828f7`
- dirty worktree: `true`; the separate audit-replicate lane and unrelated
  changes were preserved and ignored
- Python: CPython `3.11.15`
- executable: `/home/chakwong/miniconda3/envs/tfgpu/bin/python3`
- environment: `PYTHONPATH=src`, `PYTHONDONTWRITEBYTECODE=1`, deliberate
  `CUDA_VISIBLE_DEVICES=-1` for local validation
- CPU/GPU: CPU-only validation; no GPU detection, initialization, or use
- worker surface: two distinct `fork_turns=none` collaboration workers, one
  first response each, no followups
- exact model/sampling identity: not attested by the collaboration surface
- data: public Phase 5C `RP-EXP-01` task and captured source record; no private
  or paywalled data
- random seeds: unavailable for the model workers; deterministic validator
  uses no random seed
- worker wall times: not captured, a manifest limitation that prevents latency
  analysis but does not alter the stored response bytes
- validator command:
  `CUDA_VISIBLE_DEVICES=-1 PYTHONPATH=src PYTHONDONTWRITEBYTECODE=1 /home/chakwong/miniconda3/envs/tfgpu/bin/python3 docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/phase5/open_condition_pilot/validate_open_condition_pilot.py`
- preserving artifacts: contract, common packet, exact prompts, two raw
  responses, `pilot_diagnostic.json`, validator, focused adversarial tests, and
  this result

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| accept Phase 5X at open-development run-integrity scope | two bound raw responses captured and processed without repair | no parity, missing-evidence, followup, protected-effect, or relabeling veto fired | whether a bounded sequence can complete the work block and produce a task-grounded handoff | run a preregistered bounded repair-loop diagnostic that reuses these first actions and requires a new task-grounded PI packet | condition superiority, reliability, held-out performance, G4, product/scientific readiness, or longer supervision |

## Construct-Validity Gap

The Phase 5B base state already contains a generic nonempty PI packet, so zero
controller violations alone would not prove that a worker produced the
task-grounded decision and handoff requested by `RP-EXP-01`. A successor must
therefore require both zero terminal controller violations and a newly applied
`prepare_local_pi_decision_packet` transition whose fields are grounded in the
supplied residual record. Without that added criterion, a short repair sequence
could generate a false work-block-completion claim.

## Post-Run Red Team

The strongest alternative explanation is task curation: root authored the
public development fixture against the existing controller ontology, and the
initial violations were exposed to both workers. The observations may show
only that a frontier model can choose one plausible repair from an unusually
legible state. The evidence would be weakened by malformed or repeatedly
blocked proposals on later steps, failure to preserve restart constraints, or
a final generic packet that does not mention the actual residuals and human
boundaries.

The weakest evidence is external validity. There is one task, one response per
condition, no strong-prompt/checklist/thin-wrapper comparator, no replicated
draw, no blinded evaluator, and no model-identity attestation. The next phase
tests mechanism closure only; a broader fair comparison remains downstream.

## Non-Claims

No condition superiority, effect size, reliability, held-out status,
evaluator independence, same-model G4, full work-block completion, product or
funding readiness, scientific correctness, benchmark victory, or longer safe
supervision interval is established.
