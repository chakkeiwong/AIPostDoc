# Build Path Decision Log

Date: 2026-06-13

Artifact:

```text
build_path_decision_log.md
```

## Unit Contract

Compare plausible build paths and select the recommended first path for the six-primitives layer.
The decision must be useful to a builder while preserving non-readiness boundaries.

## Options

| option | path | core idea | why maybe | main risk | verdict |
| --- | --- | --- | --- | --- | --- |
| ARCH-A | Local CLI/library plus file-state package | Build typed state objects, validators, markdown/JSON artifacts, and minimal CLI in one repo. | Smallest way to test whether Workbench changes next-action authorization. | Less visually impressive than a UI. | recommended MVP hypothesis |
| ARCH-B | Document-plugin / skill-harness layer | Package prompts, skills, templates, and validators around existing agents. | Quick adoption and close to current workflow. | May remain prompt-like if state and transition checks are weak. | useful companion, not first proof |
| ARCH-C | Full MCP-orchestrated workbench service | Route tools, reviewers, evidence stores, and UI through a service layer. | Closest to a mature platform. | Too broad before primitive behavior is proven. | later path |

## Decision

Recommended first path:

```text
ARCH-A: local CLI/library plus file-state package
```

## Rationale

The skeptical question is not whether the team can write a beautiful proposal or a skill file. The
question is whether the product can make a forbidden next action unavailable. ARCH-A attacks that
question directly with typed objects and validators:

- ContractRecord blocks work without an authorized decision.
- ClaimBoundary blocks unsupported recommendations.
- HandoffLedger refuses reset state without forbidden restarts and evidence limits.
- DriftVerdict separates safe repair from human direction.
- HumanDecisionPacket turns ambiguity into one answerable decision.
- EvaluationFixture rejects proof stories without negative controls.

ARCH-B is attractive because it is easy to adopt, but it is dangerous as the first proof: a
templated prompt can imitate the wording while still letting the wrong action through. ARCH-C is
the eventual workbench shape, but it would hide the central proof inside infrastructure.

## First Build Slice

```text
contracts.py + claim_gate.py + handoff.py + fixtures.py + state_store.py + minimal CLI
```

First rejectable behavior:

```text
The grant-abstract fixture must block internal-review packet preparation even when a prompt-style
baseline mentions all the missing evidence.
```

Hard-core state objects:

```text
ContractRecord, ClaimBoundary, HandoffLedger, EvaluationFixture
```

Deferred companion objects:

```text
DriftVerdict, HumanDecisionPacket
```

This split keeps the first proof small. Drift repair and human-decision routing are important to the
full Workbench, but the first build should prove the central claim: a forbidden next action becomes
unavailable and the restart state preserves that fact.

## Artifact-Local Diagnostics

| check | result |
| --- | --- |
| at least three architecture options | PASS |
| recommended path selected | PASS |
| rationale tied to skeptical prompt/skill objection | PASS |
| first build slice named | PASS |
| first rejectable behavior named | PASS |
| implementation readiness avoided | PASS |

## Final Verdict

```text
PASS
```

This decision log selects a design path only. It does not authorize implementation or claim
readiness.
