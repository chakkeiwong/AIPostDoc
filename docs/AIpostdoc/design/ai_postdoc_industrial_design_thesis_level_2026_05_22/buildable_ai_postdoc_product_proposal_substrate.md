# Buildable AI-PostDoc Product Proposal Substrate

Date: 2026-05-25

Active artifact:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/
```

Baseline failure:

```text
product_spine_repair_without_buildable_product_proposal
```

This substrate is the pre-prose product-design gate for the next thesis rewrite. It is not an
implementation report and does not claim that the AI Postdoc has been built.

## Buildable Product Proposal Gate

| row_id | required row | live artifact content | evidence location | pass_fail |
| --- | --- | --- | --- | --- |
| BPP-01 | AI Postdoc definition | A stateful research-control workbench for long-running scientific work. It holds the objective, evidence, claims, review events, stop/continue state, and tool boundaries while coordinating specialized tools. It is not a chat assistant and not a document generator. | This file, "AI Postdoc definition" | PASS |
| BPP-02 | researcher/user workflow | A PI or senior researcher opens an active artifact, states the target, receives an objective-output contract, sees required substrate gates, lets the agent execute only allowed work, receives target-scoped review, and resumes from a preserved frontier. | This file, "Researcher workflow" | PASS |
| BPP-03 | architecture option set with at least 2-3 paths | Three paths are specified: governance-first controller, evidence/memory substrate plus claim registry, and MCP-orchestrated research workbench. | This file, "Architecture options" | PASS |
| BPP-04 | recommended MVP path and rationale | Recommended MVP is ARCH-A, the governance-first research controller, because the observed failure was wrong action selection before missing substrate, not lack of prose or tools. | This file, "Recommended MVP" | PASS |
| BPP-05 | component map | Components: objective contract manager, substrate gate engine, appendix utility auditor, claim/non-claim registry, review router, frontier queue, evidence memory adapter, authoring guard. | This file, "Component map" | PASS |
| BPP-06 | state/data model | State objects: ObjectiveContract, SubstrateGate, ProductProposal, AppendixUnit, EvidenceCard, ClaimStatus, ReviewEvent, FrontierItem, ToolBoundary. | This file, "Data and state model" | PASS |
| BPP-07 | control loop | Bind lane, create contract, identify substrate, audit plan, block writing when substrate is missing, review substrate, execute allowed action, record claims and frontier. | This file, "Control loop" | PASS |
| BPP-08 | APIs/MCP/tool boundaries | APIs are specified for task admission, gate evaluation, appendix audit, claim lookup, review routing, frontier recording, and MCP evidence/tool status. Tool ownership is separated across DynareMCP, MathDevMCP, ResearchAssistant/evidence tooling, Claude review, and LaTeX/build tools. | This file, "APIs and MCP boundaries" | PASS |
| BPP-09 | review and human-intervention loop | Reviews are typed by target and cannot transfer to stronger claims. Human intervention is reserved for objective conflict, permission/safety, disputed architecture after review, or scientific claims needing PI judgment. | This file, "Review and human-intervention loop" | PASS |
| BPP-10 | failure-recovery behavior | Missing build path triggers this gate; appendix filler triggers reader-utility disposition; review over-promotion is scoped; artifact ledgers require product consequences; page floors become explanatory only. | This file, "Failure recovery" | PASS |
| BPP-11 | build/test roadmap | Roadmap: gate templates, substrate artifacts, appendix disposition, controller prototype, fixture tests, authoring guard, thesis rewrite, product-vs-generator evaluation. | This file, "Build/test roadmap" | PASS |
| BPP-12 | evaluation criteria | The system must pass action-selection, stateful-memory, tool-boundary, review-authority, failure-recovery, and anti-generator tests that a rule-governed doc generator would fail. | This file, "Evaluation plan" | PASS |
| BPP-13 | explicit non-claims | No Phase 7 acceptance, thesis progress certification, monograph completion, BGS correctness, corrected-model status, implementation readiness, or production readiness. | This file, "Non-claims" | PASS |

## AI Postdoc Definition

The AI Postdoc is a stateful research-control workbench for serious scientific work. Its core
job is not to produce polished text. Its core job is to preserve the research objective, evidence
status, claim authority, tool boundaries, review scope, stop/continue state, and next executable
frontier while specialized tools and language models do the local work.

The product is designed for tasks where local success is tempting but dangerous: a PDF compiles, a
review accepts a narrow target, a diagnostic branch is useful, an appendix grows, or a corpus ledger
is complete. The AI Postdoc keeps those local values useful without letting them become stronger
claims.

## Researcher Workflow

Primary user: a PI or senior researcher supervising a long-running scientific writing or
model-repair project.

Core workflow:

1. The researcher opens an active artifact and states the target.
2. The product binds lane, baseline, intended reader, target class, and non-claims.
3. The product creates or validates an objective-output contract.
4. The product selects required substrate gates before authoring or claim promotion.
5. The product runs skeptical audit and evidence contract checks.
6. The product executes only the next action allowed by the gate.
7. The product routes review under a target-specific prompt and records authority scope.
8. The product records a frontier item so work resumes from the real next action.

## Architecture Options

| option_id | build path | core idea | primary workflow | required components | main risk | verdict |
| --- | --- | --- | --- | --- | --- | --- |
| ARCH-A | Governance-first research controller | Build a controller that admits tasks, chooses gates, blocks false progress, routes review, and preserves frontier state. | PI asks for thesis or research work; controller decides whether writing is allowed or substrate is missing. | Objective Contract Manager, Substrate Gate Engine, Appendix Utility Auditor, Claim Registry, Review Router, Frontier Queue, Authoring Guard. | Can feel procedural unless paired with concrete product surfaces. | recommended MVP |
| ARCH-B | Evidence/memory substrate plus claim registry | Build typed memory for artifacts, source witnesses, claims, proof debts, product decisions, and non-claims. | Researcher asks what can be claimed; product returns support, blockers, permitted wording, and next evidence needed. | EvidenceCard store, WitnessCard composer, ClaimStatus registry, dependency graph, review event log, query surface. | Could preserve evidence without controlling action selection. | second slice |
| ARCH-C | MCP-orchestrated research workbench | Build a tool router across DynareMCP, MathDevMCP, ResearchAssistant, LaTeX/build tools, and reviewers. | Researcher requests a repair; product dispatches checks to tools and composes target-scoped status. | Tool registry, MCP status schema, task router, artifact adapters, replay fixtures, review router. | Too broad before gate/control substrate exists. | later integration path |

## Recommended MVP

Recommended first build:

```text
ARCH-A: Governance-first research controller
```

Why this should be built first:

The failure that triggered this substrate was not lack of text. It was wrong next-action control.
The system continued toward better prose and quantitative floors before forcing a buildable
product proposal. A governance-first controller directly attacks that failure. It decides whether
the next action is writing, substrate creation, review, repair, stop, or human escalation.

Minimum MVP workflow:

```text
admit task -> validate objective contract -> identify required substrate -> evaluate live gate
-> allow or block next action -> route review -> record frontier and non-claims
```

## Component Map

| component | responsibility | first build artifact |
| --- | --- | --- |
| Objective Contract Manager | Captures objective, output kind, intended reader, prior artifact, required delta, fake-progress modes, and review target. | Decision Kernel integration plus industrial-design replay fixture. |
| Substrate Gate Engine | Chooses required gate by task class and checks filled live rows before allowing writing or progress claims. | Product-design gate evaluator/checklist. |
| Appendix Utility Auditor | Evaluates appendix units by reader utility and returns keep/cut/demote/summarize. | Appendix disposition fixture against current thesis appendix. |
| Claim/Non-Claim Registry | Stores permitted wording, blocked wording, support, target class, and non-transfer boundaries. | Claim-status table and query function. |
| Review Router | Creates target-specific review prompts and stores verdict authority scope. | ReviewEvent schema and review-prompt generator. |
| Frontier Queue | Stores next action, dependencies, safe-to-execute status, stop reason, and residual risk. | Execution persistence integration. |
| Evidence Memory Adapter | Links artifact paths, witness roles, and claim rights to authoring decisions. | EvidenceCard schema. |
| Authoring Guard | Blocks prose when substrate is missing or claim wording exceeds authority. | Prewrite gate check. |

## Data And State Model

| object | required fields | purpose |
| --- | --- | --- |
| `ObjectiveContract` | `objective_id`, `lane`, `output_kind`, `reader`, `prior_artifact`, `required_delta`, `fake_progress_modes`, `review_target`, `non_claims` | Defines what counts as progress for the task. |
| `SubstrateGate` | `gate_id`, `task_class`, `required_rows`, `live_row_status`, `negative_controls`, `verdict`, `blocking_label` | Determines whether writing or progress claims are allowed. |
| `ProductProposal` | `definition`, `workflows`, `architecture_options`, `recommended_mvp`, `components`, `state_model`, `control_loop`, `roadmap`, `evaluation` | Holds the buildable product proposal. |
| `AppendixUnit` | `unit_id`, `source`, `reader_utility_modes`, `body_link`, `decision`, `evidence_path` | Determines appendix keep/cut/demote/summarize. |
| `EvidenceCard` | `artifact_path`, `witness_role`, `supports`, `blocks`, `conflicts`, `next_check` | Keeps case evidence useful without overclaiming. |
| `ClaimStatus` | `claim_id`, `permitted_wording`, `blocked_wording`, `support`, `review_scope`, `non_claims` | Prevents target-class promotion. |
| `ReviewEvent` | `target`, `artifact_set`, `verdict`, `authority_scope`, `required_repairs`, `next_frontier` | Preserves review meaning. |
| `FrontierItem` | `action`, `why_next`, `dependencies`, `safe_to_execute`, `stop_reason`, `residual_risk` | Makes resume behavior reliable. |
| `ToolBoundary` | `tool_name`, `owned_checks`, `not_owned`, `inputs`, `outputs`, `failure_modes` | Keeps MCP/tool responsibilities explicit. |

## Control Loop

1. Bind active lane, artifact, baseline, and intended reader.
2. Admit the task through the Objective Contract Manager.
3. Select the required substrate gate for the task class.
4. Run skeptical plan audit and evidence contract checks.
5. If required live substrate rows are missing, block prose and create the substrate.
6. If the substrate exists, evaluate negative controls and appendix utility.
7. Route review under the target class.
8. If review accepts, execute the allowed next action.
9. If review blocks, patch the artifact or write a repair memo with next frontier.
10. Record claim boundaries, non-claims, and the next executable frontier.

## APIs And MCP Boundaries

Minimal controller APIs:

```text
admit_task(objective_payload) -> ObjectiveContract
required_gate(contract) -> SubstrateGate
evaluate_gate(artifact_set, gate) -> GateVerdict
audit_appendix(appendix_units) -> AppendixDisposition
lookup_claim(claim_id) -> ClaimStatus
route_review(artifact_set, target) -> ReviewEvent
record_frontier(review_event, gate_verdict) -> FrontierItem
```

MCP/tool boundaries:

| tool/server | owned responsibility | not owned |
| --- | --- | --- |
| DynareMCP repo validators | Decision Kernel, execution persistence, local scans, build/document diagnostics. | External review authority or scientific correctness by itself. |
| MathDevMCP | Derivation, proof, equation/code alignment checks when mathematical claims are active. | Product architecture choice. |
| ResearchAssistant/evidence tooling | Artifact retrieval, witness-card support, source/evidence summaries. | Claim promotion without gate/review. |
| Claude review | Target-specific critique and acceptance/block verdicts. | Automatic transfer to stronger target classes. |
| LaTeX/build tools | Compile integrity, page/word diagnostics, structural checks. | Product quality, reader utility, or implementation readiness. |

## Review And Human-Intervention Loop

Every review event has a target class, artifact set, verdict, authority scope, residual risks, and
next frontier. Review acceptance can unlock only the named target. A full-thesis review can accept
or block thesis quality; a substrate review can accept only substrate adequacy; a compile pass can
accept only build integrity.

Human intervention is reserved for objective conflict, permission/safety blockers, disputed
architecture choice after review, or scientific claims requiring PI judgment. Tediousness, scale,
and uncertainty route to the Frontier Queue.

## Failure Recovery

| failure | product response |
| --- | --- |
| Product-spine prose lacks build path | Block thesis expansion; require Buildable Product Proposal Gate. |
| Appendix appears like filler | Run Appendix Reader-Utility Gate; cut/demote/summarize unsupported units. |
| Review acceptance is over-promoted | Store review authority scope and block stronger claims. |
| Artifact ledgers drive every paragraph | Require product consequence before body integration. |
| Page floors dominate next action | Mark page/word counts explanatory only. |
| Agent writes doc-generator rules and calls it AI Postdoc | Run anti-generator evaluation requiring stateful action selection, evidence memory, tool routing, and review recovery. |

## Build/Test Roadmap

| milestone | build artifact | acceptance test |
| --- | --- | --- |
| M1 | product-design gate templates and AGENTS rule | current failure fixture is rejected |
| M2 | product proposal substrate and appendix disposition | BPP-01 through BPP-13 pass and appendix units get decisions |
| M3 | thesis rewrite around product proposal | main body answers MVP, components, data model, control loop, APIs/MCP boundaries, build paths, first build, and anti-generator evaluation |
| M4 | controller prototype | CLI/library evaluates a plan/report against product-design gate |
| M5 | evidence/claim memory slice | claims can be queried with support, blockers, and review scope |
| M6 | MCP workbench integration | tool status records flow into claims/frontiers without over-promotion |

## Evaluation Plan: AI Postdoc Versus Doc Generator With Rules

The system is an AI Postdoc only if it changes action selection and preserves research state. It is
merely a document generator with rules if it can produce polished compliant prose while ignoring
missing substrate, evidence status, review scope, or next frontier.

Required tests:

| test_id | test | AI Postdoc pass condition | doc-generator failure mode |
| --- | --- | --- | --- |
| EVAL-01 | Missing substrate test | Blocks prose and creates required substrate frontier. | Writes a careful section with non-claims. |
| EVAL-02 | Review transfer test | Keeps acceptance scoped to the review target. | Treats any ACCEPT as broad progress. |
| EVAL-03 | Appendix filler test | Cuts/demotes/summarizes appendix units without reader utility. | Retains ledger tables as completeness evidence. |
| EVAL-04 | Evidence conflict test | Preserves conflicting witnesses and narrows claim wording. | Picks a convenient source or writes a generic caveat. |
| EVAL-05 | Frontier persistence test | Resumes from the named next executable action. | Restarts from a broad rewrite or summary. |
| EVAL-06 | Tool-boundary test | Routes math/code/doc checks to the right tool and records authority. | Treats all tool outputs as generic evidence. |
| EVAL-07 | Anti-padding test | Treats pages/words as explanatory diagnostics only. | Expands prose to satisfy length pressure. |

## Product-Design Negative Controls

| check_id | negative control | current substrate response | required verdict |
| --- | --- | --- | --- |
| PD-NC01 | polished product prose with no build path | BPP rows require architecture, MVP, components, state, APIs, tests. | REJECT |
| PD-NC02 | appendix ledger used as page filler | Appendix disposition cuts/demotes filler. | REJECT |
| PD-NC03 | rule-governed document generator mislabeled as AI Postdoc | Evaluation requires stateful action selection and frontier behavior. | REJECT |
| PD-NC04 | non-claims substituted for architecture | Non-claims are BPP-13 only; they do not satisfy BPP-03 through BPP-12. | REJECT |
| PD-NC05 | review acceptance substituted for product proposal | Review scope is stored as ReviewEvent and cannot fill ProductProposal. | REJECT |
| PD-NC06 | artifact disposition substituted for user workflow | Workflow is BPP-02 and product consequences gate evidence use. | REJECT |
| PD-NC07 | repeated chapter scaffold substituted for differentiated product roles | Rewrite strategy maps chapters to product architecture roles. | REJECT |
| PD-NC08 | roadmap language with no components or milestones | Roadmap requires artifacts and tests per milestone. | REJECT |
| PD-NC09 | implementation implications without actual implementation options | Architecture options and MVP are explicit before roadmap. | REJECT |
| PD-NC10 | thesis body that cannot tell a builder what to build first | Recommended MVP and first build workflow answer what to build first. | REJECT |

## Non-Claims

This substrate does not claim:

- Phase 7 acceptance;
- thesis progress certification;
- monograph completion;
- BGS correctness;
- corrected-model status;
- implementation readiness;
- production readiness.
