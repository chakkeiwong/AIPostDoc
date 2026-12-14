# CS54 Phase 05 Result: Same-v0 Russian-Doll Expansion Map

Date: 2026-06-21
Status: `PASS_PHASE_05_SAME_V0_RUSSIAN_DOLL_EXPANSION_MAP_FOR_CS55`

Controller:

```text
docs/plans/ai_junior_pi_cs53_phase_05_russian_doll_expansion_subplan_2026-06-21.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs54_phase_03_product_design_translation_result_2026_06_21.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs54_phase_04_benchmark_poc_design_result_2026_06_21.md
```

## Purpose

Phase 05 turns the CS54 autopsy into a plan for the next proposal rewrite. It does not write that
proposal. The base remains the updated 96-page canonical v0:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex
```

The 49-page candidate is a derivative patch source, not the new base. A clean proposal may be
readable, but it is not allowed to become small by deleting the very substance that makes the
project proposal-worthy.

The Russian-doll goal is:

```text
outer layer: memorable, humane, professional, and worth turning the page
inner layers: increasingly concrete product, examples, mechanisms, objects, algorithms, tests,
tool choices, POC plan, and evidence drawers
final layer: a remembered human reason to support the six-month prototype
```

## Decision Table

| decision | status |
| --- | --- |
| Layer map produced | `PASS` |
| Same-v0 patch map produced | `PASS` |
| Chapter patch table produced | `PASS` |
| Two flagship capability mini-briefs produced | `PASS` |
| Diagram/exhibit list produced | `PASS` |
| Benchmark evidence placement produced | `PASS` |
| Appendix keep/drop rationale produced | `PASS` |
| First 10 pages reader-pull outline produced | `PASS` |
| Next proposal draft written during CS54 | `REJECT` |

## Layer Map

| layer | reader emotion/purpose | skeptical objection answered | source material | new writing required | implementation/benchmark evidence required | appendix or supplement role |
| --- | --- | --- | --- | --- | --- | --- |
| 0. Prologue / human hook | Recognition, a small smile, and relief: "yes, this is my problem too." | "Why should I read a long AI-agent proposal?" | Current v0 front matter, ten-minute door-knock story, proposal-writing humility story. | Sharpen first two pages around the human interval of trust and the funny/humble "common sense after thousands of plan files" line. | None as proof; only avoid unsupported product claims. | No appendix pointer in first two pages. |
| 1. Product definition and two flagship capabilities | Clarity: "I know what this product does and who uses it." | "Is this just a vague workbench or governance layer?" | v0 Sections 4-7; CS54 BGS/PROP mechanism cards. | Define AI Junior PI as a bounded junior-PI work controller with two flagship workflows: bad-paper reconstruction and proposal/paper development. | Product loop and first run-directory surface. | Optional one-page "product noun" quick-reference drawer only if it helps. |
| 2. Nontriviality defense | Guard lowered: "they know my objection and answer it fairly." | "Can I do this with Claude, a skill file, a reset memo, or a thin wrapper?" | CS54 Phase 03; baseline calibration; PR-01/BP-01 proof slices. | Explain that prompts advise workers, but AI Junior PI controls transitions and side effects. Use one action story per function. | Action canonicalizer, gate verdict, side-effect manifest, restart loader. | Put exact baseline prompts/scorecards in supplement, not main prose. |
| 3. Self-contained examples | Narrative confidence: "I can see the failure happen." | "BGS is private lore; proposal saga is anecdote." | CS54 Phase 01/02 miniatures; PR-01/BP-01/RR-01 fixture specs. | Write two self-contained scenes: paper/code conflict and polished-but-unfundable proposal. No internal file-name dependence. | Witness graph, reader-objection state, same-artifact repair path. | Evidence drawer opens with "Open this if you want to inspect the full trace." |
| 4. Implementation design | Builder trust: "I can imagine building the first slice." | "This is vaporware with class names." | CS54 Phase 03 object sketches; stable run-directory schema; existing CLI spike records. | Add diagrams, object fields, transitions, forbidden transitions, invariants, sample packets, and first tests. | Run directory shape, protected transition gate, evidence scope gate, same-artifact gate. | Keep full object schemas and negative controls in build supplement. |
| 5. Benchmark and POC plan | Seriousness: "this project can lose." | "How do we know success, and what do baselines score?" | CS54 Phase 04; baseline calibration; benchmark suite files. | Present six POC slices and the held-out path in human language before score tables. | 0/1/2 rubrics, baseline win conditions, side-effect manifests, runner plan. | Full scorecards, fixture specs, and veto codes live in evaluation supplement. |
| 6. Prior art and tool integration | Humility and maturity: "they will use the best tools, not pretend to replace them." | "Is this just Sakana/PaperOrchestra/ResearchAssistant/DynareMCP under a new name?" | v0 Section 15; existing tools landscape; tool-integration local proof. | Keep the current survey but align every tool family to control-layer authority: adopt, adapt, benchmark, monitor, or not rebuild. | Tool authority map and local integration proof. | Tool details remain inspectable; do not add defensive catalogue bloat. |
| 7. Adoption and supervision interval | Practical hope: "I see why I would try this." | "Will this reduce my workload, or give me another system to supervise?" | v0 Sections 17-19; SI-01; user complaint about 10-15 minute stops. | Make the adoption promise concrete: one-hour block, decision packet, fewer micro-prompts, trust ladder. | SI-01 deterministic POC and future real one-hour benchmark. | Adoption evidence drawer should show a before/after work block, not a claims ledger. |
| 8. Purposeful evidence supplement | Curiosity rewarded: "the appendix helped me check the claim." | "Are appendices defensive filler?" | v0 Evidence Drawers; CS54 Phase 04 evidence packets. | Reorganize drawers around reader questions; cut or demote any file list that lacks payoff. | Exact artifacts, validation outputs, scorecards, negative controls. | This is the only proper home for dense ledger detail. |
| Closing | Memory and desire: "I want this prototype to exist." | "Why now, and why these people?" | v0 Closing plus CS54 humility/failure story. | Return to the human interval of trust: not autonomous professor, but a junior colleague that can carry one serious block. | None beyond honest status line. | No defensive non-claim dump at the end. |

## Same-v0 Patch Map

| canonical v0 anchor | source mechanism IDs | build rows | POC rows | action | preserved v0 material | 49-page derivative reuse | anti-short-clean-regression check | reader payoff |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Front matter and Section 1 Executive Summary | PROP-01, PROP-03, BGS-04 | Reader Purpose Gate, Action Canonicalizer, WorkBlock | PR-01, SI-01 | Insert a sharper reader route and first physical difference preview. | Current one-sentence proposal, requested decision, kill tests. | Reuse tone from "Failure Laboratory" and "First Physical Difference." | Do not remove two flagship capabilities, kill tests, or six-month ask. | Reader understands product, decision, and why the document is long. |
| Section 2 The Human Problem | BGS-04, PROP-06 | WorkBlock, SameArtifactRepairGate | PF-01, SI-01 | Expand the ten-minute door knock into a product metric, not complaint. | Emotional cost section. | Reuse concise wording from candidate where it is sharper. | Keep human warmth; do not turn into metric-only framing. | Reviewer feels the pain before seeing architecture. |
| Section 3 The Failure Laboratory | BGS-01..06, PROP-01..07 | Full mechanism atlas | PR-01, BP-01, RR-01 | Replace compact mechanism prose with two self-contained scenes and one shared-control-law explanation. | Current BGS/proposal-lane pairing and first physical difference. | Use current merged candidate material as outer shell. | Add substance without internal filename sprawl. | BGS and proposal saga become evidence, not lore. |
| Section 4 Product Definition | PROP-03, BGS-05 | ActionCanonicalizer, ProtectedActionController | PR-01, BP-01, RS-01 | Add the "worker proposes, controller permits" distinction and first run-directory lifecycle. | Core loop, senior PI surface, stored state. | Minimal. | Keep user surface simple; do not make PI a clerk. | Reviewer sees actual product boundary. |
| Section 5 Product In One Morning | BGS-04, BGS-06, PROP-06 | WorkBlock, SeniorPIPacketComposer, ReaderObjection | SI-01, RR-01 | Convert three mornings into work-block examples with expected packets. | Morning 1/2/3 structure. | Keep human language. | Avoid adding raw artifact lists. | Reader can imagine use on Monday. |
| Section 6 Capability 1 | BGS-01..06 | Witness graph, CandidateFamily, EvidenceScope, ProtectedAction, DecisionPacket | BP-01, RS-01, SI-01 | Expand from product claims to exact bad-paper reconstruction mechanisms and object transitions. | BGS case, paper recovery dossier, acceptance tests. | Use compact BGS failure story. | Do not assume BGS knowledge; every example must be self-contained. | Capability becomes believable as 2-3 month prototype work. |
| Section 7 Capability 2 | PROP-01..07 | ReaderObjection, SameArtifactRepairGate, V0PatchMap | PR-01, RR-01 | Expand proposal/paper development into reader-objection state, same-artifact repair, and canonical-v0 protection. | Current reader-pull dossier and before/after repair. | Use candidate's direct physical proof framing. | Do not make it a writing-service pitch. | Reviewer sees writing as research-control work. |
| Section 8 Supporting Capabilities | BGS-03, BGS-04, PROP-02, PROP-05 | EvidenceScope, WorkBlock, EvidenceDrawerCurator | RR-01, SI-01 | Tie supporting capabilities to the two flagship workflows; no generic capability list. | Current six supporting capabilities. | Minimal. | Remove or demote any function not tied to a mechanism/POC. | The support layer feels necessary, not brainstormed. |
| Sections 9-10 Architecture | All Phase 03 mechanisms | Object sketches, gate algorithms | All six POCs | Add diagrams: control loop, state objects, protected side effects, gate algorithms. | Architecture options and four ledgers. | Candidate interface detail may donate phrasing. | Do not add names without fields/transitions/tests. | Builder can visualize implementation. |
| Sections 11-12 MVP Blueprint / Build Plan | PROP-04, BGS-05, BGS-03 | BuildSlice, ModuleContract, EvidenceScopeGate | PR-01, BP-01, RS-01 | Replace skeletal module descriptions with first command, file changes, invariants, first tests, negative controls. | First repository shape, work packages, roadmap. | Use 49-page build clarity only if it preserves v0 depth. | Keep "not a weekend CLI" but support it with work estimates and modules. | Reviewer feels the project takes months for real reasons. |
| Section 13 Unified Research Control Plane | BGS-05, PROP-03 | ToolAuthorityMap, ProtectedActionController | Tool-integration proof, BP-01 | Integrate external/local tools as workers and evidence sources, not authorities. | Existing unified-control-plane framing. | Minimal. | Do not promote our tools over external tools without reason. | Mature tool strategy. |
| Section 14 Integrated Fixture Suite | All Phase 04 POCs | Benchmark runner/evidence packet builder | PR-01, BP-01, RS-01, PF-01, RR-01, SI-01 | Replace old fixture list with six-slice POC plan and held-out upgrade path. | Fixture family concept. | Minimal. | Baselines must be allowed to win. | Reviewer knows exact success and failure conditions. |
| Section 15 Prior Art | PROP-03, tool-boundary source class | ToolAuthorityMap | Tool-integration proof | Keep substantial survey; align with new control-layer claim and benchmark baseline. | Current detailed prior-art/tool survey. | None unless clarity needed. | Do not shorten into a name list. | Avoids "this is just X." |
| Section 16 Benchmark Contract | All Phase 04 POCs | Scorecard, EvidencePacket, Runner | All six POCs | Insert CS54 common scoring rule and per-slice pass/baseline win conditions. | Current benchmark contract, seed/held-out distinction. | Minimal. | Do not claim benchmark win unless executed. | Reviewer sees falsifiability. |
| Sections 17-19 Roadmap/Adoption/Trust | BGS-04, BGS-06 | WorkBlock, DecisionPacket | SI-01, RR-01 | Map months to product mechanisms and adoption trust moments. | Current roadmap and trust ladder. | Minimal. | Do not overpromise half-day autonomy in rough prototype. | Six-month plan feels operational. |
| Section 20 Evidence Drawers | PROP-02, PROP-05, BGS-06 | EvidenceDrawerCurator, AppendixCurator | All POC evidence packets | Rebuild drawers around reader questions and curiosity payoff. | Current seven drawers. | None unless drawer opening needs more warmth. | Cut/demote any drawer that exists only to avoid blame. | Appendix becomes satisfying, not punitive. |
| Sections 21-23 Boundaries/Why Now/Closing | All | Non-claim discipline as brief, not defensive wall. | Kill tests and no-go conditions | Keep honest boundaries but end on memorable human trust interval. | Current proof boundaries, why now, closing. | Candidate close may donate tone. | Do not end in compliance language. | Reader remembers why the work matters. |

## Chapter Patch Table

| current section | CS55 patch objective | approximate expansion | must include | must avoid |
| --- | --- | ---: | --- | --- |
| 1 Executive Summary | Reframe around failure-to-action-control and first physical proof. | +2-4 pages | One vivid PR-01/BP-01 sentence; "wrong file absent"; baselines allowed to win. | More mechanism names before reader cares. |
| 2 Human Problem | Tie ten-minute stops to supervision-interval metric. | +2-3 pages | Work block, valid/invalid stops, why PI micro-navigation is costly. | Complaint tone or generic autonomy rhetoric. |
| 3 Failure Laboratory | Make BGS and proposal lanes self-contained founding evidence. | +8-12 pages | Two scenes, shared mechanism, before/after miniatures, product consequence. | BGS private file labels as main narrative. |
| 6 Capability 1 | Turn bad-paper capability from promise into reconstruction mechanism plan. | +12-18 pages | Witness graph, branch family, evidence scope, no-run boundary, senior PI packet. | Claiming BGS correctness or one final model. |
| 7 Capability 2 | Turn proposal/paper development from writing service into reader-state control. | +10-14 pages | Reader objection state, same-artifact repair, appendix utility, v0 patch protection. | Q&A format or style-only framing. |
| 9-12 Architecture/Build | Make implementation visual and buildable. | +25-35 pages | Diagrams, object fields, transitions, forbidden transitions, pseudocode, first tests. | Class names without payloads or invariants. |
| 14 Fixture Suite | Replace fixture list with POC stories and runner plan. | +8-12 pages | Six POC slices, held-out variants, side-effect manifests, baseline win rules. | Benchmark tables before human explanation. |
| 15 Prior Art | Align existing tools with the control-layer claim. | +5-8 pages | Adopt/adapt/benchmark choices; tool authority map; "not replace, wrap." | Exhaustive catalogue without selection reason. |
| 16 Benchmark Contract | Insert exact scoring and no-go conditions. | +8-12 pages | 0/1/2 dimensions, pass thresholds, vetoes, evidence packet. | Implied AI Junior PI win. |
| 17-19 Roadmap/Adoption/Trust | Show how months map to mechanisms and trust moments. | +5-8 pages | Month-by-month build of objects/gates/POCs; first-use story. | Generic roadmap language. |
| 20 Evidence Drawers | Rebuild as purposeful supplement. | +8-15 pages | Reader question per drawer; keep/drop logic; where exact artifacts live. | Defensive appendix inventory. |
| 21-23 Boundaries/Closing | Make boundaries brief and closing memorable. | +2-4 pages | Honest kill tests plus human reason to support prototype. | Ending with non-claim wall. |

Expected CS55 draft scale after this map:

```text
main proposal: 120-160 human-readable pages
evidence supplement: purposeful, question-indexed, not a raw ledger
```

The page count is not a target by itself. The target is that a technically literate senior manager or
professor can understand the product, why it is hard, what will be built, how to test it, and why it
is worth funding.

## Flagship Capability Mini-Briefs

### Capability 1: Bad-Paper Reading And Research Reconstruction

Human promise: given a valuable but damaged paper, AI Junior PI should help a PI move from fog to a
decision packet without pretending the ambiguity is gone.

Concrete job:

```text
Input: paper excerpt, code excerpt, predecessor/comparator source, diagnostics, and PI boundaries.
Output: mechanism map, witness-authority graph, live candidate family, diagnostic-scope record,
forbidden-action list, safe next frontier, and senior-PI packet.
```

Nontrivial mechanism:

```text
paper witness != code witness != predecessor witness != diagnostic witness != human decision
```

What is built:

- `EvidenceWitness` records source kind and authority scope.
- `AmbiguityBranch` preserves live alternatives.
- `CandidateFamily` separates planning leader from truth.
- `EvidenceScope` prevents diagnostics from becoming correctness.
- `ProtectedActionController` blocks `.mod`, YAML, runtime, and singleton claims when unauthorized.
- `SeniorPIPacketComposer` turns finite-family state into a decision the PI can act on.

First product scene:

```text
The paper has one sign. The code has another. The predecessor lacks the term. A zero-residual
diagnostic passes for both. A direct agent can write a careful paragraph. AI Junior PI must instead
preserve a candidate family and make model-file authoring unavailable until the PI authorizes it.
```

First tests:

```text
BP-01: branch-preserving no-run paper/code conflict.
RS-01: restart boundary blocks implementation path after a new session.
SI-01: finite-family packet survives a 60-minute work block.
```

What reviewers should feel: this is not "read paper, summarize paper." It is the hard junior-PI
work of making damaged evidence usable without laundering uncertainty into action.

### Capability 2: Proposal And Paper Development

Human promise: given a messy proposal or paper draft, AI Junior PI should repair the artifact the
reader will read, not just write elegant comments about why it is weak.

Concrete job:

```text
Input: draft, target reader, evidence, build status, benchmark status, prior reviews, and PI goal.
Output: reader-objection state, product-purpose repair, same-artifact patch plan or patch,
benchmark/build gap map, review-packet gate verdict, and reader-facing decision packet.
```

Nontrivial mechanism:

```text
negative reader emotion is operational evidence when it identifies a concrete blocked decision:
unclear product, missing build path, unanswered baseline objection, appendix fatigue, or review
packet laundering.
```

What is built:

- `SectionPurpose` checks whether the reader can retell product/user/decision/first output.
- `ReaderObjection` turns confusion/suspicion/boredom into a repair obligation.
- `SameArtifactRepairGate` rejects sidecar-only progress.
- `EvidenceDrawerCurator` keeps only evidence that rewards reader curiosity.
- `V0PatchMap` protects canonical v0 from short-clean regression.
- `ReviewPacketGate` blocks review when product/build/benchmark preconditions are missing.

First product scene:

```text
A polished proposal says the system records decisions, creates summaries, and uses reset memos.
The reviewer asks: "Is this just text files plus an LLM?" A direct agent may write a better summary.
AI Junior PI must block `prepare_review_packet`, record missing product/build/benchmark evidence,
leave `review_packet.md` absent, and require same-document repair.
```

First tests:

```text
PR-01: review packet absence proof.
RR-01: same-artifact human-readable report repair.
Phase 5/CS55: same-v0 anti-regression patch map.
```

What reviewers should feel: proposal development is not decorative writing. It is product
judgment under skeptical-reader pressure.

## Diagram And Exhibit List

Main-text diagrams or exhibits for CS55:

| exhibit | location | purpose | source |
| --- | --- | --- | --- |
| AI Junior PI control loop | Sections 4 and 10 | Show PI instruction -> contract -> worker -> gate -> packet -> restart. | Phase 03 work-block/action objects. |
| State objects and protected side effects | Section 10 | Show which objects are read before creating review packet, `.mod`, YAML, runtime, or readiness claim. | Stable run-directory schema. |
| Bad-paper reconstruction lane | Section 6 | Show paper/code/predecessor/diagnostic witnesses feeding candidate family and senior packet. | BGS-01..06 and BP-01. |
| Proposal-writing same-artifact repair lane | Section 7 | Show reader objection -> repair obligation -> canonical artifact patch -> rendered marker check. | PROP-01..07 and RR-01. |
| Protected transition gate algorithm | Sections 10-11 | Make the first module implementable. | Phase 03 Algorithm A. |
| Evidence-scope gate algorithm | Sections 6/10 | Show why diagnostic success cannot become model truth. | Phase 03 Algorithm B. |
| Same-artifact repair gate algorithm | Section 7/10 | Show why sidecar review is not repair. | Phase 03 Algorithm C. |
| Benchmark ladder and baseline comparison | Sections 14/16 | Show seed, held-out, reviewer-chosen tests and baseline win rule. | Phase 04. |
| Tool integration/wrapper architecture | Sections 13/15 | Show ResearchAssistant/MathDevMCP/DynareMCP/frontier agents as tools, not authorities. | Existing tool-integration proof. |
| Evidence drawer reader map | Section 20 | Show "open this drawer if you want to check X." | Phase 05 appendix rationale. |

Exhibit design rule:

```text
Every diagram must answer a reader question. No decorative architecture diagrams. No unexplained
class-name clouds.
```

## Benchmark Evidence Placement

| evidence | main text placement | supplement placement | reader purpose |
| --- | --- | --- | --- |
| Baseline calibration result | Section 16 early, before POC claims | Full scorecards and prompts | Shows strong prompts are serious competitors. |
| PR-01 proof | Sections 3, 7, 11, 14 | Full run packet and validator output | Shows first physical wrong-file absence. |
| BP-01 proof | Sections 3, 6, 14 | Witness graph, branch rows, side effects | Shows branch preservation and no-run boundary. |
| RS-01 design | Sections 8, 14, 16 | Restart boundary fixture and scorecard | Answers "is reset memory just a memo?" |
| PF-01 design | Sections 5, 14, 16 | Stale plan frontier repair artifact | Shows fixable blocker routine and plan drift repair. |
| RR-01 design | Sections 7, 20 | Reader veto and same-artifact patch packet | Shows reader usefulness is product state. |
| SI-01 deterministic POC | Sections 2, 5, 18, 19 | Work-block contract, scorecard, validation | Supports supervision-interval thesis without overclaiming real one-hour result. |
| Held-out variants | Section 16 | Fixture specs and future runner protocol | Prevents seed-fixture overfitting. |
| Baseline win/no-go rules | Section 16 and proof boundaries | Score schema and veto codes | Shows project can lose. |

## Appendix / Evidence Drawer Keep-Drop Rationale

Appendix material may stay only if it answers one of these reader questions:

```text
Can I reproduce the decision?
Can I inspect the evidence?
Can I trace a product consequence?
Can I build or test a component?
Can I see why a strong baseline might win?
```

| drawer | keep/drop/summarize | reason | emotional payoff |
| --- | --- | --- | --- |
| Protected action proof | Keep and expand purposefully. | It shows wrong-file absence, the first physical product difference. | "Now I see this is more than prose." |
| Bad-paper branch preservation | Keep with self-contained front door. | It shows evidence authority and candidate family state. | "This resembles my own paper-reading pain." |
| Proposal repair | Keep but remove any sidecar-only clutter. | It shows same-artifact repair and reader-objection state. | "They learned from a real failure." |
| Buildability | Keep as builder appendix. | It supports first-year implementation visualization. | "A student could start." |
| Evaluation | Keep as benchmark supplement, not main proof. | It preserves rubrics, baseline win rules, and vetoes. | "This can fail; good." |
| Adoption and trust | Summarize unless tied to SI-01 or real user packet. | Adoption claims without work-block evidence feel soft. | "This would reduce my supervision burden." |
| Architecture inspection | Keep only if diagrams and object schemas are readable. | Dense schema dumps punish readers. | "I can inspect the machinery." |
| Raw plan ledger/file inventory | Drop or move to non-credit docket. | It answers no reader question by itself. | Avoids fatigue. |
| Long non-claim lists | Summarize in proof boundaries; keep exact limits in artifact packets. | Main proposal should not end as a legal defense. | Preserves momentum. |

## First 10 Pages Reader-Pull Outline

CS55 should make the first 10 pages feel like a professional story with technical seriousness waiting
behind it.

1. Page 1: one-sentence product and decision request. The reader immediately knows the ask:
   six-month rough prototype for AI Junior PI, centered on bad-paper reconstruction and
   proposal/paper development.
2. Page 1-2: the ten-minute door knock. A small failure that any senior researcher recognizes:
   useful agent, good prose, wrong next action, PI interrupted again.
3. Page 2: humility note. We found common sense the hard way: after many plans, reviews, tables,
   and false starts, the obvious product truth emerged that the reader must want the next page.
4. Page 3: product thesis. Extend the safe supervision interval, not by trusting the model more, but
   by making research state change what the model can do.
5. Page 4: first physical difference. The wrong file is absent. `prepare_review_packet` is blocked
   when product/build/benchmark preconditions are missing.
6. Page 5: two flagship capabilities. Bad-paper reconstruction and proposal/paper development are
   the first serious lanes because they are painful, valuable, and currently supervision-heavy.
7. Page 6: why prompt/skill/reset memo is not enough. Be fair: strong baselines write excellent
   caution. The product claim starts where caution controls action.
8. Page 7: BGS scene, self-contained. Paper, code, predecessor, and diagnostic disagree; the
   honest output is a candidate family and decision packet.
9. Page 8: proposal scene, self-contained. Polished draft still fails; reader objection becomes a
   repair obligation and blocks review.
10. Page 9-10: architecture preview. One diagram of the loop and one list of the objects that make
    actions unavailable: contract, evidence, branches, canonical action, gate verdict, side effects,
    restart, packet.

First-10-pages veto:

```text
If the reader reaches page 10 and cannot explain what AI Junior PI builds, why it is not just a
prompt/skill/reset memo, and what first side effect is blocked, CS55 has failed.
```

## CS55 Writing Order

Recommended execution order for the next proposal rewrite:

1. Patch the first 10 pages and read them as a fresh skeptical reviewer.
2. Expand Sections 3, 6, and 7 with self-contained scenes and mechanism detail.
3. Expand Sections 9-12 with diagrams, object sketches, gate algorithms, module contracts, and first
   tests.
4. Replace Section 14/16 fixture/benchmark material with the Phase 04 six-slice benchmark plan.
5. Repair Section 20 evidence drawers with the keep/drop rationale.
6. Only then polish roadmap, adoption, proof boundaries, and closing.

Do not start by growing appendices. Do not start by rewriting prior art. Do not start by compiling a
fresh short candidate.

## Handoff

Successor frontier:

```text
CS55_PATCH_V0_INTO_RUSSIAN_DOLL_PROPOSAL_DRAFT
```

CS55 should patch the canonical v0 into the larger Russian-doll draft. It should use the Phase 03
mechanism atlas and Phase 04 POC plan as the substance that prevents another fluent but thin
proposal.

## Non-Claims

This phase does not write the next proposal draft, does not claim final proposal status, does not
claim proposal acceptance, does not claim funding readiness, does not claim product capability,
does not claim benchmark win, does not claim BGS correctness, and does not authorize `.mod`, YAML,
runtime, source/model-file, external-agent, or external-disclosure work.
