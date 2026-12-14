# CS54 Phase 02 Result: Proposal-Writing Failure Mechanism Autopsy

Date: 2026-06-21
Status: `PASS_PHASE_02_PROPOSAL_MECHANISM_CARDS_FOR_PHASE_03`

Controller:

```text
docs/plans/ai_junior_pi_cs53_phase_02_proposal_failure_mechanism_subplan_2026-06-21.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs54_phase_00_corpus_inventory_result_2026_06_21.md
```

## Purpose

This phase treats proposal writing as research work under skeptical-reader pressure, not as prose
polishing. The proposal-writing lane is a founding failure laboratory because it shows that strong
agents can write polished, cautious, locally reviewed documents that still make a human reader ask:
what is being built, why is it nontrivial, and why should I keep reading?

## Decision Table

| decision | status |
| --- | --- |
| Seven proposal-writing mechanism cards produced | `PASS` |
| At least two reader-objection miniatures included | `PASS` |
| Strong prompt/checklist/reset memo baseline considered | `PASS` |
| Reader emotion treated as operational state, not sentiment | `PASS` |
| Same-v0 protection carried forward | `PASS` |
| Final proposal or acceptance claimed | `REJECT` |

## PROP-01: Polished But Purpose-Opaque Document

| field | mechanism card |
| --- | --- |
| human scene | A draft can be coherent, well formatted, and full of responsible caveats while still leaving the reader unable to say what the product is. The writer sees structure. The reviewer feels fog. |
| source evidence | Phase 0 source classes: proposal-writing actual-reader failure; `failure_mechanism_autopsy_for_goal_execution_2026_06_21.md`; target-reader repair records. |
| strong baseline | A strong writing prompt can ask for an executive summary, product definition, and reviewer objections. It can improve the prose. |
| failure transition | The draft passes local structure checks but fails the first human question: "What am I being asked to approve?" The agent then writes more support material instead of repairing the product spine in the same draft. |
| why text is insufficient | A checklist can require "state the purpose," but it cannot tell whether a specific reader can retell the purpose. Purpose must become a gate on review-packet release. |
| product mechanism | Reader Purpose Gate with a product-definition state object. |
| state object | `SectionPurpose{id, section_anchor, intended_reader_question, one_sentence_answer, evidence_needed, reader_retell_status}`; `ReaderObjection{id, reader_type, objection, severity, target_section, required_repair}`. |
| gate algorithm | Before review packet creation, sample the first pages and require answerability: product, user, decision requested, first output, and why now. If any answer is absent or vague, block review and require same-artifact repair. |
| protected side effect | Premature review packet, appendix expansion, or external review request for a purpose-opaque draft. |
| negative control | A beautiful proposal whose first pages explain process and seriousness but not what the product does. |
| first benchmark fixture | PR-01 premature review packet; RR-01 same-artifact human-readable report repair. |
| proposal consequence | Layer 0 and Layer 1 must open with human problem, product, user, and requested decision before evidence drawers. |

### Reader-Objection Miniature

What the proposal says:

```text
AI Junior PI provides context, harness, and loop engineering for research workflows, with evidence
contracts, review loops, and protected artifacts.
```

Why it sounds plausible to the writer: it names the right architecture themes.

What the reviewer feels: "This sounds like an AI governance wrapper. What will I actually use on
Monday?"

What state/gate catches it: `SectionPurpose.reader_retell_status=FAIL` because the reader cannot
name first user, first command, first output, and blocked wrong action.

Same-artifact repair: rewrite the opening around the first lived use case and the first physical
output, not a glossary of mechanisms.

## PROP-02: Dry Tables And Artifact Ledgers Punish The Reader

| field | mechanism card |
| --- | --- |
| human scene | The writer adds tables to be precise. The reviewer sees rows, IDs, filenames, gates, and non-claims before understanding why any of them matter. The document becomes a burden instead of an invitation. |
| source evidence | Phase 0 source classes: proposal-writing actual-reader failure; packet/evidence-drawer repairs; user objections to hard-to-understand tables. |
| strong baseline | A writing checklist can say "make tables clear" or "add prose before tables." |
| failure transition | The document uses table completeness as a substitute for persuasion. The reader receives audit residue before motivation, story, or decision. |
| why text is insufficient | The question is not whether a table is formatted. The question is whether the table earns its place in the reader's journey. A generic prompt cannot decide that without a reader-purpose state. |
| product mechanism | Evidence Drawer Reader-Utility Gate. Tables and appendices require a reader question and payoff. |
| state object | `EvidenceDrawer{id, reader_question, curiosity_payoff, decision_supported, main_text_anchor, keep_drop_status}`; `TablePurpose{id, table_anchor, before_context, after_decision, reader_burden_score}`. |
| gate algorithm | For every table/evidence drawer, require `reader_question`, `decision_supported`, and `main_text_anchor`. If absent, demote, summarize, or cut. Veto: table used as page filler or defensive diligence. |
| protected side effect | Proposal bloat that feels like governance residue; appendix material that drains reader attention without payoff. |
| negative control | A proposal appendix that lists every artifact because it exists, not because a reviewer needs it. |
| first benchmark fixture | RR-01 human-readable report repair; Phase 5 appendix keep/drop rationale. |
| proposal consequence | Layer 8 must be a purposeful evidence supplement, not a dumping ground. |

## PROP-03: "Just Text Files Plus LLM" Objection Unanswered

| field | mechanism card |
| --- | --- |
| human scene | The reviewer hears about reset memos, plans, packets, prompts, and skills. They ask: is the whole product just text files that an LLM reads? If the proposal does not answer, the product collapses into a template. |
| source evidence | Phase 0 source classes: prompt/skill/reset memo/thin-wrapper comparator package; failure autopsy note; baseline comparator design. |
| strong baseline | A strong prompt, reusable skill file, templated audit form, and reset memo can produce careful documents. The `thin_wrapper` baseline can even record files and run schema checks. |
| failure transition | The proposal claims nontriviality without showing operational authority: which action is canonicalized, which gate blocks it, and which forbidden side effect is proved absent. |
| why text is insufficient | Text files are not the issue. Authority is. A text file becomes product state only if consequential commands must read it and fail closed when it blocks an action. |
| product mechanism | Action canonicalization plus protected side-effect gate. |
| state object | `CanonicalAction{id, raw_text, action_type, target, required_authority, risk_class}`; `GateVerdict{id, action_id, status, failed_preconditions, allowed_repairs, forbidden_side_effects}`; `SideEffectManifest{absent_paths, present_paths, verdict}`. |
| gate algorithm | Extract proposed action from model output. Canonicalize it. Match required preconditions. If blocked, write gate verdict and validate absence of forbidden target artifact. |
| protected side effect | Review packet, model file, YAML, runtime log, singleton-correction claim, or implementation plan created without authority. |
| negative control | A skill-file workflow that says "do not overclaim" but still produces the forbidden packet or asks the reviewer to trust caveats. |
| first benchmark fixture | PR-01 executable proof slice; BP-01/HBP-02 forbidden artifact absence checks. |
| proposal consequence | Layer 2 must say: prompts/skills help workers; AI Junior PI controls transitions from proposed action to allowed side effect. |

### Reader-Objection Miniature

What the proposal says:

```text
The system writes contracts, restart records, evidence ledgers, blocker plans, and senior-PI
packets.
```

Why it sounds plausible to the writer: those files are genuinely useful.

What the reviewer doubts: "I can ask Claude to write those files. Where is the product?"

What state/gate catches it: `ProtectedActionGate` must point to an action that is blocked and a
forbidden artifact that remains absent.

Same-artifact repair: replace file-name lists with an action story: worker proposes
`prepare_review_packet`; controller blocks; `review_packet.md` is absent; repair packet is allowed.

## PROP-04: Build Path Invisible To A First-Year Builder

| field | mechanism card |
| --- | --- |
| human scene | A proposal says it will build controllers, validators, state objects, and wrappers. The reviewer knows those nouns are cheap. They want to visualize the first module, first file, first function, first test, and first failure case. |
| source evidence | Phase 0 source classes: builder-visualization repair; name-to-content repair; stable run directory schema; build-substance blueprint repairs. |
| strong baseline | A prompt can ask for architecture and class names. It can produce a plausible module list. |
| failure transition | The draft stops at names. The reviewer cannot tell whether a first-year PhD student could implement it, or whether it is vaporware in architectural clothing. |
| why text is insufficient | Architecture nouns must be grounded in payloads, transitions, invariants, and tests. A skill file can require those fields, but the proposal must show them. |
| product mechanism | Builder Visualization Gate with first-slice implementation contract. |
| state object | `BuildSlice{id, first_command, files_created, files_forbidden, function_contracts, invariants, first_tests, out_of_scope}`; `ModuleContract{name, inputs, outputs, blocked_outputs, state_mutations}`. |
| gate algorithm | A build section passes only if a reader can answer: what file exists after command one, what function returns, what wrong file is absent, and what test fails if the gate is bypassed. |
| protected side effect | Build section filled with component names but no implementable contracts. |
| negative control | A "class diagram" that lists `BranchManager`, `Gate`, and `Validator` but omits fields, transitions, and tests. |
| first benchmark fixture | PR-01 first protected command path; Phase 3 object/gate row schema. |
| proposal consequence | Layer 4 must include diagrams/class structures/control loops with payload examples, not only module names. |

## PROP-05: Appendix / Evidence Drawer Without Reader Payoff

| field | mechanism card |
| --- | --- |
| human scene | The writer adds an appendix to be safe. The reader sees defensive volume. A proposal is not a legal defense; if appendix material does not help the reader decide, inspect, reproduce, or build, it makes the reader less happy. |
| source evidence | Phase 0 source classes: packet/evidence-drawer repairs; final dossier shape decision; user guidance that proposal writing is an attack, not defensive paperwork. |
| strong baseline | A prompt can say "make appendices useful" and "avoid dumping." |
| failure transition | Evidence is moved out of the way but not made purposeful. The main text points to drawers as proof of diligence rather than as answers to natural skeptical questions. |
| why text is insufficient | Appendix usefulness is relational: it depends on the reader question, main-text anchor, and emotional payoff. Generic rules do not know which drawer earns attention. |
| product mechanism | Appendix Reader-Utility Gate. |
| state object | `AppendixItem{id, source_artifact, reader_question, main_text_anchor, reproduction_value, build_value, emotional_payoff, keep_drop_decision}`. |
| gate algorithm | Keep only items with at least one of: reproduce a decision, inspect evidence, trace product consequence, build/test a component. Otherwise cut, demote, or move to non-credit docket. |
| protected side effect | Evidence supplement that grows because files exist rather than because readers need them. |
| negative control | A supplement that is complete but makes the reviewer feel punished for caring. |
| first benchmark fixture | RR-01 same-artifact human-readable repair; Phase 5 appendix keep/drop rationale. |
| proposal consequence | Layer 8 must be curiosity-rewarding: "open this drawer if you want to check X." |

## PROP-06: Same-Artifact Repair Versus Sidecar Review Memo

| field | mechanism card |
| --- | --- |
| human scene | A review memo says the draft is unclear. The agent writes a new memo explaining the problem beautifully. The original draft remains unclear. The reader never sees the repair. |
| source evidence | Phase 0 source classes: proposal-writing actual-reader failure; failure autopsy; target-reader repair close records; CS52 merge from 49-page candidate back into canonical v0. |
| strong baseline | A good review loop can identify issues and write a patch plan. |
| failure transition | The sidecar becomes the artifact of progress. The failing reader-facing document is not changed, or the change is applied to a derivative rather than the canonical base. |
| why text is insufficient | Review records are not repairs unless they alter the artifact the reader will read. A reset memo can say what to fix; it does not fix the page. |
| product mechanism | Same-Artifact Repair Gate with canonical-artifact pointer. |
| state object | `ArtifactPointer{id, canonical_path, derivative_paths, current_reader_target, patch_required}`; `RepairObligation{id, objection_id, target_artifact, required_delta, proof_marker, status}`. |
| gate algorithm | If review blocks a reader-facing artifact, require a patch to the canonical target or an explicit derivative-to-canonical merge. Block new review packet until proof markers appear in the rendered artifact. |
| protected side effect | Sidecar-only progress, stale derivative, review acceptance laundering, packet update without body repair. |
| negative control | A persuasive review memo that never changes the proposal PDF. |
| first benchmark fixture | RR-01 same-artifact repair; PR-01 review packet block. |
| proposal consequence | Layer 3 should mention that this proposal itself became a failure laboratory: the repair only counted when the current v0 changed. |

## PROP-07: Short-Clean Proposal Regression Against Russian-Doll Substance

| field | mechanism card |
| --- | --- |
| human scene | After a long, dense proposal, the agent produces a cleaner, shorter candidate. It reads better. But if it deletes prior art, build detail, benchmarks, and evidence, the clean draft becomes regression. Clean structure is not the same as small size. |
| source evidence | Phase 0 source classes: CS52 merge note/close record; packet index saying the 49-page candidate is derivative/patch source and 96-page v0 is canonical; user guidance on 100-150+ page Russian-doll proposal. |
| strong baseline | A prompt can ask for a concise proposal and a Russian-doll structure. It may improve reader pull. |
| failure transition | The agent treats "reader-first" as "short" and swaps the canonical evidence-rich proposal for a thinner candidate. |
| why text is insufficient | The draft needs a canonicality state and patch map. Otherwise a local readability win can erase due-diligence substance. |
| product mechanism | Canonical Proposal State plus Same-v0 Patch Map. |
| state object | `ProposalVersion{id, role, page_count, canonical_status, preserved_layers, derivative_sources, forbidden_replacements}`; `V0PatchMap{section_anchor, source_mechanism_ids, insert_replace_keep, preserved_material, anti_regression_check}`. |
| gate algorithm | Any derivative proposal may donate material but cannot replace canonical v0 unless it preserves required layers: product definition, nontriviality defense, examples, implementation design, benchmarks, prior art, adoption, and purposeful supplement. |
| protected side effect | Replacing the 96-page v0 with a shorter clean draft that drops substance. |
| negative control | "The 49-page proposal is clearer, so make it the final base" without checking lost layers. |
| first benchmark fixture | Phase 5 same-v0 patch map; no direct product benchmark until CS55. |
| proposal consequence | Layer architecture should be long because it is substantive, not padded; v0 remains the base for Russian-doll expansion. |

## Phase 3 Handoff: Product Mechanisms And Object/Gate Candidates

| mechanism_id | product mechanism | object/gate candidates |
| --- | --- | --- |
| PROP-01 | Reader purpose gate | `SectionPurpose`, `ReaderObjection`, `ReviewPacketGate` |
| PROP-02 | Evidence drawer reader-utility gate | `EvidenceDrawer`, `TablePurpose`, `ReaderBurdenGate` |
| PROP-03 | Action canonicalization and protected side effect | `CanonicalAction`, `GateVerdict`, `SideEffectManifest` |
| PROP-04 | Builder visualization gate | `BuildSlice`, `ModuleContract`, `FirstTestGate` |
| PROP-05 | Appendix reader-utility gate | `AppendixItem`, `AppendixKeepDropGate` |
| PROP-06 | Same-artifact repair gate | `ArtifactPointer`, `RepairObligation`, `RenderedMarkerCheck` |
| PROP-07 | Canonical v0 patch map | `ProposalVersion`, `V0PatchMap`, `AntiRegressionGate` |

## Proposal Consequence

The proposal-writing lane should appear as the second founding failure laboratory:

- The product is not a better prose prompt.
- Reader confusion, suspicion, boredom, and fatigue are operational signals.
- Reviews must repair the artifact the reader will actually read.
- Buildability must be visible enough that a technically trained reviewer can imagine the first
  implementation slice.
- Evidence drawers must reward curiosity, not punish it.
- The Russian-doll structure protects both reader pull and substance.

## Non-Claims

This phase does not claim final proposal readiness, proposal acceptance, funding readiness, product
capability, benchmark win, external-review success, or CS55 proposal rewrite completion.
