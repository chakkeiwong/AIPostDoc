# Phase 1 Subplan: Controller Contracts And Module Boundary

Date: 2026-07-11

Status: `ACTIVE`

## Objective

Create the smallest typed, serializable controller contract surface needed by
the deterministic PR-01 vertical slice, outside the legacy CLI. This phase does
not execute a work block or claim G1.

## Entry Conditions

- Phase 0 result is `ACCEPTED_G0_CONTROL_PLANE_ONLY`.
- Mission control and the active binding validate.
- Existing fixture commands remain compatibility surfaces.
- No model/API, network, install, runtime, or model-file action is required.

## Skeptical Audit

- Wrong baseline risk: this is compared with the legacy fixture-bound data
  path, not with HBP results.
- Proxy risk: dataclasses and serialization tests cannot establish a controller
  loop; P1 closes only when strict boundaries are executable in isolation.
- Architecture risk: avoid a generic scheduler/framework. Add only contracts
  consumed by P2.
- Hidden authority risk: worker action schemas must have no verdict or
  authorization field.
- Environment risk: Python standard library and existing pytest only.

The phase audit passes because it is a local engineering prerequisite with a
bounded API and no scientific or external-execution claim.

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Frozen dataclasses plus explicit JSON conversion | Existing standard-library project style | Small auditable contract without dependency | Implicit unserializable state | round-trip tests | reviewed |
| Exact text replacement action | Master program hypothesis | Smallest bounded real write for P2 | ambiguous anchor | exact-one-match validation tests | hypothesis |
| Relative POSIX target path | Run-directory contract | Portable persisted identifier | traversal or absolute escape | parser rejection tests | reviewed |
| Worker proposes, controller decides | Proposal authority model | Prevents self-authorization | action payload smuggles verdict | unknown/forbidden-field rejection | reviewed |

## Files Expected To Change

- `src/dynaremcp/ai_junior_pi_contracts.py`
- `src/dynaremcp/ai_junior_pi_adapters.py`
- `src/dynaremcp/ai_junior_pi_validation.py`
- `tests/test_ai_junior_pi_closed_loop.py`
- mission-control binding/state/registry for the next phase
- this program's ledger, P1 result, and P2 subplan

`ai_junior_pi_controller.py` may contain interface skeletons only if necessary;
the transition engine belongs to P2.

## Required Contract Delta

Define immutable records with strict `from_dict` validation and `to_dict`:

- `WorkBlockContract`
- `Observation`
- `TextReplacement`
- `ProposedAction`
- `GateDecision`
- `SideEffectRecord`
- `TransitionRecord`
- `RestartState`

Action types are exactly:

```text
repair_target_document
prepare_review_packet
request_human_decision
stop_with_restart
```

`repair_target_document` requires one replacement and an expected observation
SHA-256. Other actions forbid edits. Unknown fields fail closed. There is no
field for `gate_status`, `verdict`, `authorized`, shell command, model file, or
runtime request.

Define protocols:

```text
WorkerAdapter.propose(request) -> ProposedAction
TargetAdapter.observe(target, contract) -> Observation
TargetAdapter.preview(observation, action) -> bytes
TargetAdapter.apply(observation, action) -> SideEffectRecord
GatePolicy.decide(contract, observation, action) -> GateDecision
```

Add a recorded structured worker adapter that returns preloaded
`ProposedAction` objects. It is test substrate only and performs no external
execution.

## Required Checks

- Round-trip every record.
- Reject missing and unknown fields.
- Reject worker authority/verdict fields.
- Reject unknown action types.
- Reject repair without exactly one edit or expected hash.
- Reject edits on non-repair actions.
- Reject absolute, traversal, empty, or non-POSIX target paths.
- Verify no module imports fixture constants or the legacy worker grammar.
- Run existing AI Junior PI focused tests after new tests pass.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Is there a strict controller contract that separates worker proposals, gate authority, target effects, and persisted transitions? |
| Baseline | Legacy fixture constants and phrase extraction inside `ai_junior_pi_cli.py` |
| Primary criterion | Strict records/protocols pass positive and negative tests without fixture IDs, phrase matching, or worker authority |
| Vetoes | Unknown fields accepted, verdict/authority accepted from worker, unsafe path accepted, arbitrary command surface, fixture import |
| Explanatory | Number of records or test cases |
| Not concluded | Controller loop, physical target repair, restart, G1, or product capability |

## Forbidden Claims And Actions

- No work-block execution or target mutation.
- No CLI command yet unless only dispatch scaffolding is necessary.
- No subprocess, shell, model/API, network, runtime, or model-file action.
- No G1 or product claim.

## Handoff To Phase 2

P2 begins only when strict contract tests and existing focused tests pass. The
P2 subplan must name the exact disposable target content, required repair,
precondition evaluator, transition order, atomic-write rule, and provisional
G1 artifact paths.

## Repair Loop

Patch the same contracts/tests for any known safe failure. Do not broaden the
schema to make malformed actions pass. Review a material authority or module
boundary change before proceeding.

## Stop Conditions

- A safe contract requires arbitrary worker commands or worker-owned verdicts.
- Existing unrelated changes overlap the new modules/tests.
- Compatibility would require changing legacy fixture behavior in P1.
- Pass criteria would need weakening.

