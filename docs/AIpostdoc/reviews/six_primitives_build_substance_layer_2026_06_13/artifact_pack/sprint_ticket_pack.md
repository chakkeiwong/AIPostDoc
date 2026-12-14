# Sprint Ticket Pack

Date: 2026-06-13

Artifact:

```text
sprint_ticket_pack.md
```

## Unit Contract

Translate the six-primitives design into first-build planning tickets. Each ticket must identify
component, proposed module, input/output, acceptance check, linked fixture, and non-MVP exclusions.

These tickets are planning artifacts only.

## Proposed Module Layout

```text
src/ai_postdoc_workbench/contracts.py
src/ai_postdoc_workbench/claim_gate.py
src/ai_postdoc_workbench/handoff.py
src/ai_postdoc_workbench/drift_repair.py
src/ai_postdoc_workbench/human_inbox.py
src/ai_postdoc_workbench/fixtures.py
src/ai_postdoc_workbench/state_store.py
src/ai_postdoc_workbench/cli.py
tests/eval/
```

These paths are proposed first-build targets, not existing-file claims.

## Tickets

| ticket | primitive | proposed module | input -> output | acceptance check | linked fixture |
| --- | --- | --- | --- | --- | --- |
| S1-01 | Contract Register | `contracts.py` | `ContractPayload -> ContractRecord` | missing pass condition/non-claims blocks admission | FX-01 |
| S1-02 | Decision Boundary And Claim Gate | `claim_gate.py` | `ProposedAction + EvidenceCard -> ClaimBoundaryVerdict` | blocked action cannot appear as recommendation | FX-02 |
| S1-03 | Durable State And Handoff Ledger | `handoff.py`, `state_store.py` | `BoundaryVerdict + FrontierPayload -> HandoffLedger + restart.json` | missing forbidden restart/evidence limit blocks | FX-03 |
| S1-04 | Drift / Blocker Analyzer And Safe Repair Loop | `drift_repair.py` | `PlanRow + ArtifactDelta -> DriftVerdict` | fixable drift requires visible patch and focused checks | FX-04 |
| S1-05 | Human Decision Inbox | `human_inbox.py` | `DecisionContext -> HumanDecisionPacket` | packet must name options, consequences, paused actions | FX-05 |
| S1-06 | Evaluation And Negative-Control Fixture Support | `fixtures.py` | `FixturePayload -> EvaluationFixture` | no negative control means not testable | FX-06 |
| S1-07 | Cross-primitive state persistence | `state_store.py` | `state event -> append-only JSONL + latest snapshot` | resume loads open frontier and forbidden actions | FX-03, FX-04 |
| S1-08 | Operator CLI skeleton | `cli.py` | CLI commands -> state updates/verdicts | can create contract, evaluate claim, write handoff, create fixture | FX-01 to FX-06 |

## Day-One Hard Core

The first sprint should not treat all eight tickets as equally urgent. The hard core is:

| ticket | reason it is day-one |
| --- | --- |
| S1-01 | creates the authorized decision contract |
| S1-02 | blocks unsupported next actions |
| S1-03 | persists allowed and forbidden restart state |
| S1-06 | makes the proof rejectable with a negative control |
| S1-07 | stores and resumes the state |
| S1-08 | exposes the smallest operator path |

Deferred companion tickets:

| ticket | why deferred |
| --- | --- |
| S1-04 | repair-loop classification matters after the hard-core block/restart path exists |
| S1-05 | human-decision packets matter after the first blocked action and restart can be shown |

## First Build Order

1. Implement typed dataclasses or schema objects for the six state objects.
2. Implement pure validators for ContractRecord, ClaimBoundary, HandoffLedger, and EvaluationFixture.
3. Implement JSONL state store and restart snapshot writer.
4. Implement minimal CLI commands that call validators and write markdown/JSON artifacts.
5. Implement fixture tests FX-01 to FX-06 as unit tests against validators and state transitions.
6. Add DriftVerdict repair result shape and review-round counter.
7. Add HumanDecisionPacket generator.
8. Only after these pass, consider a richer UI or MCP integration.

## Non-MVP Exclusions

- production web UI;
- cloud deployment;
- full MCP orchestration service;
- automatic literature retrieval;
- automatic scientific/model correctness;
- Dynare, pydsge, runtime, `.mod`, or YAML work;
- funding submission workflow;
- unsupervised long-run autonomy.

## Artifact-Local Diagnostics

| check | result |
| --- | --- |
| at least one ticket per primitive | PASS |
| ticket names module | PASS |
| ticket names input/output | PASS |
| ticket names acceptance check | PASS |
| ticket links fixture | PASS |
| first build order present | PASS |
| non-MVP exclusions present | PASS |
| implementation readiness not claimed | PASS |

## Final Verdict

```text
PASS
```

This ticket pack is not an implementation plan approval. It does not claim code exists or tests
pass.
