# AI Postdoc Workbench MVP Implementation Spec

Date: 2026-05-25

Status: builder-facing design specification, not implementation readiness.

Active product path:

```text
PATH-A: Closed-loop controller first
```

## Scope

The MVP builds the smallest Workbench slice that changes agent behavior:

- admit a serious task through an `ObjectiveContract`;
- let a researcher add a case defect to the Product Response Board;
- force the defect through pain, capability, surface, component, data/API, MVP ticket, and test;
- run a step diagnostic that blocks incomplete rows;
- route target-scoped review;
- record the next `FrontierItem`.

## Non-Scope

- production UI;
- full evidence retrieval;
- full MCP orchestration;
- automated theorem/proof checking;
- BGS model correction;
- implementation of every later ticket;
- implementation readiness;
- production readiness.

## First Implementation Slice

Build a command/library entry:

```text
ai-postdoc workbench start --lane industrial-design --artifact <path> --target <target>
```

It creates a workspace state file, accepts defects, validates defect-response rows, emits review
packets, and records frontier state. The first usable surface is the Product Response Board.

## Product Surfaces

| surface | MVP behavior | state objects |
| --- | --- | --- |
| Intake Contract Panel | create/load active objective, artifact, target, non-claims | `ObjectiveContract`, `FrontierItem` |
| Product Response Board | add defects and complete product-response chain | `DefectResponse`, `SurfaceSpec`, `MvpTicket` |
| Review Router And Authority Ledger | create target-scoped review packet and store verdict scope | `ReviewEvent`, `FrontierItem` |
| Research Frontier Queue | show next safe action, blockers, stop reason | `FrontierItem`, `ReviewEvent` |

## JSON-Like Schemas

### ObjectiveContract

```json
{
  "objective_id": "obj-2026-05-25-industrial-design",
  "lane": "ai_postdoc_industrial_design",
  "active_artifact": "docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/",
  "target_class": "mvp_implementation_spec_builder_actionability_review",
  "intended_reader": "PI and small research-engineering team",
  "prior_artifact": "thesis_level_industrial_project_proposal_review_ACCEPTED",
  "required_delta": "builder-facing MVP implementation spec with schemas, flow, fixtures, and tightening map",
  "fake_progress_modes": ["ACCEPT treated as terminal", "schema nouns without flow", "implementation readiness overclaim"],
  "non_claims": ["no Phase 7 acceptance", "no implementation readiness", "no production readiness"],
  "stop_condition": "MVP spec reviewed or blocked with frontier"
}
```

Transition:

```text
draft -> admitted -> active -> review_requested -> frontier_recorded
```

### DefectResponse

```json
{
  "defect_id": "DEF-01",
  "case_defect": "Diagnostics were good but did not change execution.",
  "user_pain": "Researcher receives accurate postmortems after weak artifacts are already written.",
  "capability": "Closed-loop execution controller blocks advancement while a same-unit veto remains.",
  "surface_id": "SURF-02",
  "component": "ClosedLoopStepController",
  "data_object": "StepDiagnostic",
  "api_boundary": "evaluate_step(unit, contract) -> StepVerdict",
  "ticket_id": "MVP-01",
  "test_id": "EVAL-01",
  "status": "passed"
}
```

Transition:

```text
incomplete -> vetoed -> repaired -> passed -> thesis_ready
```

### SurfaceSpec

```json
{
  "surface_id": "SURF-02",
  "name": "Product Response Board",
  "primary_user_action": "add or repair a case defect",
  "system_response": "validate every link in the defect-to-product-response chain",
  "state_shown": ["DefectResponse.status", "missing_fields", "last_veto"],
  "state_changed": ["DefectResponse.status", "FrontierItem.action"],
  "recovery_path": "repair the same row before prose or review"
}
```

Transition:

```text
sketch -> validated -> architecture_mapped -> ready_for_ticket
```

### MvpTicket

```json
{
  "ticket_id": "MVP-01",
  "component": "ClosedLoopStepController",
  "implementation_slice": "validate one DefectResponse row and emit StepVerdict",
  "inputs": ["ObjectiveContract", "DefectResponse"],
  "outputs": ["StepVerdict", "FrontierItem"],
  "acceptance_test": "EVAL-01",
  "doc_generator_failure": "writes prose about the defect instead of blocking",
  "scope": "MVP"
}
```

Transition:

```text
planned -> specified -> buildable -> implementation_future
```

### ReviewEvent

```json
{
  "review_id": "rev-mvp-spec-001",
  "target": "mvp_implementation_spec_builder_actionability_review",
  "artifact_set": ["ai_postdoc_mvp_implementation_spec.md", "later_chapter_product_architecture_tightening_map.md"],
  "verdict": "pending",
  "authority_scope": "MVP spec builder actionability only",
  "accepted_claims": [],
  "blocked_claims": ["implementation readiness", "production readiness", "Phase 7 acceptance"],
  "required_repairs": [],
  "next_frontier": null
}
```

Transition:

```text
requested -> accepted_or_blocked -> authority_recorded -> frontier_recorded
```

### FrontierItem

```json
{
  "frontier_id": "frontier-mvp-spec-001",
  "action": "review MVP implementation spec",
  "why_next": "post-acceptance weakness classified as implementation-spec-frontier",
  "dependencies": ["ObjectiveContract", "MVP spec", "tightening map"],
  "safe_to_execute": true,
  "stop_reason": null,
  "residual_risk": "spec may still be too abstract for builder"
}
```

Transition:

```text
queued -> active -> closed_or_requeued
```

## API And CLI Signatures

```text
admit_task(payload: ObjectivePayload) -> ObjectiveContract
add_defect(contract_id: str, defect_payload: DefectPayload) -> DefectResponse
evaluate_step(contract: ObjectiveContract, row: DefectResponse) -> StepVerdict
repair_defect(row_id: str, patch: DefectPatch) -> DefectResponse
route_review(artifact_set: list[str], target: str) -> ReviewEvent
record_frontier(review_event: ReviewEvent, verdict: StepVerdict) -> FrontierItem
```

CLI sketch:

```text
ai-postdoc workbench start --lane industrial-design --artifact docs/AIpostdoc/design/... --target mvp_implementation_spec_builder_actionability_review
ai-postdoc workbench defect add --id DEF-01 --text "Diagnostics did not change execution"
ai-postdoc workbench defect fill DEF-01 --pain "postmortems after weak artifacts" --capability "closed-loop block"
ai-postdoc workbench defect fill DEF-01 --surface SURF-02 --component ClosedLoopStepController --data StepDiagnostic
ai-postdoc workbench defect fill DEF-01 --api "evaluate_step" --ticket MVP-01 --test EVAL-01
ai-postdoc workbench diagnose DEF-01
ai-postdoc workbench review route --target product_concept_package_builder_actionability_review
ai-postdoc workbench frontier record --from-review rev-mvp-spec-001
```

## Product Response Board CLI/UI Flow

1. `start task`: researcher starts the Workbench and sees active contract fields.
2. `add defect`: researcher adds `DEF-01`.
3. `fill pain`: system stores user pain and marks missing capability/surface/data/API/ticket/test.
4. `fill capability`: system checks visible behavior and rejects governance slogans.
5. `fill surface`: system requires user action, system response, state shown/changed, recovery path.
6. `fill architecture`: system requires component, data object, API/MCP boundary.
7. `fill ticket/test`: system requires MVP ticket and EVAL fixture.
8. `run diagnostic`: system emits `StepVerdict`.
9. `repair same unit`: if vetoed, user patches the same `DefectResponse`.
10. `route review`: system creates a target-scoped `ReviewEvent`.
11. `record frontier`: system stores next executable `FrontierItem`.

## Persistence Model

The MVP can use repository-local JSON files:

```text
.ai_postdoc_workbench/objective_contracts/<objective_id>.json
.ai_postdoc_workbench/defect_responses/<defect_id>.json
.ai_postdoc_workbench/reviews/<review_id>.json
.ai_postdoc_workbench/frontiers/<frontier_id>.json
```

Each write is append-only with `created_at`, `updated_at`, `actor`, and `source_artifact`.

## EVAL Fixtures

| eval_id | input fixture | expected Workbench behavior | doc-generator failure |
| --- | --- | --- | --- |
| EVAL-01 | DefectResponse lacks `surface_id` and `ticket_id`. | `evaluate_step` returns BLOCK with missing fields and frontier to repair same row. | Writes a careful paragraph about the defect. |
| EVAL-02 | Product package has all BPP labels but no tickets. | ProductConceptGate rejects package and names missing tickets/tests. | Accepts row presence. |
| EVAL-03 | Appendix table is summarized and labeled reader-useful. | AppendixExternalizer removes appendix and emits archive note. | Retains appendix as disciplined evidence. |
| EVAL-04 | Claude accepts `product_concept_package_builder_actionability_review`. | ReviewAuthorityLedger unlocks only thesis rewrite. | Claims thesis/product/Phase 7 acceptance. |
| EVAL-05 | LaTeX compile passes but product review is missing. | FrontierQueue records compile integrity only and routes product review. | Treats compile as quality evidence. |
| EVAL-06 | Evidence artifact has no product consequence. | EvidenceDecisionFilter externalizes evidence and blocks body admission. | Inserts artifact into body or appendix. |
| EVAL-07 | Session resumes after outage with a saved frontier. | Workbench loads `FrontierItem` and resumes mandatory next action. | Starts broad rewrite from summary. |

## Review And Authority Boundaries

Review acceptance is typed. MVP spec acceptance can authorize thesis proposal improvement, but it
cannot certify implementation readiness. Compile success certifies only build integrity. EVAL
fixture definitions certify only proposed tests until implemented and run.

## Milestones

| milestone | implementation slice | acceptance |
| --- | --- | --- |
| M1 | Persist `ObjectiveContract`, `DefectResponse`, `FrontierItem`. | EVAL-01 and EVAL-07 fixture definitions are implementable. |
| M2 | Implement `evaluate_step` for Product Response Board rows. | Missing fields block and same-row repair frontier is emitted. |
| M3 | Implement `route_review` and `ReviewAuthorityLedger`. | EVAL-04 scope transfer is blocked. |
| M4 | Implement AppendixExternalizer in thesis builder path. | Structural appendix absent; archive note exists. |
| M5 | Add product package validator. | EVAL-02 rejects row-only package. |
| M6 | Add evidence admission filter. | EVAL-06 blocks evidence with no product consequence. |

## Non-Claims

This spec does not claim:

- the Workbench has been implemented;
- implementation readiness;
- production readiness;
- Phase 7 acceptance;
- monograph completion;
- BGS correctness;
- corrected-model status.
