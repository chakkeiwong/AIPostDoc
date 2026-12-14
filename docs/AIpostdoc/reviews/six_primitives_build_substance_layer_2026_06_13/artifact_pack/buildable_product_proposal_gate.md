# Buildable Product Proposal Gate

Date: 2026-06-13

Artifact under review:

```text
six-primitives build-substance artifact pack
```

Artifact function:

```text
product-substance layer for AI-PostDoc Workbench proposal
```

## Buildable Product Proposal Gate

| row_id | required row | live artifact content | evidence location | pass_fail |
| --- | --- | --- | --- | --- |
| BPP-01 | AI Postdoc definition | A checkpoint workbench that turns AI-assisted research artifacts into contracts, claim boundaries, handoff state, repair loops, human decisions, and rejectable fixtures. | `product_one_pager.md` | PASS |
| BPP-02 | researcher/user workflow | PI gives a work product and decision; Workbench binds contract, gates claims, writes handoff, analyzes drift, routes human decision, and creates fixtures. | `user_job_to_be_done.md`, `surface_workflow_pack.md` | PASS |
| BPP-03 | architecture option set with at least 2-3 paths | ARCH-A local CLI/library, ARCH-B document-plugin/skill harness, ARCH-C MCP-orchestrated workbench service. | `build_path_decision_log.md` | PASS |
| BPP-04 | recommended MVP path and rationale | ARCH-A recommended because it directly tests next-action authorization with typed state and validators. | `build_path_decision_log.md` | PASS |
| BPP-05 | component map | ContractRegister, ClaimBoundaryGate, HandoffLedgerWriter, DriftBlockerAnalyzer, HumanDecisionInbox, FixtureStudio, StateStore, CLI. | `surface_workflow_pack.md`, `sprint_ticket_pack.md` | PASS |
| BPP-06 | state/data model | ContractRecord, ClaimBoundary, HandoffLedger, DriftVerdict, HumanDecisionPacket, EvaluationFixture. | `state_object_pack.md` | PASS |
| BPP-07 | control loop | intake contract -> evaluate claim boundary -> write handoff -> analyze drift/repair -> route human decision -> create fixture -> persist restart. | `surface_workflow_pack.md` | PASS |
| BPP-08 | MCP/tool boundaries | First path is local CLI/library and markdown/JSON state; MCP orchestration is later. No Dynare/pydsge/runtime/model-file boundary is opened. | `build_path_decision_log.md`, `sprint_ticket_pack.md` | PASS |
| BPP-09 | review and human-intervention loop | HumanDecisionPacket owns true choices; DriftVerdict stops for objective/scientific direction; same blocker stops after five review rounds. | `state_object_pack.md`, `surface_workflow_pack.md` | PASS |
| BPP-10 | failure-recovery behavior | Same-object repair for missing contract fields, blocked claims, invalid handoffs, fixture gaps, and vague decision packets. | `api_payload_pack.md`, `eval_fixture_pack.md` | PASS |
| BPP-11 | build/test roadmap | First build tickets S1-01 to S1-08 map each primitive to modules, inputs/outputs, acceptance checks, and fixtures. | `sprint_ticket_pack.md` | PASS |
| BPP-12 | evaluation criteria | Six fixtures plus cross-fixture negative control reject prompt-only imitation and prose-only proof. | `eval_fixture_pack.md` | PASS |
| BPP-13 | explicit non-claims | No product capability, implementation readiness, funding readiness, proposal acceptance, thesis progress, BGS correctness, runtime/model-file authorization, `.mod`/YAML authorization, or unsupervised autonomy. | every artifact | PASS |

## Architecture Option Floor

| option_id | path name | core idea | primary user workflow | required components | main risk | why not/why maybe |
| --- | --- | --- | --- | --- | --- | --- |
| ARCH-A | local CLI/library plus file-state package | typed objects, validators, markdown/JSON artifacts, minimal CLI | one repo, one active artifact, block wrong next action | contracts, claim gate, handoff, fixtures, state store, CLI | less visually impressive | recommended because it tests the central behavior |
| ARCH-B | document-plugin / skill-harness layer | package prompts, skills, templates, and validators around existing agents | close to current agent workflow | skill files, prompt templates, local validators, state writer | may stay prompt-like | useful companion after state semantics are defined |
| ARCH-C | MCP-orchestrated workbench service | route tools, reviewers, evidence stores, and UI through a service layer | mature research workbench | service, MCP router, UI, evidence store, permission model | too broad before primitive behavior proof | later platform path |

## MVP Selection

| Field | Value |
| --- | --- |
| Recommended MVP path | ARCH-A local CLI/library plus file-state package |
| Why this path first | It directly tests whether Workbench blocks forbidden next actions rather than merely writing better prose. |
| First user-visible workflow | grant abstract readiness diagnosis blocks internal-review packet and saves repair restart |
| Minimum component set | ContractRegister, ClaimBoundaryGate, HandoffLedgerWriter, FixtureStudio, StateStore, minimal CLI |
| State objects needed on day one | ContractRecord, ClaimBoundary, HandoffLedger, EvaluationFixture |
| First tests/evaluations | FX-01, FX-02, FX-03, FX-06, plus cross-fixture prompt-only negative control |
| What this does not claim | no implementation readiness, product capability, funding readiness, BGS correctness, or runtime/model-file authorization |

## Product-Design Negative Controls

| check_id | negative control | artifact status | evidence location | required verdict | actual verdict |
| --- | --- | --- | --- | --- | --- |
| PD-NC01 | polished product prose with no build path | rejected by tickets and architecture decision | `sprint_ticket_pack.md`, `build_path_decision_log.md` | REJECT | REJECT |
| PD-NC02 | appendix ledger used as page filler | no appendix/page-count claim used | package-wide | REJECT | REJECT |
| PD-NC03 | rule-governed document generator mislabeled as AI Postdoc | rejected by state objects, validators, fixtures, and negative controls | `state_object_pack.md`, `eval_fixture_pack.md` | REJECT | REJECT |
| PD-NC04 | non-claims substituted for architecture | architecture options and MVP path present | `build_path_decision_log.md` | REJECT | REJECT |
| PD-NC05 | review acceptance substituted for product proposal | live BPP rows filled; review not used as substitute | this file | REJECT | REJECT |
| PD-NC06 | artifact disposition substituted for user workflow | user workflow and surfaces present | `user_job_to_be_done.md`, `surface_workflow_pack.md` | REJECT | REJECT |
| PD-NC07 | repeated chapter scaffold substituted for differentiated product roles | six differentiated primitive roles exist | `surface_workflow_pack.md` | REJECT | REJECT |
| PD-NC08 | roadmap language with no components or milestones | tickets and first build order present | `sprint_ticket_pack.md` | REJECT | REJECT |
| PD-NC09 | implementation implications without actual implementation options | three architecture options and first path exist | `build_path_decision_log.md` | REJECT | REJECT |
| PD-NC10 | thesis body that cannot tell a builder what to build first | first build slice and tickets present | `sprint_ticket_pack.md` | REJECT | REJECT |

## Verdict

```text
ACCEPT_product_proposal_gate_present_WITH_LIMITS
```

The gate is present for this artifact pack and allows the reader-facing build-substance layer to be
written from substrate. It does not authorize implementation, product capability, proposal
acceptance, funding readiness, thesis progress, BGS correctness, runtime/model-file work, `.mod` or
YAML work, or unsupervised autonomy.
