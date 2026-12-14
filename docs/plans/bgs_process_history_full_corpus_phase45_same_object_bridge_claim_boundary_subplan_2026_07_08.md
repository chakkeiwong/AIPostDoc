# Phase 45 Subplan: Same-Object Bridge Claim Boundary Surface

Date: 2026-07-08

## Phase Objective

Turn the BGS debugging lesson "cross-implementation evidence is meaningful only
after the object being compared is declared" into a validated local
audit-replicate surface.

The controller should preserve same-object bridge records that say exactly what
two implementations, objects, data/observable sets, parameters, and evidence
classes are being compared before any residual, likelihood, parity, or
scientific interpretation claim is made.

This phase implements or protects audit-replicate milestone:

```text
arc_milestone_03_gate_engine
```

It also prepares the fresh-pilot milestone by preventing future parity claims
from floating free of object identity.

## Entry Conditions

- Phase 44 runtime-rung authoring passed focused tests and mission-control
  validation.
- Lane state points to TD09 same-object bridge claim-boundary as the next
  local-only frontier.
- No pydsge, Dynare, public retrieval, broad MCMC, or source-model edit
  authorization is active for this phase.

## Required Artifacts

- `src/dynaremcp/audit_replicate.py` patched with a same-object bridge ledger,
  writer, and validator.
- `src/dynaremcp/cli.py` patched with
  `dynaremcp audit-replicate same-object-bridge`.
- `tests/test_audit_replicate_cli.py` patched with focused bridge coverage.
- Tool traceability refreshed so TD09 reflects the local surface.
- Phase result record under
  `docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/`.
- Lane state updated after checks pass.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the controller require explicit same-object bridge records before cross-implementation claims are interpreted? |
| Comparator | Existing `object_surfaces.jsonl` and `validation_rungs.jsonl` mention scoped bridges, but there is no dedicated bridge ledger or authoring command. |
| Primary pass criterion | A CLI command can append a same-object bridge record with object id, left/right implementation, parameter/data/observable mapping status, evidence class, allowed claims, forbidden claims, and nonclaims. |
| Veto diagnostics | Missing implementation side; unknown mapping status; allowed claim overstates exact equality; forbidden claim lacks final/replication boundary; malformed rows validate. |
| Explanatory diagnostics | Bridge row count, evidence class, mapping statuses, traceability status counts. |
| Not concluded | No runtime parity was computed; no function-level equality; no final BGS truth; no exact replication; no product readiness. |
| Preserved artifact | `same_object_bridges.jsonl` plus tests and Phase 45 result record. |

## Skeptical Plan Audit

- Wrong baseline risk: treating the existing object surface as enough. Mitigation:
  create a separate bridge ledger with two implementation sides and mapping
  statuses.
- Proxy metric risk: a bridge record could be mistaken for successful parity.
  Mitigation: artifact mode and forbidden-claim requirements say no runtime
  equality has been computed.
- Hidden assumption risk: "same object" could be asserted without mapping data,
  parameters, and observables. Mitigation: explicit mapping-status fields are
  required.
- Artifact-not-answering-question risk: a generic note would not constrain
  future claims. Mitigation: command, validator, and tests must execute.

Audit verdict:

```text
PASS_LOCAL_BRIDGE_LEDGER_ONLY
```

## Forbidden Claims And Actions

- Do not run pydsge, Dynare, public retrieval, posterior, broad MCMC, or source
  model edits.
- Do not claim bridge success means likelihood equality or scientific truth.
- Do not claim product readiness, universal paper replication, or exact BGS
  replication.

## Exact Handoff Conditions

Next phase may begin only if:

- focused tests pass;
- mission-control validators pass;
- malformed same-object bridge rows are rejected;
- a probe run can append a scoped bridge record and still validate;
- Phase 45 result records the remaining limitation.

## Stop Conditions

Stop only if:

- implementation would require actual runtime/public retrieval authorization;
- local tests fail with no obvious repair after focused debugging;
- validator/state drift appears and cannot be fixed locally; or
- the local same-object bridge surface passes and the next frontier is recorded.
