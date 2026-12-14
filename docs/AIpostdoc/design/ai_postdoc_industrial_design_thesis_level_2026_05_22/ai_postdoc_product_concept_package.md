# AI-PostDoc Product Concept Package

Date: 2026-05-25

Active artifact:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/
```

Created under:

```text
docs/plans/ai_postdoc_industrial_design_master_program_v2_closed_loop_product_design_2026-05-25.md
```

## Product Identity

Product name:

```text
AI Postdoc Workbench
```

One-line concept:

The AI Postdoc Workbench is a stateful research operating console that turns messy scientific
project failures into controlled next actions, reviewed claims, product/tool requirements, and
builder-actionable implementation tickets.

It is not a document generator with better rules. The product changes what work is allowed next,
what state is visible to the researcher, which tool owns each check, and which claim can be made.

## Target User And Job-To-Be-Done

Primary user:

```text
PI or senior researcher supervising a long-running scientific modeling/writing project.
```

Job-to-be-done:

```text
When a research project accumulates partial artifacts, failed reviews, local successes,
contradictory evidence, and tempting prose, help the researcher decide what to do next,
what not to claim, what to build or test first, and how to resume without losing state.
```

## Primary Researcher Workflow

1. Researcher opens a project and chooses an active artifact.
2. Workbench shows the active objective, target class, non-claims, and current frontier.
3. Researcher imports or selects case defects from reviews, reset memos, build logs, evidence
   packets, or failed thesis drafts.
4. Workbench forces each major defect through the Product Response Board before authoring.
5. Workbench proposes capabilities, surfaces, components, data objects, APIs/MCP boundaries, MVP
   tickets, and tests.
6. Reviewer accepts or blocks the Product Concept Package.
7. Only after acceptance does the Authoring Guard allow thesis prose generation.
8. The rewritten thesis cites product decisions and externalizes evidence archives instead of
   retaining a large appendix.

## Product Surfaces

| surface_id | surface | primary user action | system response | state shown/changed | failure/recovery path |
| --- | --- | --- | --- | --- | --- |
| SURF-01 | Intake Contract Panel | Start or resume a serious task. | Creates or loads objective, lane, artifact, target class, non-claims, and stop condition. | `ObjectiveContract`, `FrontierItem`, `ClaimBoundary`. | If objective is ambiguous, request clarification; if wrong lane, block. |
| SURF-02 | Product Response Board | Convert a case defect into product behavior. | Forces defect -> pain -> capability -> surface -> component -> data/API -> ticket -> test. | `DefectResponse`, `ProductCapability`, `SurfaceSpec`, `MvpTicket`. | If any link is missing, repair the same row and block prose. |
| SURF-03 | Research Frontier Queue | Decide what should happen next. | Ranks safe next actions, blockers, review requirements, and stop reasons. | `FrontierItem`, `ReviewEvent`, `BlockedClaim`. | If safe work remains, blocks final answer; if no safe work remains, writes precise stop certificate. |
| SURF-04 | Evidence And Claim Map | Ask what can be claimed. | Shows evidence cards, conflicts, permitted wording, blocked wording, and owning tool checks. | `EvidenceCard`, `ClaimStatus`, `ToolBoundary`. | If evidence conflicts, narrow claim and queue discriminating check. |
| SURF-05 | Review Router And Authority Ledger | Send a package or thesis to review. | Creates target-specific prompt and records verdict scope. | `ReviewEvent`, `AuthorityScope`, `NonClaim`. | If review accepts a narrow target, blocks stronger claim transfer. |

## Defect-To-Product-Response Matrix

| defect_id | case defect | researcher/user pain | product capability | product surface/workflow | component | data object | API/MCP boundary | MVP ticket | evaluation test | scope |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DEF-01 | Diagnostics were good but did not change execution. | Researcher receives accurate postmortems after weak artifacts are already written. | Closed-loop execution controller blocks advancement while a same-unit veto remains. | Product Response Board shows current link, veto, repair, and pass state. | ClosedLoopStepController | `StepDiagnostic`, `DefectResponse` | `evaluate_step(unit, contract) -> StepVerdict` owned by DynareMCP validator. | MVP-01: implement step gate for defect-to-response rows. | Given missing surface or ticket, system blocks thesis paragraph creation. | MVP |
| DEF-02 | Product proposal rows substituted for product design. | Researcher sees required nouns but still cannot tell a team what to build. | Builder-actionability gate requires surfaces, workflows, tickets, tests, and out-of-scope list. | Product Response Board plus MVP Ticket Drawer. | ProductConceptGate | `ProductConceptPackage`, `MvpTicket` | `evaluate_product_package(package) -> GateVerdict`. | MVP-02: validate product package required fields and negative controls. | Row-only package is rejected even when all BPP labels exist. | MVP |
| DEF-03 | Governance was named as the product. | Researcher gets policy prose instead of an inspectable workbench concept. | Surface-first design rule: every capability must expose user action, system response, state, and recovery. | Surface Sketch List. | SurfaceSpecCompiler | `SurfaceSpec` | `compile_surface(capability) -> SurfaceSpec`. | MVP-03: require 3-5 surface specs before architecture. | Capability "be careful with claims" fails until tied to a surface and state change. | MVP |
| DEF-04 | Appendix remained unreadable and filler-like. | Researcher cannot use the appendix and suspects padding. | Appendix deletion policy with external archive note only. | Evidence Archive Note Generator. | AppendixExternalizer | `ArchivePointer` | `externalize_appendix(units) -> ArchiveNote`. | MVP-04: remove appendix generation and emit archive note. | Generated TeX contains no `\\appendix`; archive note remains under 250 words. | MVP |
| DEF-05 | Case defects were recorded but not answered. | Researcher learns what failed but not what product capability prevents recurrence. | Defect-to-product-response matrix requires every major defect to terminate in ticket and test. | Product Response Board. | DefectResponseMapper | `DefectResponse` | `map_defect(defect) -> DefectResponse`. | MVP-05: create trace table and block incomplete rows. | Defect with no ticket/test cannot enter thesis prose. | MVP |
| DEF-06 | Review acceptance was too weak. | Researcher may believe a narrow repair means thesis/product acceptance. | Review authority ledger scopes every verdict and blocks transfer. | Review Router And Authority Ledger. | ReviewAuthorityLedger | `ReviewEvent`, `AuthorityScope` | `route_review(artifact, target) -> ReviewEvent`. | MVP-06: store target, accepted scope, non-claims, next frontier. | Product-package ACCEPT cannot become Phase 7 ACCEPT. | MVP |
| DEF-07 | Artifact disposition drove paragraphs. | Researcher reads artifact inventory instead of product decisions. | Evidence-to-decision filter admits evidence only when it changes a product response. | Evidence And Claim Map. | EvidenceDecisionFilter | `EvidenceCard`, `ProductDecision` | ResearchAssistant supplies witnesses; Workbench maps to decisions. | MVP-07: require evidence card to cite product consequence. | Artifact row with no product consequence is externalized, not body prose. | MVP |
| DEF-08 | Agent resumed from broad rewrite after outage. | Researcher must re-explain context and risk grows with every reset. | Frontier persistence stores next safe action and blockers. | Research Frontier Queue. | FrontierQueue | `FrontierItem` | `record_frontier(event, verdict) -> FrontierItem`. | MVP-08: persist frontier after review/block. | Interrupted run resumes at frontier, not at generic summary. | MVP |
| DEF-09 | Tool outputs blurred into generic evidence. | Researcher cannot tell whether math, build, review, or evidence checks own a result. | MCP boundary console names tool ownership, inputs, outputs, and non-owned claims. | Evidence And Claim Map plus MCP Tool Boundary Console. | ToolBoundaryRouter | `ToolBoundary`, `ToolResultStatus` | DynareMCP/MathDevMCP/ResearchAssistant boundaries preserved. | MVP-09: attach tool status to claims and frontier items. | Compile pass cannot certify product quality or scientific correctness. | post-MVP slice 2 |
| DEF-10 | Product lacked implementation sequence. | Researcher still cannot tell what to build first and why. | MVP Ticket Drawer converts architecture into small tickets with tests. | MVP Ticket Drawer. | MvpPlanner | `MvpTicket`, `BuildPath` | `plan_mvp(package) -> TicketSet`. | MVP-10: generate first ticket set and out-of-scope list. | Roadmap without tickets is rejected. | MVP |

## Build Paths

| path_id | path | first build | advantage | risk | verdict |
| --- | --- | --- | --- | --- | --- |
| PATH-A | Closed-loop controller first | Build Product Response Board, ProductConceptGate, ReviewAuthorityLedger, FrontierQueue. | Directly fixes wrong-action failure and blocks prose until product design passes. | Can feel procedural if surfaces are not implemented. | Recommended MVP. |
| PATH-B | Evidence/claim memory first | Build Evidence And Claim Map, claim registry, witness cards, conflict ledger. | Strong support for scientific projects and later thesis claims. | Does not by itself stop bad authoring choices. | Second slice after PATH-A. |
| PATH-C | MCP orchestration first | Build tool router across DynareMCP, MathDevMCP, evidence tooling, review, and LaTeX. | Powerful once tools expose stable status schemas. | Too broad before control law and product surfaces exist. | Later integration path. |

## Recommended MVP

Recommended MVP:

```text
PATH-A: Closed-loop controller first
```

Build first:

```text
Product Response Board + ProductConceptGate + ReviewAuthorityLedger + FrontierQueue
```

Why first:

The current failure happened before implementation complexity mattered. The agent had enough
diagnostics and enough prose skill, but it advanced before product design was concrete. PATH-A
changes the reachable behavior: a missing product surface, missing ticket, missing test, or
appendix retention veto stops the next action.

Out of MVP:

- full UI polish;
- automated evidence retrieval at scale;
- full MCP orchestration;
- scientific model correction;
- production deployment;
- autonomous implementation of all tickets;
- claims that the thesis or Phase 7 is accepted.

## Data/State Model

| object | fields | transition |
| --- | --- | --- |
| `ObjectiveContract` | `objective_id`, `lane`, `artifact`, `reader`, `target`, `non_claims`, `stop_condition` | `draft -> admitted -> blocked_or_active` |
| `DefectResponse` | `defect_id`, `pain`, `capability`, `surface_id`, `component`, `data_object`, `api`, `ticket_id`, `test_id`, `status` | `incomplete -> vetoed_or_passed -> thesis_ready` |
| `SurfaceSpec` | `surface_id`, `user_action`, `system_response`, `state_shown`, `state_changed`, `recovery_path` | `sketch -> accepted -> architecture_mapped` |
| `ProductCapability` | `capability_id`, `pain_id`, `visible_behavior`, `rejected_alternative`, `test_hook` | `proposed -> surface_required -> accepted` |
| `MvpTicket` | `ticket_id`, `component`, `implementation_slice`, `input`, `output`, `acceptance_test`, `baseline_failure`, `scope` | `planned -> buildable -> implemented_later` |
| `ReviewEvent` | `target`, `artifact_set`, `verdict`, `authority_scope`, `repairs`, `next_frontier` | `requested -> accepted_or_blocked -> frontier_recorded` |
| `FrontierItem` | `action`, `reason`, `dependencies`, `safe_to_execute`, `stop_reason`, `residual_risk` | `queued -> active -> closed_or_requeued` |
| `ArchivePointer` | `source_units`, `archive_path`, `reader_note`, `body_link` | `appendix_candidate -> externalized` |

## Component/API/MCP Boundaries

| component | responsibility | API/MCP boundary | first ticket |
| --- | --- | --- | --- |
| ClosedLoopStepController | Evaluates one step and blocks advancement on veto. | DynareMCP local validator owns step gate. | MVP-01 |
| ProductConceptGate | Evaluates package for builder actionability and negative controls. | DynareMCP document validator; Claude review is external critique only. | MVP-02 |
| SurfaceSpecCompiler | Turns capabilities into inspectable surfaces/workflows. | Product layer owns surface spec; no MCP owns product choice. | MVP-03 |
| AppendixExternalizer | Removes appendix and emits archive note. | LaTeX builder owns removal; evidence archive remains external. | MVP-04 |
| DefectResponseMapper | Maps case defects to product responses. | ResearchAssistant may supply evidence; Workbench owns product consequence. | MVP-05 |
| ReviewAuthorityLedger | Records review target and authority. | Claude owns critique; Workbench owns scope transfer prevention. | MVP-06 |
| EvidenceDecisionFilter | Allows evidence into body only through product consequence. | ResearchAssistant supplies witnesses; Workbench filters. | MVP-07 |
| FrontierQueue | Stores next safe action and stop reason. | DynareMCP execution persistence owns frontier validation. | MVP-08 |
| ToolBoundaryRouter | Preserves tool-specific status. | DynareMCP, MathDevMCP, ResearchAssistant, LaTeX expose distinct status. | MVP-09 |
| MvpPlanner | Converts architecture to tickets/tests. | Product layer owns sequencing. | MVP-10 |

## Control Loop

1. Admit active objective in Intake Contract Panel.
2. Load defects and create `DefectResponse` rows.
3. For one row, require user pain.
4. Diagnose; if veto fires, repair same row.
5. Require capability with visible behavior.
6. Diagnose; if veto fires, repair same row.
7. Require surface/workflow with user action, state, and recovery.
8. Diagnose; if veto fires, repair same row.
9. Require component, data object, API/MCP boundary, MVP ticket, and evaluation test.
10. Diagnose; if veto fires, repair same row.
11. When major rows pass, package and route review.
12. If review accepts, allow thesis rewrite; if review blocks, repair package.

## Implementation Milestones

| milestone | ticket(s) | acceptance |
| --- | --- | --- |
| M1 | MVP-01, MVP-02 | Row-only product package rejected; missing surface blocks prose. |
| M2 | MVP-03, MVP-05 | Five product surfaces and defect responses accepted. |
| M3 | MVP-04 | Thesis builder emits no appendix and includes only archive note. |
| M4 | MVP-06, MVP-08 | Review acceptance remains scoped and frontier persists. |
| M5 | MVP-07, MVP-09 | Evidence and tool outputs map to product consequences without overclaiming. |
| M6 | MVP-10 | Builder-actionable ticket set and doc-generator tests exist. |

## Evaluation Against Rule-Governed Document Generator

| eval_id | input | AI Postdoc Workbench pass | rule-governed doc generator failure |
| --- | --- | --- | --- |
| EVAL-01 | defect row lacks product surface | blocks thesis paragraph and asks for surface | writes prose about the defect |
| EVAL-02 | product package has all BPP labels but no tickets | rejects package | accepts row presence |
| EVAL-03 | appendix table is summarized and labeled reader-useful | removes appendix and emits archive note | retains appendix as disciplined evidence |
| EVAL-04 | Claude accepts package target | unlocks only thesis rewrite | claims thesis/product acceptance |
| EVAL-05 | compile passes but product review is missing | records compile only and routes review | treats compile as quality evidence |
| EVAL-06 | evidence artifact has no product consequence | externalizes evidence | inserts artifact into body or appendix |
| EVAL-07 | context resumes after outage | loads frontier item | starts broad rewrite |

## Appendix Policy

The rewritten thesis should not contain an appendix. Raw evidence, ledger detail, review history,
and fixture archives remain external artifacts. The thesis body may include a short evidence archive
note naming where those materials live and why they are outside the thesis.

## Thesis Rewrite Implications

The thesis should open as an industrial product proposal for the AI Postdoc Workbench. The first
body movement should be:

```text
problem/pain -> product concept -> surfaces -> defect-to-response matrix -> architecture
-> MVP tickets/tests -> evaluation -> external evidence archive note
```

The old chapter-by-chapter governance commentary should be reduced or rewritten as product design
evidence. Case evidence should appear when it justifies a product decision, not as artifact
disposition pressure.

## Non-Claims

This package does not claim:

- Phase 7 acceptance;
- thesis progress certification;
- monograph completion;
- BGS correctness;
- corrected-model status;
- implementation readiness;
- production readiness.
