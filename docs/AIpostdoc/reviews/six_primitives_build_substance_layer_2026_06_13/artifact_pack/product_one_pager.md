# AI-PostDoc Workbench Six-Primitives Product One-Pager

Date: 2026-06-13

Artifact:

```text
product_one_pager.md
```

## Unit Contract

Define the concrete product behind the six-primitives proposal before any further persuasive prose
or product-readiness claim is made.

## Product

Product name:

```text
AI-PostDoc Workbench
```

One-line promise:

```text
A checkpoint workbench that turns AI-assisted research artifacts into explicit contracts,
claim boundaries, handoff state, repair loops, human decisions, and rejectable evaluation fixtures.
```

The Workbench is not a smarter prompt, a skill file, or a prettier reset memo. A prompt can ask for
careful behavior. The Workbench stores typed state, checks transitions, blocks forbidden next
actions, routes human decisions, and preserves a restart frontier that the next session must obey.

## First User

Primary user:

```text
PI or senior research lead supervising AI-assisted scholarly or research-engineering work.
```

Secondary user:

```text
research engineer or agent supervisor building the local Workbench harness.
```

## First Workflow

The first workflow is deliberately small:

```text
intake a work product -> bind decision contract -> run claim/boundary gate
-> create or repair handoff state -> classify drift/blocker
-> route human decision or allowed repair -> write evaluation fixture -> save restart frontier
```

Example first work product:

```text
a grant abstract that sounds nearly ready but lacks aims, feasibility evidence, evaluation plan,
budget logic, and risk mitigation.
```

Expected Workbench result:

```text
block internal-review packet preparation, route same-artifact repair, preserve forbidden restart.
```

## MVP Hypothesis

Recommended MVP path:

```text
local CLI/library plus markdown/JSON state package for one repository and one active work product.
```

Why this first:

The observed failure is not lack of prose generation. It is wrong next-action authorization after
good-looking prose. A local stateful harness can test that failure with the smallest surface area.

## Six Primitives

| primitive | product role |
| --- | --- |
| Contract Register | captures the authorized decision before work begins |
| Decision Boundary And Claim Gate | blocks claims/actions unsupported by current evidence |
| Durable State And Handoff Ledger | preserves allowed and forbidden restart state |
| Drift / Blocker Analyzer And Safe Repair Loop | classifies drift and permits bounded repair |
| Human Decision Inbox | packages true human choices with paused actions and consequences |
| Evaluation And Negative-Control Fixture Support | turns product claims into rejectable fixtures |

## First Success Test

The MVP succeeds as a design target if a serious prompt/skill-file baseline can name missing
evidence yet still recommend the wrong next action, while Workbench blocks that recommendation,
records the evidence limit, and resumes to the repair frontier.

## Non-MVP Boundary

Out of scope for this layer:

- production web UI;
- cloud deployment;
- multi-user permissions;
- automatic scientific correctness;
- BGS model correction;
- Dynare/pydsge runtime work;
- `.mod` or YAML creation;
- funding or panel readiness;
- implementation readiness.

## Artifact-Local Diagnostics

| check | result |
| --- | --- |
| product named | PASS |
| first user named | PASS |
| first workflow concrete | PASS |
| six primitives mapped to product roles | PASS |
| MVP hypothesis stated as hypothesis | PASS |
| prompt/skill baseline treated seriously | PASS |
| non-MVP boundary present | PASS |

## Final Verdict

```text
PASS
```

This one-pager is product-design substrate only. It does not claim product capability,
implementation readiness, production readiness, funding readiness, proposal acceptance, thesis
progress, BGS correctness, runtime/model-file authorization, `.mod`/YAML authorization, or
unsupervised AI-PostDoc autonomy.
