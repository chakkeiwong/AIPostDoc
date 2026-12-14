# AI Postdoc Workbench Product One-Pager

Date: 2026-05-27

Artifact:

```text
product_one_pager.md
```

## Unit Contract

Define the product, target user, MVP promise, non-MVP boundary, first build path, and success test
before any product design prose is generated.

## Product

Product name:

```text
AI Postdoc Workbench
```

One-line promise:

```text
A stateful research-control workbench that forces serious AI-assisted research work through
objective contracts, defect-to-product responses, blocking diagnostics, scoped review, and frontier
persistence before it can produce product or thesis prose.
```

The product is not a document generator with stricter rules. It changes reachable behavior: an
incomplete defect response blocks advancement, records the repair target, and resumes the same unit
after outage.

## Target User

Primary user:

```text
PI or senior researcher supervising a long-running modeling/writing project with AI agents.
```

Secondary user:

```text
research engineer implementing and maintaining the Workbench.
```

## Primary Pain

The PI can receive excellent diagnostic prose after a weak artifact has already been generated. The
system needs to stop bad advancement at the moment the missing product artifact is detected.

## MVP Promise

PATH-A MVP:

```text
Closed-loop local Workbench CLI/library for one active project.
```

The MVP admits an objective, creates/repairs defect responses, runs blocking diagnostics, routes a
scoped review, records the next frontier, and resumes the same frontier after interruption.

## First Build Path

Recommended first path:

```text
PATH-A: local CLI/library Workbench in the repository.
```

First build slice:

```text
ObjectiveContract + DefectResponse + StepVerdict + Product Response Board CLI + append-only
frontier persistence + EVAL-01/EVAL-07 tests.
```

Why first:

The current failure is not missing UI polish or missing large-scale retrieval. It is the agent
advancing while required product artifacts are absent. PATH-A directly changes that behavior with
the smallest testable state loop.

## Non-MVP Boundary

Out of MVP:

- production web UI;
- full evidence retrieval;
- full MCP orchestration service;
- IDE plugin;
- automatic theorem or model correction;
- BGS correction;
- production deployment;
- implementation readiness claims.

## Success Test

The MVP succeeds as a product design target if EVAL-01 and EVAL-07 are implementable from the
package:

- EVAL-01: a defect response missing `surface_id` and `ticket_id` returns
  `BLOCK_WITH_SAME_ARTIFACT_REPAIR` and blocks prose.
- EVAL-07: a resumed session loads the saved `FrontierItem` and continues the mandatory next unit
  instead of starting a broad rewrite.

## Artifact-Local Diagnostics

| veto check | result |
| --- | --- |
| no product name | clear |
| no target user | clear |
| no primary pain | clear |
| no MVP promise | clear |
| no non-MVP boundary | clear |
| no first build path | clear |
| no success test | clear |
| implementation readiness claimed | clear |

## Final Verdict

```text
PASS
```

## Explicit Non-Claims

This one-pager does not claim PATH-A code exists, EVAL tests have run, implementation readiness,
production readiness, Phase 7 acceptance, BGS correctness, or corrected-model status.
