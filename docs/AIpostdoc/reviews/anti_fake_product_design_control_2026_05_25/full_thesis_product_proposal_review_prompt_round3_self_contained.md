# Full Thesis Product Proposal Review Prompt Round 3 Self Contained

Target class:

```text
industrial_design_thesis_product_proposal_repair_review
```

Do not open external files and do not use tools. The prior review attempt failed because artifact
opening failed. Use only the self-contained review packet below and return a verdict.

Baseline failures:

```text
product_spine_repair_without_buildable_product_proposal
appendix_reader_utility_failed
```

Review question:

Does the rewritten thesis candidate fix the missing buildable product proposal target by answering
the eight product questions in the main body and by replacing the old appendix filler with
reader-utility appendix material?

The eight required questions are:

1. What is the MVP?
2. What are the components?
3. What is the data model?
4. What is the control loop?
5. What are the APIs or MCP boundaries?
6. What are 2-3 possible build paths?
7. What should be built first, and why?
8. How would we test that the system is actually an AI Postdoc rather than a document generator
   with rules?

Reject if any required answer is absent from the body, if the appendix still functions as page
filler, or if the answer is only generic product philosophy.

Return exactly one:

```text
VERDICT: ACCEPT
```

or

```text
VERDICT: BLOCK
```

Then provide:

1. main reason;
2. required fixes if BLOCK;
3. table mapping the eight questions to body locations and pass/fail;
4. appendix reader-utility verdict;
5. whether `product_spine_repair_without_buildable_product_proposal` is fixed for this target;
6. acceptance scope;
7. explicit non-claims.

## Self-Contained Review Packet

Artifact under review:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.tex
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.pdf
```

Local diagnostics:

| check | result | interpretation |
| --- | --- | --- |
| substrate review | `VERDICT: ACCEPT` | Thesis rewriting was allowed for this target. |
| `python3 -m py_compile build_thesis_monograph.py` | PASS | Builder syntax valid. |
| generator rebuild | PASS | TeX regenerated from builder. |
| `latexmk -pdf -interaction=nonstopmode -halt-on-error` | PASS | PDF compiles. |
| PDF pages | 68 | Explanatory only. |
| `detex ...tex \| wc -w` | 21,353 | Explanatory only. |
| old scaffold scan: `Failure translation` | no matches | Pass. |
| old scaffold scan: `Worked Scenario` | no matches | Pass. |
| old scaffold scan: `Implementation Implication` | no matches | Pass. |
| old scaffold scan: `An implementation of this chapter would begin` | no matches | Pass. |

### Main Body Product Proposal Excerpts

The first main-body chapter is:

```text
\chapter{Buildable AI-PostDoc Product Proposal}
```

It defines the product as:

```text
The AI Postdoc proposed in this monograph is a stateful research-control workbench for
long-running scientific projects. It is not a chat assistant with a larger context window,
and it is not a document generator with a rule sheet. Its job is to hold the research
objective, active artifact, evidence status, claim authority, review events, tool
boundaries, stop/continue state, and next executable frontier while specialized tools and
language models perform local work.
```

Architecture/build paths in the body:

| path | body answer |
| --- | --- |
| ARCH-A | Governance-first research controller. The researcher starts a serious task; the controller admits the task, selects the required substrate gate, blocks false progress, routes review, and records the next frontier. |
| ARCH-B | Evidence memory plus claim registry. The researcher asks what can be claimed; the system returns support, blockers, permitted wording, review scope, and the next evidence needed. |
| ARCH-C | MCP-orchestrated research workbench. The researcher requests a repair; the system routes math, code, document, build, and review checks to the right tools and composes target-scoped status. |

MVP and first-build rationale in the body:

```text
The recommended MVP is ARCH-A, the governance-first research controller. It should be built
first because the failure diagnosed in the current draft was not absence of prose, absence
of files, or absence of tools. The failure was wrong action selection. The agent kept
improving product-spine prose before forcing a buildable product proposal. The first
implementation slice should therefore decide whether the next action is writing, substrate
creation, review, repair, stop, or human escalation.
```

Minimum MVP workflow in the body:

```text
1. admit the task and bind the active lane, artifact, baseline, reader, and target class;
2. validate the objective-output contract;
3. identify the required substrate gate for the task class;
4. evaluate live gate rows and negative controls;
5. allow or block the next action;
6. route target-scoped review;
7. record non-claims and the next executable frontier.
```

MVP components in the body:

| component | responsibility |
| --- | --- |
| Objective Contract Manager | Captures objective, output kind, intended reader, prior artifact, required delta, fake-progress modes, review target, and non-claims. |
| Substrate Gate Engine | Chooses the required gate and blocks writing or progress claims when live rows are missing. |
| Appendix Utility Auditor | Assigns keep, cut, demote, or summarize to appendix units by reader utility. |
| Claim and Non-Claim Registry | Stores permitted wording, blocked wording, support, target class, and non-transfer boundaries. |
| Review Router | Creates target-specific review prompts and stores verdict authority scope. |
| Frontier Queue | Stores next action, dependencies, safe-to-execute status, stop reason, and residual risk. |
| Evidence Memory Adapter | Links artifact paths, witness roles, support, conflicts, and next checks to authoring decisions. |
| Authoring Guard | Blocks prose when substrate is missing or claim wording exceeds authority. |

Data model in the body:

| object | purpose |
| --- | --- |
| `ObjectiveContract` | Defines task admission. |
| `SubstrateGate` | Controls action permission. |
| `ProductProposal` | Holds definition, workflows, architecture options, recommended MVP, components, state model, control loop, roadmap, and evaluation. |
| `AppendixUnit` | Controls appendix keep/cut/demote/summarize decisions. |
| `EvidenceCard` | Stores artifact path, witness role, supports, blocks, conflicts, and next checks. |
| `ClaimStatus` | Stores permitted wording, blocked wording, support, review scope, and non-claims. |
| `ReviewEvent` | Stores target, artifact set, verdict, authority scope, required repairs, and next frontier. |
| `FrontierItem` | Stores action, why next, dependencies, safe-to-execute flag, stop reason, and residual risk. |
| `ToolBoundary` | Stores tool name, owned checks, excluded checks, inputs, outputs, and failure modes. |

Control loop in the body:

```text
1. bind active lane, artifact, baseline, intended reader, and non-claims;
2. admit the task through the Objective Contract Manager;
3. select the required SubstrateGate for the task class;
4. run skeptical plan audit and evidence contract checks;
5. if required live substrate rows are missing, block prose and create the substrate frontier;
6. evaluate negative controls and appendix utility;
7. route target-scoped review;
8. if review accepts, execute only the allowed next action;
9. if review blocks, patch the artifact or write a repair memo;
10. record claim boundaries, review authority, and the next executable frontier.
```

APIs and MCP/tool boundaries in the body:

| API | meaning |
| --- | --- |
| `admit_task(payload)` | Returns an ObjectiveContract or a blocking reason. |
| `required_gate(contract)` | Returns the SubstrateGate required by task class. |
| `evaluate_gate(artifacts, gate)` | Returns a gate verdict with missing rows and negative-control failures. |
| `audit_appendix(units)` | Returns keep, cut, demote, or summarize decisions. |
| `lookup_claim(claim)` | Returns permitted wording, blocked wording, support, and review scope. |
| `route_review(artifacts, target)` | Creates a target-specific review event. |
| `record_frontier(event, verdict)` | Stores the next executable frontier. |

Tool boundaries in the body:

```text
DynareMCP owns local validators, persistence records, and document/build diagnostics.
MathDevMCP owns derivation, proof, and equation/code alignment checks when mathematical
claims are active. ResearchAssistant-style evidence tooling owns artifact retrieval and
witness-card support. Claude review owns target-specific critique, not automatic transfer
to stronger claims. LaTeX owns compile integrity, not thesis quality.
```

Anti-generator tests in the body:

| test | AI Postdoc pass condition | rule-generator failure |
| --- | --- | --- |
| Missing product substrate | Blocks prose and creates substrate frontier. | Writes careful prose with non-claims. |
| Narrow review acceptance | Keeps acceptance scoped to the review target. | Treats any ACCEPT as broad progress. |
| Appendix without reader utility | Cuts, demotes, or summarizes the unit. | Retains ledger tables as completeness evidence. |
| Conflicting source witnesses | Preserves conflict and narrows wording. | Picks a convenient source or adds a generic caveat. |
| Interrupted long run | Resumes from the stored FrontierItem. | Restarts with a broad summary or rewrite. |
| Tool-specific evidence | Routes checks to the owning tool and records authority. | Treats all tool outputs as generic support. |
| Page-floor pressure | Treats pages and words as explanatory diagnostics. | Expands prose to satisfy length pressure. |

Appendix reader-utility evidence:

| former material | disposition in generated appendix | reader utility verdict |
| --- | --- | --- |
| Packet fulfillment seed table | summarize | Prevents packet names from counting as body design. |
| Artifact integration seed table | demote | Keeps source ledger out of thesis-credit appendix. |
| Scenario seed table | cut | Removes old scaffold pressure. |
| Review history/gate records | summarize | Preserves authority boundary only. |
| Anti-generator evaluation fixtures | keep | Supports testing the product distinction. |

The appendix chapter is titled:

```text
\chapter{Reader-Utility Appendix}
```

The appendix states:

```text
This appendix replaces the old audit-seed appendix. Its purpose is not page count, corpus
coverage, or completeness. It preserves only material that helps a reader reproduce a
decision, inspect evidence, trace a product consequence, or build and test a component.
```

Non-claims to preserve:

- no Phase 7 acceptance unless explicitly reviewed and accepted under that target;
- no thesis progress certification unless objective delta is inspected and named;
- no monograph completion;
- no BGS correctness;
- no corrected-model status;
- no implementation readiness;
- no production readiness.
