# Product Decision Log And Build-Path Comparison

Date: 2026-05-27

Artifact:

```text
product_decision_log.md
```

## Unit Contract

Compare build paths and choose the MVP path using explicit product criteria. Record rejected-path
reasons and open questions.

## Decision Criteria

| criterion | meaning | weight |
| --- | --- | --- |
| behavior change speed | how quickly the path stops prose-before-artifact failure | high |
| builder estimability | whether a small team can estimate the first sprint | high |
| testability | whether EVAL fixtures can be made into tests early | high |
| scope control | whether the path avoids implementation-readiness overclaim | high |
| user visibility | whether PI can see and act on state | medium |
| future extensibility | whether the path supports later MCP/IDE expansion | medium |

## Build Path A: Local Workbench CLI/Library

First build:

```text
ObjectiveContract, DefectResponse, StepVerdict, Product Response Board CLI, append-only
persistence, FrontierQueue, EVAL-01 and EVAL-07.
```

Advantages:

- fastest route to behavior change;
- directly blocks missing product artifacts;
- fixtures map cleanly to unit tests;
- no production web UI needed;
- local repository state matches current agent workflow.

Risks:

- less visually persuasive than a UI;
- CLI ergonomics may obscure product surface unless examples are clear.

Decision:

```text
SELECTED MVP PATH
```

## Build Path B: MCP Orchestration Service

First build:

```text
service coordinating DynareMCP, MathDevMCP, review runner, evidence tools, and artifact state.
```

Advantages:

- strong long-term tool boundary story;
- can unify multiple agents and validators.

Risks:

- too much infrastructure before first product loop;
- harder to test before state contract stabilizes;
- can drift into platform architecture instead of first sprint behavior.

Decision:

```text
REJECT FOR MVP; KEEP AS PATH-A EXTENSION
```

## Build Path C: IDE / Research Editor Plugin

First build:

```text
editor panel showing objective, defect responses, diagnostics, review scope, and frontier queue.
```

Advantages:

- strong user visibility;
- natural authoring workflow;
- could make product surfaces intuitive.

Risks:

- UI work before object/state semantics;
- can become presentation layer over weak control loop;
- difficult to prove doc-generator separation early.

Decision:

```text
REJECT FOR MVP; REVISIT AFTER CLI STATE LOOP WORKS
```

## Recommended MVP

```text
PATH-A: Local Workbench CLI/library
```

Why:

PATH-A is the smallest path that can make the diagnostic control execution. It turns the central
failure into a unit-testable behavior: incomplete product artifacts block the same unit and resume
state is preserved.

## Rejected-Path Reasons

| path | rejected for MVP because | still useful when |
| --- | --- | --- |
| PATH-B MCP service | orchestration expands scope before first product-state loop exists | PATH-A state objects and review authority are stable |
| PATH-C IDE plugin | interface polish can hide missing object/API/test semantics | CLI/library behavior is validated and needs a richer user surface |

## Open Questions

- Should `.ai_postdoc_workbench/` be a hidden local state directory or a visible design artifact
  directory during early development?
- Should `StepVerdict` and `PackageVerdict` be one schema or separate schemas?
- Should CLI commands write JSON only, or also render a human-friendly table?
- Which existing DynareMCP package namespace should host `ai_postdoc_workbench` if code is later
  authorized?

## Artifact-Local Diagnostics

| veto check | result |
| --- | --- |
| fewer than three build paths | clear |
| no decision criteria | clear |
| no recommended MVP path | clear |
| rejected paths lack reasons | clear |
| comparator lacks dimensions | clear in companion rubric |
| comparator lacks thresholds | clear in companion rubric |
| comparator lacks negative controls | clear in companion rubric |
| comparator lacks authority to veto package/document acceptance | clear in companion rubric |

## Final Verdict

```text
PASS
```

## Explicit Non-Claims

This decision log does not claim code exists, tickets have been estimated, tests pass,
implementation readiness, production readiness, Phase 7 acceptance, BGS correctness, or
corrected-model status.
