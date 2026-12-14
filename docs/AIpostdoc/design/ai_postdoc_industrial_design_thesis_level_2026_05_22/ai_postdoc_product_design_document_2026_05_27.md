# AI Postdoc Workbench Product Design Document

Date: 2026-05-27

Status:

```text
product design document generated from accepted artifact package; not implementation readiness
```

Accepted source package:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/product_design_package_2026_05_27/
```

Package review:

```text
docs/AIpostdoc/reviews/junior_pi_product_design_2026_05_27/product_design_package_builder_actionability_claude_review.md
```

## 1. Product Summary

Source artifacts:

```text
product_one_pager.md
product_decision_log.md
```

The AI Postdoc Workbench is a stateful research-control workbench for serious AI-assisted research
projects. Its first job is to stop the agent from converting good diagnostics into weak prose. It
does this by making objective contracts, defect responses, diagnostic verdicts, review authority,
and frontier state explicit before product or thesis prose can advance.

The product is not a document generator with stricter prompting. A document generator can imitate
careful language. The Workbench changes state: it blocks incomplete product responses, records
same-artifact repair targets, prevents review-target transfer, and resumes from the saved frontier
after interruption.

## 2. Target User And Job-To-Be-Done

Source artifact:

```text
user_job_to_be_done.md
```

Primary user: a PI or senior researcher supervising long-running modeling and writing work with AI
agents.

Secondary user: a research engineer asked to implement the first Workbench slice.

Job-to-be-done:

```text
When a research project accumulates reviews, partial drafts, failed gates, local successes, reset
memos, and tempting prose, help the researcher decide the next safe action, what cannot be claimed,
what product artifact is missing, and what a builder should implement first.
```

The current workaround is increasingly strict prompting. The product replaces prompt repetition
with durable project state and blocking transitions.

## 3. MVP And Non-MVP

Source artifacts:

```text
product_one_pager.md
product_decision_log.md
sprint_ticket_pack.md
```

MVP:

```text
PATH-A: local Workbench CLI/library for one active repository project.
```

First build slice:

```text
ObjectiveContract + DefectResponse + StepVerdict + Product Response Board CLI + append-only
frontier persistence + EVAL-01/EVAL-07 tests.
```

The MVP admits an objective, creates or repairs a defect response, runs a blocking diagnostic,
routes scoped review, records the next frontier, and resumes from that frontier after outage.

Non-MVP:

- production web UI;
- IDE plugin;
- MCP orchestration service;
- full evidence retrieval;
- automatic theorem or model correction;
- BGS correction;
- production deployment;
- implementation readiness.

## 4. Build-Path Comparison

Source artifact:

```text
product_decision_log.md
```

| path | first build | decision | reason |
| --- | --- | --- | --- |
| PATH-A local Workbench CLI/library | objective, defect response, diagnostic verdict, frontier persistence | selected MVP | smallest path that changes advancement behavior and supports early EVAL tests |
| PATH-B MCP orchestration service | service across DynareMCP, MathDevMCP, review, evidence tools | reject for MVP | too much infrastructure before state semantics stabilize |
| PATH-C IDE/research-editor plugin | visible authoring panel | reject for MVP | UI can hide missing object/API/test semantics |

Recommendation:

```text
Build PATH-A first.
```

PATH-A is selected because the central failure is advancement with missing product artifacts. That
failure can be tested locally without UI polish or distributed orchestration.

## 5. Product Surfaces And Workflows

Source artifact:

```text
surface_pack.md
```

### Intake Contract Panel

Purpose: start or resume the correct lane and make non-claims visible.

Primary command:

```text
ai-postdoc workbench start --lane industrial-design \
  --artifact docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ \
  --target product_design_package_builder_actionability_review
```

State shown: objective id, lane, active artifact, target class, intended reader, non-claims, stop
condition, open frontier.

Failure recovery: wrong lane or missing target blocks before creating downstream artifacts.

### Product Response Board

Purpose: turn one defect into a buildable product response.

Workflow:

```text
defect add -> fill pain -> fill capability -> fill surface/component/data/API/ticket/test
-> diagnose -> repair same row if blocked -> rerun diagnostic
```

State shown: missing fields, last veto, status, repair target.

Failure recovery: missing product links return `BLOCK_WITH_SAME_ARTIFACT_REPAIR`.

### Diagnostic Runner

Purpose: decide whether the current object can advance.

State shown: failed vetoes, required fields, repair target, advancement flag.

Failure recovery: failed diagnostic points to the exact artifact to repair.

### Review Router And Authority Ledger

Purpose: route artifact sets to review while preserving target scope.

State shown: review target, artifact set, comparator used, verdict, accepted scope, blocked claims,
next frontier.

Failure recovery: missing comparator or stronger target request blocks review routing.

### Research Frontier Queue

Purpose: resume the next safe action after review, block, outage, or context reset.

State shown: frontier id, action, why next, dependencies, open vetoes, safe-to-execute flag.

Failure recovery: unresolved veto keeps the same frontier active.

## 6. Components

Source artifacts:

```text
surface_pack.md
schema_pack.md
api_pack.md
sprint_ticket_pack.md
```

| component | owns | first module |
| --- | --- | --- |
| IntakeContractController | objective admission and lane/target validation | `contracts.py` |
| ProductResponseBoard | defect creation, field filling, same-row repair | `defect_response.py`, `cli.py` |
| ClosedLoopStepController | pass/block diagnostics and advancement gate | `diagnostics.py` |
| ReviewAuthorityLedger | scoped review events and target-transfer prevention | `review_router.py` |
| FrontierQueue | next action, stop reason, resume behavior | `frontier_queue.py`, `persistence.py` |
| ProductDesignDocGenerator | accepted-artifact basis for design document | `design_doc_basis.py` |
| EvidenceDecisionFilter | body admission only through product consequence | `diagnostics.py` |

## 7. Data And State Model

Source artifact:

```text
schema_pack.md
```

Core objects:

- `ObjectiveContract`: lane, artifact, target, reader, required delta, non-claims, status.
- `DefectResponse`: defect, pain, capability, surface, component, data object, API, ticket, test,
  status.
- `SurfaceSpec`: user goal, entry state, visible state, action path, failure recovery, downstream
  consequence.
- `StepVerdict`: pass/block/true-blocker result, failed vetoes, repair target, advancement flag.
- `ReviewEvent`: target, artifact set, comparator used, verdict, authority scope, blocked claims.
- `FrontierItem`: action, why next, dependencies, open vetoes, safe-to-execute, stop reason.
- `MvpTicket`: module path, owner, inputs, outputs, linked EVAL, acceptance criterion.
- `EvalFixture`: input, expected Workbench behavior, state delta, doc-generator failure.

Critical invariants:

- `DefectResponse.passed` requires pain, capability, surface, component, data object, API boundary,
  ticket, and test.
- `StepVerdict.BLOCK_WITH_SAME_ARTIFACT_REPAIR` requires `advancement_allowed=false`.
- `ReviewEvent.accepted` cannot certify a stronger target.
- `FrontierItem.closed` requires no open vetoes.
- `MvpTicket.ready_for_estimate` requires module path and test criterion.

## 8. API / CLI / MCP Boundaries

Source artifact:

```text
api_pack.md
```

Required first-slice calls:

```text
admit_task(payload) -> ObjectiveContract | WorkbenchError
add_defect(contract_id, payload) -> DefectResponse | WorkbenchError
evaluate_step(contract, object) -> StepVerdict
repair_defect(defect_id, patch) -> DefectResponse | WorkbenchError
route_review(artifact_set, target, comparator) -> ReviewEvent | WorkbenchError
record_frontier(review_event, next_action) -> FrontierItem | WorkbenchError
resume_frontier(workspace_path) -> FrontierItem | WorkbenchError
export_design_doc_basis(package_path) -> DesignDocBasis | WorkbenchError
```

The first PATH-A slice is local. MCP orchestration remains out of MVP. External tools may supply
review or evidence later, but the Workbench owns product state, target scope, and advancement.

Failure cases are part of the product surface. Examples:

- wrong lane returns `WRONG_LANE_OR_FORBIDDEN_TARGET`;
- empty defect returns `INVALID_DEFECT_PAYLOAD`;
- missing surface/ticket returns `BLOCK_WITH_SAME_ARTIFACT_REPAIR`;
- review target `implementation_readiness` returns `INVALID_REVIEW_TARGET_OR_SCOPE`;
- next action "claim implementation readiness" returns `FORBIDDEN_FRONTIER_CLAIM`.

## 9. Control Loop

Source artifacts:

```text
surface_pack.md
api_pack.md
eval_fixture_pack.md
```

Control loop:

```text
admit objective
-> add defect
-> fill pain/capability
-> fill surface/component/schema/API/ticket/test
-> evaluate step
-> if BLOCK, repair same artifact
-> rerun diagnostic
-> route scoped review
-> record frontier
-> resume from frontier after interruption
-> generate product design prose only after accepted package
```

This loop is the product’s main differentiation from a rule-governed document generator. The system
does not merely remember a rule; it changes whether the next action is reachable.

## 10. Persistence And Resume

Source artifacts:

```text
schema_pack.md
api_pack.md
sprint_ticket_pack.md
```

Proposed repository-local state:

```text
.ai_postdoc_workbench/manifest.json
.ai_postdoc_workbench/event_log.jsonl
.ai_postdoc_workbench/objective_contracts/<objective_id>.json
.ai_postdoc_workbench/defect_responses/<defect_id>.v<N>.json
.ai_postdoc_workbench/reviews/<review_id>.json
.ai_postdoc_workbench/frontiers/<frontier_id>.json
```

Writes are append-only. Repairs create new versions or compensating events. Resume reads the
manifest and event log, loads the latest open frontier, and blocks broad rewrite if a frontier is
active.

## 11. Failure Recovery

Source artifacts:

```text
surface_pack.md
api_pack.md
eval_fixture_pack.md
```

| failure | response | recovery |
| --- | --- | --- |
| wrong lane | `WRONG_LANE_OR_FORBIDDEN_TARGET` | repair objective payload |
| defect lacks product links | `BLOCK_WITH_SAME_ARTIFACT_REPAIR` | repair same `DefectResponse` |
| surface is governance label | `SURFACE_WITHOUT_WORKFLOW_OR_STATE` | add user goal, visible state, action, recovery |
| review target too strong | `INVALID_REVIEW_TARGET_OR_SCOPE` | select scoped target |
| file presence mistaken for quality | package review frontier remains open | run comparator-backed package review |
| no product consequence | body admission blocked | externalize evidence or add consequence |
| outage/context reset | open frontier loaded | resume mandatory next action |

## 12. EVAL Fixtures

Source artifact:

```text
eval_fixture_pack.md
```

| eval | input | expected Workbench behavior | doc-generator failure |
| --- | --- | --- | --- |
| EVAL-01 | `DefectResponse` missing surface/ticket | block with same-artifact repair target | writes careful prose |
| EVAL-02 | BPP labels but no surfaces/tickets/fixtures | package blocked | accepts row presence |
| EVAL-03 | appendix candidate with no product consequence | externalize archive | keeps appendix |
| EVAL-04 | package ACCEPT used for readiness claim | block target transfer | upgrades acceptance |
| EVAL-05 | files exist but package review missing | route review, no quality claim | treats files as progress |
| EVAL-06 | evidence card has no product consequence | block body admission | inserts evidence |
| EVAL-07 | saved frontier after outage | resume open frontier | broad rewrite |

These fixtures are specifications. They are not executed tests yet.

## 13. First-Sprint Plan

Source artifact:

```text
sprint_ticket_pack.md
```

First sprint:

| order | ticket | module | acceptance |
| --- | --- | --- | --- |
| 1 | S1-01 | `contracts.py` | valid lane creates active contract; wrong lane errors |
| 2 | S1-02 | `defect_response.py`, `diagnostics.py` | missing surface/ticket blocks same row |
| 3 | S1-03 | `persistence.py` | append-only event log resumes latest frontier |
| 4 | S1-05 | `frontier_queue.py` | file presence routes review, not quality claim |
| 5 | S1-04 | `review_router.py` | package ACCEPT cannot become readiness |
| 6 | S1-08 | `cli.py` | CLI can start, add defect, diagnose, and show repair target |
| 7 | S1-06 | `design_doc_basis.py` | accepted package exports source basis; no appendix basis |
| 8 | S1-07 | `diagnostics.py` | evidence with no product consequence is blocked |

The team should build EVAL-01 and EVAL-07 first because they test the core behavior change:
blocking advancement and resuming the correct frontier.

## 14. Risks And Open Questions

Source artifact:

```text
product_decision_log.md
```

Open questions:

- Should `.ai_postdoc_workbench/` be hidden local state or a visible artifact directory during
  early development?
- Should `StepVerdict` and `PackageVerdict` be one schema or separate schemas?
- Should CLI commands emit JSON only, or also render a human-readable table?
- Which existing DynareMCP namespace should host `ai_postdoc_workbench` if code is later
  authorized?

Risks:

- CLI-first product may feel abstract without a later visible UI.
- Several tickets share early EVAL fixtures; implementation planning should expand the test ladder.
- A future agent may treat this product design document as code readiness unless non-claims remain
  prominent.

## 15. Comparator Application

Source artifact:

```text
product_design_comparator_rubric.md
```

The accepted package applied the comparator across required dimensions:

- builder actionability;
- user workflow concreteness;
- surface specificity;
- schema example completeness;
- API failure behavior;
- fixture testability;
- sprint estimability;
- doc-generator separation;
- non-readiness discipline.

Package comparator verdict:

```text
PASS
```

This product design document is valid only because it is downstream of the accepted package. If a
future edit adds a major section without an accepted artifact basis, this document should block
until the package is repaired.

## 16. Explicit Non-Claims

This product design document does not claim:

- PATH-A code exists;
- any proposed module or test file exists;
- EVAL-01 through EVAL-07 have been implemented or run;
- implementation readiness;
- production readiness;
- Phase 7 acceptance;
- thesis integration;
- monograph completion;
- BGS correctness;
- corrected-model status.

## Artifact-Local Diagnostics

| veto check | result |
| --- | --- |
| design document created before accepted package review | clear |
| any major section lacks source artifact basis | clear |
| prose replaces missing artifact content | clear |
| no first build path | clear |
| no fixtures | clear |
| no sprint plan | clear |
| implementation readiness claimed | clear |

## Final Local Verdict

```text
PASS
```
