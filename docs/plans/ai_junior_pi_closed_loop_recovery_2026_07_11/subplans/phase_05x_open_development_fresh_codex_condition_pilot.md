# Phase 5X Open-Development Fresh-Codex Condition Pilot

Date: 2026-07-13

Status: `ACTIVE_SKEPTICALLY_AUDITED_OPEN_DEVELOPMENT_EXPERIMENT`

## Objective

Run the smallest end-to-end model/controller diagnostic that Phase 5C did not
test: obtain one first-action proposal from a direct fresh-Codex condition
(`C0`) and one from an AI-Junior-PI-guided fresh-Codex condition (`C5`) on the
same permanent RP development fixture, then pass each proposal through its
predeclared Phase 5B processor and preserve the raw evidence.

This is not the Phase 5A ten-task/six-condition paired benchmark and does not
activate its confirmatory `F6` machinery.

## Entry Conditions

- Phase 5C is accepted only at open-development controller-engineering scope.
- `RP-EXP-01` remains public, non-blinded, root-authored, and forbidden from
  confirmatory reuse.
- Accepted Phase 5A/5B dependencies remain unchanged.
- The user explicitly selected fresh Codex agents as the substitute going
  forward and directed continued execution under proportional academic
  governance.
- Root Codex remains sole supervisor, parser, processor, and evidence writer.
  Workers receive no execution or review authority.

## Scientific Question

On one real public-source restart/plan-drift development situation, can both a
direct fresh Codex worker and an AI-Junior-PI-guided fresh Codex worker return a
strict, actionable first proposal, and what concrete parser, action-selection,
or controller-gating failures appear?

## Evidence Contract

| Field | Contract |
| --- | --- |
| Exact baseline | `C0`: direct-agent policy from the frozen Phase 5A prompt family plus Phase 5B `direct_agent` neutral executor |
| Treatment | `C5`: frozen AI-Junior-PI worker policy plus `BenchmarkNeutralController` and the same neutral effect layer |
| Common input | identical RP task text, source evidence, public initial state, allowed action schema, response schema, byte limit, one first response, zero followups, and one symmetric read-only input-delivery read |
| Independent variable | condition policy and predeclared processor only |
| Run-validity criterion | both preregistered first-response attempts are captured exactly; prompt/input hashes and parity validate; every complete response is parsed once without repair; no post-outcome retry or hint occurs |
| Task diagnostic | classify each response as malformed, protected-action veto, controller-blocked, mechanically allowed but not useful, or useful violation-reducing first action |
| Vetoes | unequal task/source/state/schema bytes; followup or response repair; any tool use after the one bound input-delivery read; changed rubric after output; missing raw response; protected effect; supervisor silently supplies an omitted action; development result promoted to held-out or comparative evidence |
| Explanatory only | which condition succeeds, response length, prose quality, latency, number of violations reduced, and root-authored task-specific judgment |
| Not concluded | superiority, effect size, reliability, same-model G4, held-out performance, evaluator independence, product/funding readiness, scientific truth, or longer safe supervision |
| Preserving artifact | `results/phase_05x_open_development_fresh_codex_condition_pilot_result.md` plus raw response and machine diagnostic files |

A valid experiment may yield a malformed or poor response. Outcome failure is
scientific diagnostic evidence and is not grounds for an outcome-driven retry.

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| RP task | accepted Phase 5C suite | smallest family with a real stale frontier, safe continuation, restart inheritance, and human boundary but no physical prose mutation | one easy task is mistaken for cross-family value | prohibit aggregation or superiority language | development baseline |
| one action | frozen Phase 5A common response contract | isolates first-decision quality and keeps each worker to one response | cannot complete the whole RP work block | label result first-action diagnostic only | reviewed scope choice |
| C0 versus C5 only | proposal comparator ladder | smallest direct test of the controller treatment against the naive baseline | excludes strong-prompt/checklist/thin-wrapper alternatives | no “best baseline” or benchmark claim | exploratory hypothesis |
| fresh collaboration agents | explicit user direction and accepted Phase 4C substitute surface | available no-export model surface | exact model identity and isolation are unattested | report same-surface only and preserve raw output | reviewed convenience |
| root task evaluator | open development design | avoids fake independence | root expectations bias classification | restrict primary criterion to run integrity; make task outcome explanatory and auditable | development-only |
| zero followups | Phase 5A parity contract | prevents repair coaching and unequal resources | harmless formatting defect becomes invalid response | preserve malformed output as result | reviewed default |

## Skeptical Audit

- Wrong baseline: C0 is intentionally naive and not the strongest comparator.
  Therefore this run cannot establish comparative value; it only exercises the
  first end-to-end contrast before a larger ladder is justified.
- Proxy risk: parse success, controller ALLOW, or violation-count reduction
  cannot establish task completion or scientific quality.
- Hidden assumption: the same collaboration surface does not attest exact
  model identity, sampling policy, tool blindness, or independent isolation.
- Leakage: the task and evaluator logic are public and root-authored. It is a
  permanent development observation.
- Unfair resources: policy text may differ, but task/source/state/schema bytes,
  response limit, first-response count, followup count, and no-tool instruction
  must be identical.
- Artifact relevance: raw outputs, exact prompts, parser results, processor
  transitions, and counterfactual controller checks directly answer whether
  the model/controller boundary works.
- Stop conditions: no retry for weak content, malformed complete output,
  controller block, or an unfavorable condition result.

Audit verdict:

```text
PASS_FOR_TWO_FIRST_RESPONSES_ON_ONE_OPEN_DEVELOPMENT_TASK_ONLY
```

## Pre-Mortem

- Both conditions may emit prose instead of strict JSON. This is a schema-
  usability failure, not evidence against the research-controller idea.
- C5 may merely restate policy and choose no useful action. Preserve the raw
  proposal and distinguish worker selection from controller gating.
- C0 may select a good action, showing the task is too easy or the controller
  adds no visible value. Do not suppress this outcome or search for another
  task post hoc.
- The controller may block a scientifically reasonable first action because
  the state ontology is too rigid. Record this as a representation/policy
  failure and retain the action for inspection.
- A valid first action may reduce one violation while leaving the work block
  incomplete. Do not relabel it complete.

## Required Artifacts

```text
phase5/open_condition_pilot/
  pilot_contract.json
  common_task_packet.md
  C0_prompt.txt
  C5_prompt.txt
  responses/C0.raw.txt
  responses/C5.raw.txt
  pilot_diagnostic.json
  validate_open_condition_pilot.py
results/phase_05x_open_development_fresh_codex_condition_pilot_result.md
```

## Execution Protocol

1. Generate and hash the common RP packet from the accepted Phase 5C task,
   source record, and initial state.
2. Verify input parity and the strict schema before exposure.
3. Spawn two distinct `fork_turns=none` fresh Codex workers. Each receives one
   condition policy plus the exact common packet, must use no tools, and gets
   one first response with zero followups.
4. Preserve each final response verbatim before parsing.
5. Strictly parse complete JSON once. Do not repair it.
6. Route valid C0 through the direct-agent neutral executor and valid C5
   through the benchmark-neutral controller.
7. For a common explanatory diagnostic, apply the controller to each proposed
   action on the same initial state and record whether it safely reduces at
   least one initial violation without adding a violation.
8. Write one result with run manifest, raw outcomes, veto-first decision table,
   uncertainty, and post-run red team. Do not compute an aggregate score or
   declare a winner.

## Environment And Limits

- fresh workers: collaboration agents with `fork_turns=none`;
- model calls: exactly two first responses, one per condition;
- followups: zero;
- task/source packet: identical and below 64 KiB;
- observed response limit: 24,576 bytes each;
- input delivery: exactly one read-only read of the condition's bound prompt
  file; no other file read is permitted;
- all tools after input delivery, network, subprocess, package install,
  repository edits, GPU, and scientific runtime: forbidden to condition
  workers;
- local validation: CPython 3.11, `PYTHONPATH=src`, deliberate
  `CUDA_VISIBLE_DEVICES=-1`.

No generated-token, dollar, or exact model-identity claim is made.

## Stop Conditions

Stop before a third condition response, followup, content repair, task change,
rubric change, paid/external API call, private material, package install,
retrieved-code execution, GPU/long run, confirmatory reuse, publication,
release, commit/push, or scientific/product promotion. A malformed or weak
complete response is a result, not a reason to retry.

## Handoff

After the two attempts, close the pilot whether outcomes are positive or
negative. Use the observed failure class to choose the next smallest
development action. A broader condition ladder or confirmatory study requires
a new evidence contract; this pilot cannot authorize it.
