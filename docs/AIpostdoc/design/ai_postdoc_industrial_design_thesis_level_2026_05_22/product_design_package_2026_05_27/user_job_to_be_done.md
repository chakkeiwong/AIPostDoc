# User Job-To-Be-Done Brief

Date: 2026-05-27

Artifact:

```text
user_job_to_be_done.md
```

## Unit Contract

Make the researcher workflow concrete before defining surfaces, schemas, APIs, fixtures, or product
design prose.

## Named User

Primary user persona:

```text
Dr. Lin, a PI supervising an AI-assisted computational economics project with many partial
artifacts, agent-generated drafts, reviews, reset memos, and build logs.
```

Secondary user persona:

```text
Maya, a research engineer asked to implement the first Workbench slice and keep the agent from
generating polished but non-buildable product prose.
```

## Triggering Situation

Dr. Lin returns after an outage or review and asks the agent to continue. The repository contains a
thesis candidate, accepted narrow reviews, unresolved implementation-spec frontiers, and a known
failure pattern: diagnostics were good but execution still produced weak product artifacts.

## Current Workaround

Dr. Lin writes longer prompts with increasingly strict warnings. The agent complies locally, but the
same failure returns because the prompt does not create a durable product-state object that blocks
advancement.

## Desired Outcome

Dr. Lin wants the agent to behave like a junior PI/product lead:

1. identify the active objective and non-claims;
2. transform a case defect into a user pain;
3. force a product capability, surface, component, schema, API, ticket, and test;
4. block the same unit if anything is missing;
5. record review scope and next frontier;
6. generate product prose only from accepted artifacts.

Maya wants a first sprint she can estimate from module paths, payload examples, fixture inputs, and
acceptance tests.

## Workflow Steps

| step | user action | Workbench response | artifact consequence |
| --- | --- | --- | --- |
| 1 | Start or resume project. | Loads or creates `ObjectiveContract`. | Active lane, artifact, target, and non-claims are visible. |
| 2 | Add defect: "diagnostics did not control execution." | Creates incomplete `DefectResponse`. | Missing fields are visible. |
| 3 | Fill pain/capability. | Checks whether capability is user-visible. | Governance slogans are rejected. |
| 4 | Fill surface/component/schema/API/ticket/test. | Runs `evaluate_step`. | Missing links block with same-row repair target. |
| 5 | Repair same row. | Reruns diagnostic. | `StepVerdict` moves from block to pass. |
| 6 | Route review. | Creates scoped `ReviewEvent`. | Acceptance cannot transfer to stronger targets. |
| 7 | Record frontier. | Stores `FrontierItem`. | Resume starts from the exact next action. |
| 8 | Generate product design doc. | Allowed only after artifact package acceptance. | Product prose cites artifact basis. |

## Pain Severity

| pain | severity | evidence source |
| --- | --- | --- |
| Good critique arrives after weak prose. | high | PI critique and accepted review frontier. |
| Appendix/archive material can return as filler. | high | prior appendix-reader critique. |
| Review acceptance becomes a soft stop. | high | post-acceptance weakness controller. |
| Builder cannot estimate first sprint. | high | implementation-spec frontier. |
| Case-study evidence dominates product design. | medium | product-spine repair history. |

## Artifact-Local Diagnostics

| veto check | result |
| --- | --- |
| no named user | clear |
| no triggering situation | clear |
| no current workaround | clear |
| no desired outcome | clear |
| no workflow steps | clear |
| no pain severity | clear |
| no evidence source | clear |
| case-study defect listed without user pain | clear |

## Final Verdict

```text
PASS
```

## Explicit Non-Claims

This brief does not claim implementation readiness, production readiness, PATH-A code existence,
Phase 7 acceptance, BGS correctness, or corrected-model status.
