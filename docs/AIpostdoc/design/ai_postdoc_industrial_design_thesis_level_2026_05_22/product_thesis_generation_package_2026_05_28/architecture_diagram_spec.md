# Architecture Diagram Specification

## Unit Contract

Create a readable architecture diagram specification or text-equivalent diagram with nodes, edges,
state objects, and boundaries.

## Text-Equivalent Diagram

```text
User / PI
  |
  | start task, name target, name non-claims
  v
IntakeContractController
  owns: ObjectiveContract
  API: admit_task(payload)
  veto: wrong lane, forbidden target, missing reader delta
  |
  | creates active objective
  v
ProductResponseBoard
  owns: DefectResponse, SurfaceSpec
  API: add_defect(contract_id, payload), repair_defect(defect_id, patch)
  veto: defect row lacks pain, capability, surface, component, data object, API, ticket, or test
  |
  | sends candidate object for evaluation
  v
ClosedLoopStepController
  owns: StepVerdict
  API: evaluate_step(contract, object)
  veto: advancement_allowed=false unless diagnostic PASS
  |
  | PASS routes to review; BLOCK returns same-artifact repair target
  v
ReviewAuthorityLedger
  owns: ReviewEvent
  API: route_review(artifact_set, target, comparator)
  veto: review target exceeds artifact authority
  |
  | records scoped verdict and blocked claims
  v
FrontierQueue + PersistenceStore
  owns: FrontierItem, event_log.jsonl, versioned object files
  API: record_frontier(review_event, next_action), resume_frontier(workspace_path)
  veto: closed frontier with unresolved veto
```

PATH-A boundary:

```text
inside MVP: local CLI/library, JSON files, append-only event log, EVAL-01/EVAL-07 tests
outside MVP: web UI, IDE plugin, full MCP orchestration, automatic theorem/model correction,
production deployment, implementation readiness
```

## Diagnostic Checklist

| check | verdict |
| --- | --- |
| Diagram has nodes and edges | PASS |
| Components map to state objects | PASS |
| Components map to APIs | PASS |
| PATH-A boundary clear | PASS |
| Implementation readiness not claimed | PASS |

## Same-Artifact Repair Log

```text
No repair required.
```

## Final Verdict

```text
PASS
```
