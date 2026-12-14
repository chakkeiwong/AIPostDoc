# AI-PostDoc Industrial Design Buildable Product Proposal Continuation Plan

Date: 2026-05-25

Active lane: AI-PostDoc industrial design thesis governance/writing only.

Governance applied:

```text
docs/plans/ai_postdoc_anti_fake_product_design_control_plan_2026-05-25.md
docs/AIpostdoc/templates/buildable_product_proposal_gate_template.md
docs/AIpostdoc/templates/appendix_reader_utility_gate_template.md
docs/AIpostdoc/templates/anti_fake_product_design_review_template.md
```

Current baseline:

```text
product_spine_repair_without_buildable_product_proposal
```

This plan does not authorize a thesis rewrite yet. It authorizes creation and review of the
buildable product proposal substrate that must precede further thesis scaling.

## Objective-Output Contract

Concrete output that counts as progress:

- a live Buildable Product Proposal Substrate for the AI Postdoc;
- a live Appendix Reader-Utility disposition for the current appendix;
- a review prompt asking whether the substrate fixes
  `product_spine_repair_without_buildable_product_proposal`;
- only after substrate review, a scoped thesis rewrite frontier.

Intended reader:

- the PI deciding what AI Postdoc is being designed;
- a future tool builder who needs to know what to build first;
- future agents resuming the industrial-design thesis without drifting back into prose expansion.

Prior artifact being improved:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/
docs/AIpostdoc/reviews/industrial_design_thesis_level_execution_2026_05_22/product_spine_scaling_completion_report_blocked_2026-05-25.md
```

Required new capability:

The next artifact must answer:

```text
What AI Postdoc are we designing, how does it work for a researcher, and what buildable product
architecture follows from the case evidence?
```

Validation/review target:

```text
governed_industrial_design_continuation_plan_review
```

Stop condition:

Stop after this plan, review prompt/result or pending-review note, next executable frontier, and
non-claims are preserved. Do not rewrite thesis body until this plan is reviewed and the product
proposal substrate is built.

## Skeptical Plan Audit

| Risk | Audit verdict | Mitigation |
| --- | --- | --- |
| Wrong lane | Pass | The plan targets AI-PostDoc product design only. |
| Page/word floors drive the next action | Pass | Page count is not a promotion criterion here. |
| Governance accepted, so thesis accepted | Pass | Governance acceptance unlocks only governed planning. |
| Product substrate becomes generic architecture prose | Watch | Require concrete workflows, state, APIs, milestones, and evaluation. |
| Appendix cleanup becomes fake progress | Watch | Appendix disposition is required but not progress by itself. |
| Foundation-control detour | Pass | Foundation governance remains pattern only. |
| Missing review target | Pass | Review prompt is required before thesis rewrite. |

## Evidence Contract

Question:

Can the next industrial-design continuation begin from a buildable AI-PostDoc product proposal
rather than from page expansion or appendix preservation?

Baseline/comparator:

The scaled product-spine draft and PI critique.

Primary pass/fail criterion:

The continuation plan requires a product proposal substrate with architecture options, MVP,
components, state/data model, control loop, MCP/tool boundaries, review loop, failure recovery,
build/test roadmap, evaluation criteria, and appendix disposition before any thesis rewrite.

Veto diagnostics:

- fewer than two architecture paths;
- no recommended MVP;
- no component/API/state schema;
- no researcher workflow;
- no control/review loop;
- no MCP/tool boundary;
- no build/test milestones;
- no appendix reader-utility decision;
- rewrite begins before substrate review.

Explanatory diagnostics only:

- number of sections;
- number of artifacts cited;
- page/word count after any future rewrite;
- review count.

Non-claims:

- no Phase 7 acceptance;
- no thesis progress certification;
- no monograph completion;
- no BGS correctness;
- no corrected-model status;
- no implementation readiness;
- no production readiness.

## Buildable Product Proposal Substrate To Create Next

Artifact path to create in the next execution frontier:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/buildable_ai_postdoc_product_proposal_substrate.md
```

### BPP-01: AI Postdoc Definition

The AI Postdoc to design is a research-control workbench for long-running scientific writing and
model-repair projects. It is not a chat assistant and not a document generator. It is a stateful
research collaborator that holds the objective, evidence, claim boundaries, review events, and
next executable frontier while coordinating specialized tools.

### BPP-02: Researcher/User Workflow

The first user is a PI or senior researcher running a difficult scientific project with many
partial artifacts, failed reviews, code/model uncertainty, and high risk of overclaiming.

Primary workflow:

1. The researcher states an objective and active artifact.
2. The product creates an objective-output contract and skeptical audit.
3. The product builds or verifies the required substrate before prose/claim work.
4. The product routes evidence into claim, workflow, architecture, or blocked-docket states.
5. The product drafts or edits only after the relevant gate passes.
6. The product asks review under a target class and records the authority boundary.
7. The product resumes from the next frontier without promoting local success to stronger claims.

### BPP-03: Architecture Option Set

| option_id | path | core idea | primary workflow | required components | main risk | status |
| --- | --- | --- | --- | --- | --- | --- |
| ARCH-A | Governance-first research controller | Build the AI Postdoc as a policy/state controller around objectives, gates, stop conditions, and review authority. | PI starts a serious task; controller forces substrate, audits, persistence, review, and non-claims. | Decision Kernel, execution persistence, claim registry, gate templates, review router, frontier queue. | Can become rule-heavy without enough product surfaces. | viable MVP candidate |
| ARCH-B | Evidence/memory substrate plus claim registry | Build a persistent evidence graph where artifacts, claims, proof debts, product decisions, and non-claims are typed objects. | Researcher asks what can be claimed; product returns support, blockers, and next evidence needed. | Evidence store, witness cards, claim registry, source/proof links, status propagation, review event log. | May under-specify agent action selection. | strong second slice |
| ARCH-C | MCP-orchestrated research workbench | Build a tool orchestration layer across DynareMCP, MathDevMCP, ResearchAssistant, build tools, and reviewers. | Researcher requests a repair; product routes math/code/doc checks to tools and combines statuses. | Tool registry, MCP status schema, task router, artifact adapters, replay tests, review router. | Too broad for first MVP without the control substrate. | later integration path |

### BPP-04: Recommended MVP Path

Recommended MVP:

```text
ARCH-A: Governance-first research controller
```

Rationale:

The observed failure was not absence of tools. It was bad action selection: agents wrote more
plausible prose when the correct next action was to build the missing product proposal substrate.
The first buildable AI Postdoc slice should therefore control task admission, substrate checks,
review authority, appendix utility, and stop/continue behavior.

First MVP workflow:

```text
objective -> Decision Kernel -> substrate gate -> allowed action -> review target -> frontier record
```

### BPP-05: Component Map

| component | responsibility | first artifact/test |
| --- | --- | --- |
| Objective Contract Manager | Captures concrete output, reader, prior state, fake-progress modes, review target. | Existing Decision Kernel validator plus product-design replay fixture. |
| Substrate Gate Engine | Determines which substrate is required before writing or claiming progress. | Buildable Product Proposal Gate validator/checklist. |
| Appendix Utility Auditor | Decides keep/cut/demote/summarize for appendix units. | Appendix Reader-Utility Gate fixture against current appendix. |
| Claim/Non-Claim Registry | Preserves permitted and forbidden claims by target class. | Claim-status table for thesis/proposal/implementation/production. |
| Review Router | Sends artifacts to target-specific review and records authority boundaries. | Review prompt/result schema. |
| Frontier Queue | Stores next executable action, blockers, and valid stop reason. | Execution persistence integration. |

### BPP-06: Component/API/State Schema

Minimum state objects:

| object | key fields |
| --- | --- |
| `ObjectiveContract` | `objective_id`, `output_kind`, `reader`, `prior_artifact`, `required_delta`, `fake_progress_modes`, `review_target` |
| `SubstrateGate` | `gate_id`, `task_class`, `required_rows`, `live_row_status`, `negative_controls`, `verdict` |
| `ProductProposal` | `definition`, `workflows`, `architecture_options`, `recommended_mvp`, `components`, `state_model`, `roadmap`, `evaluation` |
| `AppendixUnit` | `unit_id`, `reader_utility_modes`, `body_link`, `decision`, `evidence_path` |
| `ClaimStatus` | `claim_id`, `permitted_wording`, `blocked_wording`, `support`, `review_scope`, `non_claims` |
| `ReviewEvent` | `target`, `artifact_set`, `verdict`, `authority_scope`, `blocked_frontier` |
| `FrontierItem` | `action`, `why_next`, `dependencies`, `stop_reason`, `safe_to_execute` |

Minimal API shape:

```text
admit_task(objective) -> ObjectiveContract
required_gate(contract) -> SubstrateGate
evaluate_gate(artifact, gate) -> gate_verdict
route_review(artifact, target) -> ReviewEvent
record_frontier(review_event, gate_verdict) -> FrontierItem
```

### BPP-07: Control Loop

The MVP control loop:

1. Bind active lane and artifact.
2. Create objective-output contract.
3. Identify required substrate gate by task class.
4. Run skeptical plan audit and evidence contract.
5. If substrate missing, stop writing and create substrate artifact.
6. If substrate present, run gate review.
7. Only after gate review, execute the allowed next action.
8. Record review authority, non-claims, and next frontier.

### BPP-08: MCP/Tool Boundaries

| tool/server | owned responsibility | not owned |
| --- | --- | --- |
| DynareMCP repo validators | Decision Kernel, execution persistence, local document/build checks. | External review authority or scientific correctness by itself. |
| MathDevMCP | Derivation/proof/code alignment checks when math claims are active. | Product architecture decisions. |
| ResearchAssistant/evidence tooling | Artifact retrieval and witness-card support. | Claim promotion without gate/review. |
| Claude review | Target-specific external critique. | Automatic thesis/product/implementation acceptance. |
| LaTeX/build tools | Compile and structural diagnostics. | Product quality or reader utility. |

### BPP-09: Review And Human-Intervention Loop

Review events are typed by target. A review can accept only the target it was asked to evaluate.
Human intervention is required only for objective conflicts, disputed architecture choice after
review, permission blockers, or scientific claims requiring PI judgment. Tediousness, scale, or
uncertainty route to the frontier queue, not to human babysitting.

### BPP-10: Failure-Recovery Behavior

| observed failure | product behavior |
| --- | --- |
| product-spine prose lacks build path | trigger Buildable Product Proposal Gate and block further prose |
| appendix appears like filler | trigger Appendix Reader-Utility Gate |
| review acceptance is over-promoted | store review authority scope and block stronger claims |
| artifact ledgers drive every paragraph | require product consequence before body integration |
| page floors dominate action selection | classify page/word counts as explanatory only |

### BPP-11: Build/Test Roadmap

| milestone | build artifact | acceptance test |
| --- | --- | --- |
| M1 | product-design gate templates and AGENTS rule | current failure fixture is rejected |
| M2 | product proposal substrate artifact | BPP-01 through BPP-13 filled and reviewed |
| M3 | appendix utility audit | every retained appendix unit has at least one reader utility |
| M4 | continuation-to-rewrite bridge | rewrite plan maps chapters to product architecture, not page floors |
| M5 | controller prototype | CLI or library evaluates a plan/report against product-design gate |
| M6 | thesis rewrite pass | body starts from product proposal and appendix is cut/demoted/summarized |

### BPP-12: Evaluation Criteria

The product proposal substrate passes only if a reviewer can answer:

- what product is being built;
- who uses it;
- what the first buildable slice is;
- what components and state objects are required;
- what tools own which checks;
- how review and stop/continue behavior work;
- what appendix material is useful for;
- what is explicitly not claimed.

### BPP-13: Explicit Non-Claims

This plan and substrate do not claim:

- Phase 7 acceptance;
- thesis progress certification;
- monograph completion;
- BGS correctness;
- corrected-model status;
- implementation readiness;
- production readiness.

## Appendix Disposition Plan

Before any thesis rewrite, create:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/appendix_reader_utility_disposition.md
```

Required decisions:

| appendix unit type | default decision | rationale |
| --- | --- | --- |
| copied ledger rows | demote | Ledger archive is not reader-facing product design. |
| audit seeds without product consequence | cut | They do not help a reader build or inspect the product. |
| compact fixture examples tied to a gate | keep or summarize | They help test a component or reproduce a decision. |
| review-history tables | summarize | Useful only as authority trace, not as page mass. |
| build/test examples for MVP components | keep | Directly supports implementation planning without claiming readiness. |

## Thesis Rewrite Strategy After Substrate Acceptance

Do not expand the current thesis to satisfy page floors. After the product proposal substrate and
appendix disposition pass review, rewrite the thesis around this architecture:

| thesis part | rewrite role |
| --- | --- |
| Opening chapters | define the AI Postdoc product, user, workflows, and case evidence boundary |
| Architecture chapters | present architecture options, selected MVP, components, state, and control loop |
| Evidence chapters | show how case evidence changes product behavior and claim boundaries |
| Tool chapters | specify MCP/tool boundaries and build/test consequences |
| Review/recovery chapters | show review routing, human intervention, frontier queue, and failure recovery |
| Appendix | only retained reader-utility units; no filler ledger |

## Next Executable Frontier

```text
CREATE_BUILDABLE_AI_POSTDOC_PRODUCT_PROPOSAL_SUBSTRATE_AND_APPENDIX_DISPOSITION
```

Do not rewrite thesis body until this continuation plan is reviewed and the substrate artifacts are
created and reviewed.
