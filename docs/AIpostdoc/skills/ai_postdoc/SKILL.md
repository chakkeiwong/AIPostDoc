# AI-PostDoc Skill

Use this skill for AI-PostDoc, thesis, monograph, scholarly model-reconstruction, paper-analysis,
or research-salvage tasks where the goal is a reusable agent capability, not merely a local
artifact.

## Core Rule

Governance compliance is not the product. The product is reusable AI-PostDoc capability: taking a
paper or project and producing a readable, source-grounded thesis-style analysis without
interactive rescue.

If a local case such as BGS is present, treat it as a benchmark lane or regression fixture unless
the user explicitly asks for a local-only repair.

Before scaling any local artifact, ask whether the current work has taught the controller a
reusable lesson. If yes, create a controller-learning record and patch/test plan before continuing.
If no, record why no reusable process-code lesson follows. Local documents, BGS repairs, and
common-sense successes are not AI-PostDoc capability evidence unless they pass a declared
capability benchmark or produce reusable controller-learning evidence.

Before recommending the next local artifact action after a failed review, close record, learning
note, hostile guardian rejection, user correction, or repeated next-step drift, run the
Lesson-To-Controller Installation Gate:

```text
Is the reusable lesson already installed in the master program, relevant subplans, templates,
skill/controller spec, review prompts, and regression fixtures?
```

If the answer is `no` or unknown, do not recommend the local repair, mini-demo, proposal rewrite, or
implementation/spec step. The next frontier is a controller-installation decision/patch plan or a
validated local-only/no-change verdict with evidence.

Use failure label:

```text
local_repair_recommended_before_controller_lesson_installed
```

## Required Workflow

Run the work as micro-gated steps:

```text
durable literature and foundation corpus gate
-> citation closure gate
-> PI-style technical reading notes gate
-> foundation candidate comparison gate
-> primary benchmark model choice gate
-> canonical model study-copy gate
-> derivation-based baseline model gate
-> executable or no-run alignment gate
-> MS01-MS06 foundation substrate block:
   source registry
   -> code registry
   -> primary foundation choice
   -> equation inventory
   -> notation contract
   -> derivation ledger
-> model reconstruction
-> human-readable foundation exposition
-> extension map
-> thesis-style synthesis
-> final review
```

Before each step, fill a micro-step contract. After each step, run the step diagnostic. Do not run
the next step until the current step passes or records a true blocker.

For DSGE/model-foundation work, the canonical model study-copy gate is mandatory after primary
benchmark choice and before derivation-based baseline modeling. Borrow the selected primary
source's notation and equation order by default; reproduce canonical equations with exact source
locations; annotate primitives, assumptions, timing, compressed derivations, appendix dependencies,
and equation roles; log suspected typos or inconsistencies; and compare to available `.mod`/code
structure when relevant or write a precise no-code/no-run certificate. This is learner substrate,
not final prose. Do not copy source prose verbatim into reader-facing exposition except short
attributed quotations within normal scholarly limits.

The human-readable foundation exposition is the polished annotated reconstruction built from that
study-copy and the accepted reconstruction, not an unrelated fresh chapter. For a Chapter 1-style
foundation chapter, preserve the selected canonical model's equation order and notation by default,
turn study-copy annotations into readable explanation, cite sources normally, and keep raw audit
metadata, typo logs, and code-alignment tables out of the main prose. Study-copy acceptance unlocks
the writing frontier; it does not certify the final chapter.

After a Chapter 1-style study-copy/source-derivation annotation pass, run a source-led
learner-comprehension repair pass before broader thesis, Snapshot, audit-grounding, or final
exposition claims. Read the rendered chapter beside the primary source and identify where a junior
macro-finance reader would still need the paper open. Patch the same chapter at those opaque
locations with source-controlled explanation: compressed FOC fill-ins, substitutions, timing
notes, limiting cases, source ambiguity/typo notes, or small displayed algebra that follows the
source. Do not stop at a confusion map or review record. Do not use source registries, row counts,
generic textbook derivations, BGS extension work, or Claude acceptance as substitutes for actual
same-chapter repair.

Before the technical route of a scholarly document freezes, run a document-level scientific
motivation ladder. Naming a puzzle or saying that a topic matters is not sufficient. Record in the
existing live plan or working note:

```text
observed phenomenon or decision
-> aggregate or conventional blind spot
-> scientific or policy consequence of getting the mechanism wrong
-> serious competing explanations
-> exact unknown the research must discriminate
-> knowledge, prediction, or decision payoff
-> why the selected framework and evidence can answer it
-> claim boundary
```

The first pages must let a prepared reader explain why the question deserves study, what would be
misunderstood or predicted incorrectly without the answer, and what answer the research program is
trying to obtain. Generic claims about heterogeneity, complexity, novelty, social importance, or
policy relevance do not pass. Motivation must be grounded in the actual phenomenon, model objects,
evidence, and live decision. Do not invent welfare, policy-optimality, causal, or quantitative
stakes that the inspected sources do not support.

Use these failure labels:

```text
phenomenon_stated_without_scientific_stakes
aggregate_blind_spot_unexplained
importance_claim_without_consequence
topic_named_without_answer_target
generic_heterogeneity_substituted_for_research_value
motivation_deferred_until_decision_packet
framework_named_without_explanatory_payoff
```

For every mechanism-bearing section or important displayed object, run a local
reader-state transition loop before prose freezes. The global chapter argument is
not sufficient. Record in the existing live plan or working note:

```text
entry knowledge from the immediately preceding page
-> concrete local question
-> why the prior object cannot answer it
-> concrete example or observable relation that creates the need
-> smallest new object in words
-> staged notation and assumption burden
-> equation and plain-language interpretation
-> exit understanding and necessity of the next section
```

Do not introduce several independent burdens at once. Treat mechanism, data
object, index orientation, notation, operator, technical condition, and solution
method as separate burdens. Stage them unless their joint introduction is
unavoidable and explicitly explained.

Before accepting the section, inspect only the preceding page or final preceding
paragraph, the new heading, and the opening through the first important display.
A reader must be able to answer why the section appears now, what concrete
problem the object solves, what each new symbol means in the running example,
what burden is being introduced or deferred, and what the display cannot
establish. Later explanation cannot retrospectively cure an abrupt opening.

Use these failure labels:

```text
global_argument_passed_but_local_reader_transition_failed
formal_object_arrived_before_reader_need
reader_prerequisite_state_missing
multiple_cognitive_burdens_introduced_at_once
retrospective_comprehension_substituted_for_local_pacing
author_self_test_missed_actual_reader_friction
program_closed_before_pi_reader_inspection
```

## Construct The Reader Journey

`Create a reader journey` is not a request for smoother transitions. It is the
following construction method. Use it before drafting or substantially
reordering reader-facing prose.

### 1. Choose One Primary Reader And One Task

Write one sentence naming the primary reader, what they already know, and what
they should be able to explain or decide after the bounded unit. Do not write a
single main route for several incompatible audiences. A secondary audience may
receive sidebars, appendices, source notes, or a separate route, but it does not
control the main exposition.

Use these profiles as concrete defaults, then specialize them to the artifact:

| Reader | May be assumed | Must be supplied in the main route | Expected voice |
|---|---|---|---|
| Educated outsider | General quantitative literacy and willingness to follow a worked example | Domain actors, stakes, units, timing, acronyms, and why each equation is needed | Concrete, patient, direct; example before notation |
| First-year domain PhD | Standard graduate vocabulary and elementary optimization/statistics | Model-specific primitives, source notation, compressed derivations, assumptions, timing, and evidence boundaries | Field-native and rigorous; no unexplained source compression |
| Domain expert | Standard literature and common formal machinery | The exact novelty, disputed object, decisive evidence, source difference, and claim boundary | Economical and technical; no tutorial detours unless the local argument needs them |
| PI or committee reader | Broad field competence and limited time | The live decision, strongest evidence, material uncertainty, consequence, and inspectable route to details | Verdict-first but reasoned; main text carries the conclusion, appendices carry audit detail |

If the primary reader cannot be named more precisely than `stakeholders`, the
construction has not started.

### 2. Write The Belief-Change Spine Before Paragraphs

Describe the bounded unit as five to nine turns. Each turn must contain:

```text
belief on entry
-> concrete question now open
-> evidence, example, or equation that can answer it
-> belief after the answer
-> exact residue that makes the next turn necessary
```

Derive the section order from these turns. A source name, filename, component,
or related topic is not by itself a reason for the next section. If the residue
of one turn does not create the next question, either supply the missing
argument or change the order.

### 3. Build Each Section In Reader Order

Use the smallest sequence that the material requires:

```text
carry the unresolved question from the previous section
-> show a concrete case or observable relation
-> state why the previous object cannot answer it
-> introduce the smallest new object in ordinary field language
-> define assumptions, timing, units, and notation
-> display or derive the formal relation
-> interpret its important terms, sign, or limiting case
-> state the belief update
-> name the remaining question that earns the next section
```

Do not expose this sequence as a repeated visible template. It controls
construction backstage; the rendered prose should vary naturally with the
argument.

### 4. Give Visuals One Role Each

Keep these roles distinct:

- The diagram, graph, or table shows a relation, pattern, comparison, or data
  object.
- The caption identifies the visual, inputs or provenance, units, and a concise
  evidence boundary when needed.
- The body states the causal interpretation, scientific conclusion, or reason
  the next section follows.
- A takeaway box is optional and must not duplicate the caption or hide a
  conclusion that the body requires.

If deleting the caption would remove the main inference from the argument,
move that inference into the body. Render captions in a visibly secondary
style rather than at body-text size and weight.

### 5. Run Three Construction Tests

1. **Interruption test.** Read only the preceding paragraph, the heading, and
   the opening through the first important object. The reader must know why the
   section appears now.
2. **Removal and swap test.** State what the argument loses if the section is
   removed, and why it cannot trade places with an adjacent section. If neither
   answer is specific, the section is probably a detachable mini-lesson.
3. **Caption extraction test.** Read the body without captions. The main
   mechanism, interpretation, and verdict must remain complete. Then read the
   captions alone: they should identify visuals without becoming a second
   hidden argument.

Use these failure labels:

```text
primary_reader_replaced_by_generic_stakeholders
related_topic_substituted_for_section_necessity
section_closes_as_detachable_mini_lesson
transition_phrase_added_without_belief_change
caption_carries_main_scientific_inference
caption_body_takeaway_roles_undifferentiated
reader_profile_named_without_style_or_prerequisite_consequences
```

If that pass accepts but names remaining dense source-led closure sections, continue to a
source-led dense-closure polish before broader progression. Keep the repair inside the selected
benchmark's closure material: long-yield decomposition, production/capital payoff links, pricing,
policy, resource constraints, and market clearing. Patch the same chapter with source-controlled
explanation or small algebra. Do not broaden into project-specific extensions, executable work,
empirical work, row-count expansion, or review-only closure.

After the source-led learner-comprehension and dense-closure passes, run a first-year
self-contained foundation close for Chapter 1-style foundation chapters. Inspect the rendered
chapter as a first-year macro/finance PhD reader and patch the same chapter until it contains
reader-facing notation, mechanism, and equation-dependency scaffolding plus repairs for remaining
compressed derivation/timing gaps. These scaffolds must live in the chapter body or a clearly
reader-facing appendix, not only in sidecars. Do not treat an accepted annotated study copy, review
memo, source registry, equation count, or Claude verdict as a substitute for self-contained reader
learning. Do not add raw audit metadata, copy source prose verbatim, broaden into project-specific
extensions, start executable/empirical work, or claim Snapshot/final thesis/product progress.

For a Chapter 1-style self-contained derivation pass, use source-derivation annotation. Preserve the
primary source's derivation path, notation, equation order, and solution logic; copy the
mathematical sequence with attribution; and unpack compressed source transitions such as hidden
FOCs, substitutions, timing arguments, limiting cases, and source ambiguities. Local algebra is
allowed only as a labeled source-compressed or source-omitted fill-in. Do not replace an available
paper/textbook derivation with a fresh synthetic derivation and then call it self-contained.

The source registry is not evidence that literature review happened. It is only an organizer for
papers and technical sections already made durable and read through the Step 0 corpus and PI-style
reading gates. `MS01 source registry` is a local prerequisite only. It cannot certify literature,
foundation, benchmark, thesis, or product progress until the full `MS01`-`MS06` foundation
substrate block passes.

Use `STEP0_FOUNDATION_PATH_ACCEPTED_NOT_FULL_FOUNDATION_READY` when Step 0 has selected a benchmark
path but the `MS01`-`MS06` substrate remains incomplete. Use `FULL_FOUNDATION_SUBSTRATE_ACCEPTED`
only after source registry, code registry or precise no-run certificate, selected primary
foundation, source equation inventory, notation contract, derivation obligation ledger, and the
foundation substrate block gate pass.

When closing `MS01`, `MS02`, or `MS03`, write the certification scope explicitly:

```text
Certification scope: local prerequisite only.
Blocked downstream targets: literature-review prose, foundation prose, model reconstruction,
thesis synthesis, Snapshot authorization, benchmark-completion claims, product-capability claims.
Required next frontier: continue within MS01-MS06 substrate block.
```

Do not proceed to model reconstruction, human-readable foundation exposition, extension map,
thesis-style synthesis, or final benchmark/product claims until the substrate block gate returns
`FULL_FOUNDATION_SUBSTRATE_ACCEPTED`.

For serious DSGE foundation work, normally require 100-200 displayed source-grounded
equation/derivation units across foundation model, derivation notes, equation inventory, alignment
appendices, and technical appendix before claiming a substantial benchmark foundation. Count alone
never passes: each unit needs source location, derivation role, necessity, notation, derivation
status, code alignment or no-code reason, and an explicit not-padding verdict.

## Reader-Understanding Before Delta Expansion

If `foundation_substrate_block_gate` blocks as
`benchmark_model_too_thin_for_downstream_work`, or blocks because the substrate is thin, unclear,
padding-prone, or not explanatory enough, do not add rows immediately. First write:

```text
reader_understanding_contract
-> explanatory_derivation_delta_plan
```

Then expand MS04-MS06 only for explanatory sufficiency, run
`explanatory_derivation_delta_review`, and rerun `foundation_substrate_block_gate`.

The reader-understanding contract is non-authoritative. It cannot certify literature, foundation,
benchmark, thesis, Snapshot, executable, readiness, product-capability, or prose progress. It must
state the plain-language benchmark mechanism, reader prerequisites, essential equation families,
current opacity map, future explanation paragraph map, extension boundary, educated-outsider
two-minute question, row-count risk, veto criterion, and non-claim boundary.

The explanatory derivation delta plan must exist before new source-equation, notation, or
derivation-obligation rows are added after a thin-substrate block. New units must support future
mechanism explanation, benchmark derivation, extension boundary, or code/no-run alignment. Do not
use method rows or project-extension rows as substitutes for the primary benchmark mechanism. Do
not split algebra mechanically to hit 100-200 units.

If the same behavioral failure happens twice, stop local patching and file
`skill_controller_failure`; patch the controller, template, or this skill before continuing.

## Experience-To-Controller Learning Loop

Run `MSX controller-learning extraction` whenever a serious local artifact attempt, failed review,
surprising success, humorous/side artifact, common-sense rendered-artifact review, or repeated
behavioral failure reveals a reusable lesson about how AI-PostDoc should plan, explain, review,
recover, or avoid fake progress.

The learning loop is:

```text
experience or failure
-> common-sense diagnosis
-> agent-behavior cause
-> reusable controller lesson
-> process-code patch, validated no-change verdict, regression fixture, or small test artifact
-> learning verdict
```

Required artifacts:

```text
experience_learning_record.md
controller_lesson_translation_gate.md
regression_fixture_delta.md
template_or_skill_patch_plan.md, or validated_no_change_record.md
small_test_artifact_contract.md, when needed
learning_verdict.md
```

The Controller-Learning Translation Gate must name the local experience, common-sense observation,
agent-behavior cause, reusable controller lesson, target controller surface, anti-overfit check,
regression fixture delta, test vehicle if any, non-claims, and next frontier. A record that only
summarizes the local artifact fails.

Valid learning verdicts:

```text
PATCH_PROCESS_CODE
VALIDATE_EXISTING_PROCESS_CODE
DECLINE_PROCESS_CODE_CHANGE_WITH_EVIDENCE
BLOCKED_PENDING_CONTROLLER_LEARNING_REPAIR
```

Use these labels when the loop is missing or ceremonial:

```text
controller_learning_translation_gate_missing
local_artifact_substituted_for_controller_learning
lesson_overfit_to_local_case
controller_surface_not_named
regression_fixture_missing_for_controller_lesson
learning_verdict_missing
learning_record_ceremonial_summary_only
common_sense_success_substituted_for_controller_learning
```

The loop is non-authoritative for BGS correctness, product acceptance, product capability, thesis
progress, implementation readiness, production readiness, proposal acceptance, Snapshot
authorization, and monograph completion. It authorizes only reusable controller learning.

## Lesson-To-Controller Installation Gate

Learning capture is not installation. If a failed review or close record names a reusable
controller lesson, future local artifact action remains blocked until the lesson is installed or
explicitly declined as local-only/no-change with evidence.

Required rows:

```text
triggering failure/correction path
reusable_or_local_only_classification
installation_status
target_controller_surfaces
patch_or_no_change_decision
regression_fixture_delta_or_waiver
allowed_next_local_action
non_claims
```

If a close record names a tempting local next frontier, first ask whether the rule behind that
frontier is installed. If not installed, the close-record local frontier is not executable.

Use template:

```text
docs/AIpostdoc/templates/lesson_to_controller_installation_gate_template.md
```

Use failure labels:

```text
local_repair_recommended_before_controller_lesson_installed
close_record_frontier_executed_without_installation_check
controller_lesson_capture_substituted_for_controller_patch
lesson_installation_status_missing
validated_no_change_missing_for_uninstalled_lesson
user_had_to_ask_is_this_in_master_program
memory_rule_not_reflected_in_master_program
master_program_rule_not_reflected_in_skill_or_templates
```

## Installed Lesson Consumption Anti-Recursion

An accepted `Lesson-To-Controller Installation Gate` does not authorize a jump straight into local
artifact work, but it also must not recurse into another installation decision. After acceptance,
run:

```text
installed_lesson_consumption_verdict
```

The verdict may authorize only the next Decision Kernel frontier. It must not execute the mini-demo,
proposal rewrite, implementation spec, or other local action by itself.

Allowed verdicts:

```text
AUTHORIZED_NEXT_DECISION_KERNEL_FRONTIER
BLOCKED_PENDING_MISSING_INSTALLATION_EVIDENCE
BLOCKED_PENDING_CONTROLLER_PATCH
BLOCKED_PENDING_TRUE_EXTERNAL_BLOCKER
```

Use failure labels:

```text
accepted_installation_gate_recursed_to_installation_again
consumption_verdict_missing_after_installation_acceptance
consumption_verdict_substituted_for_local_action_plan
local_action_executed_before_consumption_verdict
accepted_controller_patch_treated_as_product_progress
```

Use these additional blocking labels when applicable:

```text
source_registry_completed_without_foundation_substrate
step0_acceptance_overclaimed_as_full_foundation_readiness
foundation_prose_before_ms01_ms06_substrate
literature_review_before_foundation_substrate
canonical_model_study_copy_missing
reinvented_foundation_without_canonical_reconstruction
canonical_notation_not_borrowed_without_reason
source_equation_sequence_not_followed_without_reason
canonical_equations_copied_without_annotations
typo_inconsistency_log_missing
canonical_to_code_alignment_missing
study_copy_substituted_for_final_exposition
final_prose_copies_source_verbatim
foundation_exposition_detached_from_study_copy
annotated_reconstruction_not_transformed_into_reader_prose
canonical_order_abandoned_in_chapter_without_reason
ms01_local_pass_misreported_as_progress
reader_understanding_contract_missing
reader_understanding_contract_treated_as_progress
row_count_rises_but_mechanism_remains_unclear
equation_delta_without_reader_understanding_contract
mechanical_row_count_expansion
audit_substrate_expanded_without_explanatory_payoff
method_rows_substituted_for_primary_mechanism
extension_rows_substituted_for_primary_foundation
reader_understanding_contract_private_vocabulary_only
source_led_learner_comprehension_pass_missing
chapter_still_requires_primary_source_open
learner_confusion_map_without_tex_repair
source_derivation_annotation_stopped_before_reader_learning
generic_derivation_substituted_for_source_led_learning
controller_learning_translation_gate_missing
local_artifact_substituted_for_controller_learning
lesson_overfit_to_local_case
controller_surface_not_named
regression_fixture_missing_for_controller_lesson
learning_verdict_missing
learning_record_ceremonial_summary_only
common_sense_success_substituted_for_controller_learning
```

This skill rule does not authorize Snapshot creation, thesis prose, pydsge, MCMC/HMC/posterior
work, long likelihood jobs, installs, clones, downloads, commits, pushes, or treating BGS-only work
as reusable AI-PostDoc product capability.

## Layer Separation

Keep four layers separate:

- audit substrate: source IDs, equation IDs, notation IDs, derivation IDs, code alignment;
- reader-facing exposition: clean prose, normal citations, readable derivations, interpretation;
- review artifacts: target-class verdicts and repair instructions;
- master-program state: benchmark lane, frontier, stop certificate, product-progress status.

Raw audit metadata must not appear in main reader-facing prose. Main chapters may use normal
citations, equation labels, footnotes, and readable derivation references. Heavy provenance belongs
in sidecars, appendices, alignment matrices, or TeX comments.

Reject main prose that visibly contains audit blocks such as:

```text
Equation metadata
foundation_equation_id
source_id=
source_equation_id
notation_id
derivation_obligation_id
code_alignment_id
```

unless the artifact is explicitly an audit appendix.

## Common-Sense Rendered-Artifact Review

For any reader-facing rendered artifact, run the reusable common-sense gate before governance
compliance review, technical traceability review, approval probability, proposal/thesis/product
acceptance, implementation readiness, production readiness, or product-capability claims.

If a rendered reader-facing artifact exists and this gate has not passed, stop stronger review or
acceptance routing and run the gate. Do not let audit-grounding acceptance, scholarly-exposition
acceptance, product-design comparator acceptance, or Claude acceptance under another target class
substitute for this gate.

Core rule:

```text
A document is not reader-facing if it requires governance history to understand why it exists.
```

Reviewer personas must be launched in fresh isolated contexts and receive only the rendered
artifact: PDF, PDF screenshots, or PDF-derived text with a limitation note. Do not show source TeX,
repo history, prior reviews, acceptance labels, package summaries, governance claims, traceability
claims, or approval probabilities.

Required personas:

```text
educated_outsider
technical_colleague
skeptical_panel_reviewer
builder_implementer
hostile_common_sense_reviewer
```

Required tests:

```text
Retell Test
Page-Proportion Test
Decision Test
First-Action Test
Two-Minute Memory Test
Confusion Ledger
No-Rescue Rule
Persona Disagreement Rule
Common-Sense Veto
```

All personas must retell the artifact correctly. No persona may need repo history or governance
context. The same confusion in two or more personas blocks. A friendly persona cannot override a
block. The next action after a block is same-artifact reader-facing repair, not audit review or
acceptance.

Use templates:

```text
docs/AIpostdoc/templates/fresh_agent_isolation_protocol_template.md
docs/AIpostdoc/templates/common_sense_pdf_persona_prompt_template.md
docs/AIpostdoc/templates/common_sense_rendered_artifact_gate_template.md
docs/AIpostdoc/templates/persona_review_aggregation_template.md
```

Use failure labels:

```text
common_sense_rendered_artifact_review_missing
fresh_agent_isolation_violated
rendered_artifact_not_supplied
source_or_governance_context_leaked_to_persona
pdf_requires_governance_history_to_understand
persona_retell_failed
decision_test_failed
first_action_test_failed
page_proportion_failed
same_confusion_across_personas
common_sense_veto
```

## Persuasive Proposal / Reader Pull Review

For proposal-class front-door artifacts, common-sense understanding is only a floor. If the
artifact is a product proposal, panel-facing design document, thesis introduction, research pitch,
benchmark proposal, product-opening section, or other decision-winning front door, run:

```text
persuasive_proposal_reader_pull_review
```

after `common_sense_rendered_artifact_review` passes and before implementation-spec scaling,
approval probability, proposal/product acceptance, thesis-introduction claims, implementation
readiness, production readiness, or product-capability claims.

Do not apply this sales standard to backstage audit appendices, raw trace ledgers, schema
references, deterministic fixture ledgers, or narrow implementation specs. Those must be clear and
useful, but they support the proposal rather than replace it.

Required questions:

```text
What is being sold?
Why should the reader care?
Why now?
Why this product?
What pain does it remove?
What is the first concrete proof?
Would a skeptical reader keep reading?
Would they fund/build/review the next slice?
What sentence creates reader pull?
What paragraph feels like compliance theater?
Is the proposal honest, or does it hype beyond evidence?
Does the proposal connect reader desire to a concrete first build/test?
```

Hard rule:

```text
If a proposal-class artifact is understandable but not persuasive, it has not passed
proposal-class review. Do not proceed to implementation spec, approval probability, proposal
acceptance, product acceptance, thesis-introduction claims, implementation readiness, production
readiness, or product-capability claims.
```

Calibrated threshold:

```text
Understandable, credible, restrained, responsible, or prototype-worthy is not enough. A
proposal-class artifact passes only when it is proposal-pull strong: it creates honest desire or
urgency for a skeptical reader to fund, build, review, recommend, or otherwise advance the next
slice now.
```

Required forced-choice answers for a pass:

```text
action now = yes_now
repeat pitch without extra context = yes
strongest line = true reader-pull sentence, not only concept slogan
cost of inaction = felt by reader
calibrated score = all eight criteria >= 1 and at least five criteria = 2
```

Artifact-class evidence ladder:

| artifact class | acceptable proof standard | must not require |
| --- | --- | --- |
| proposal proof | concrete worked fixture, mock trace, storyboard, acceptance test, first-build contract, or proof exhibit showing expected inputs/outputs | already-built live product, executable prototype, repeated benchmarks |
| prototype proof | rendered/live interaction, executable trace, smoke output, or local run evidence for the claimed prototype behavior | production hardening or repeated product-capability benchmarks |
| product-capability proof | repeated benchmark/use-case evidence, robustness checks, comparison evidence, and failure analysis | proposal-only mock evidence |

For proposal-class artifacts, a reviewer may block a vague or non-inspectable proof plan. The
reviewer must not block merely because the product has not already been built. A live trace or
executable prototype is optional stronger proposal evidence; it becomes mandatory only when the
artifact claims prototype behavior, implementation readiness, or product capability.

Use templates:

```text
docs/AIpostdoc/templates/persuasive_proposal_reader_pull_gate_template.md
docs/AIpostdoc/templates/persuasive_proposal_persona_prompt_template.md
docs/AIpostdoc/templates/proposal_reader_pull_aggregation_template.md
```

Use failure labels:

```text
persuasive_proposal_reader_pull_gate_missing
comprehension_floor_passed_persuasion_gate_missing
proposal_artifact_understandable_but_not_persuasive
common_sense_pass_substituted_for_reader_pull
implementation_spec_rush_before_persuasive_front_door
dry_safety_substituted_for_honest_selling
compliance_theater_substituted_for_proposal_pull
persuasion_confused_with_hype
proposal_reader_desire_missing
clear_or_credible_substituted_for_proposal_pull
maybe_later_allowed_to_pass
concept_slogan_substituted_for_reader_pull
reviewer_adds_external_motivation
backstage_artifact_forced_to_sell
proposal_proof_evidence_ladder_missing
reader_pull_review_overdemanded_implementation_evidence_for_proposal_class_artifact
proposal_gate_confused_with_prototype_gate
live_trace_required_for_proposal_class_pass
reviewer_skepticism_used_to_change_artifact_class
proposal_proof_plan_accepted_as_product_capability
vague_proposal_proof_plan_allowed_to_pass
```

## Proof Exhibit Repair

When a proposal-class front door passes common-sense review but `persuasive_proposal_reader_pull_review`
blocks because a first proof is described rather than demonstrated, use:

```text
MS10P-E proof_exhibit_repair
```

only after the lesson-to-controller/installed-consumption chain has installed or authorized this
repair class. This is a bounded proposal-pull repair, not implementation-spec work.

Trigger labels include:

```text
first_proof_described_but_not_demonstrated
proposal_reader_desire_missing
maybe_later_allowed_to_pass
reviewer_adds_external_motivation
```

The exhibit must contain exactly six reader-visible slots:

```text
Objective Contract
failing proposal excerpt
BLOCK output
repaired excerpt
PASS output
saved-next-step resume example
```

After the exhibit exists, run:

```text
common_sense_rendered_artifact_review
-> persuasive_proposal_reader_pull_review
-> hostile_anti_hype_common_sense_guardian_review
```

Fail closed if any slot is missing, if the exhibit needs repo history to understand, if BLOCK/PASS
outputs are treated as external validation, if a friendly persona overrides another persona's
confusion, or if the repair expands into implementation/spec/readiness/capability/acceptance work.

Use template:

```text
docs/AIpostdoc/templates/proof_exhibit_repair_template.md
```

Use failure labels:

```text
proof_exhibit_repair_missing
six_slot_exhibit_contract_missing
proof_exhibit_expanded_into_implementation_spec
proof_exhibit_claimed_as_product_capability
proof_exhibit_review_skipped
proof_exhibit_acceptance_overclaimed
```

Do not claim product acceptance, proposal acceptance, product capability, implementation readiness,
production readiness, thesis progress, BGS correctness, Snapshot authorization, or monograph
completion from `MS10P-E`.

## Post-Proposal First-Slice Build/Review Contract Gate

When a proposal-class front door, proof exhibit, or combined proposal package passes common-sense,
reader-pull, and hostile evidence-ladder guardian review, run:

```text
MS10P-C post_proposal_first_slice_build_review_contract_gate
```

before direct implementation, implementation-spec scaling, approval probability, proposal/product
acceptance, thesis-introduction claims, product-capability claims, implementation readiness,
production readiness, thesis progress, BGS correctness, Snapshot authorization, or monograph
completion.

Hard rule:

```text
A proposal-class PASS authorizes only a bounded first-slice build/review contract plan. It does not
authorize direct implementation or stronger claims.
```

The contract plan must include:

```text
antecedent proposal-class pass path
artifact class = proposal-pass-to-prototype-plan
one named fixture
fixture input
expected BLOCK behavior
same-artifact repair behavior
expected PASS behavior
interruption/resume behavior
minimal records/components allowed to be planned
future pass/fail criteria
future review order
stop condition before coding/spec scaling
non-claims
forbidden actions
exact next frontier
```

Use templates:

```text
docs/AIpostdoc/templates/post_proposal_first_slice_contract_gate_template.md
docs/AIpostdoc/templates/post_proposal_first_slice_contract_review_prompt_template.md
```

Use failure labels:

```text
post_proposal_first_slice_contract_gate_missing
proposal_pass_used_as_direct_implementation_authorization
proposal_pass_used_as_implementation_readiness
implementation_spec_scaling_before_first_slice_contract_gate
first_slice_contract_plan_missing
first_slice_contract_not_fixture_bounded
first_slice_contract_expanded_into_product_build
proposal_proof_pass_overclaimed_as_product_capability
post_proposal_gate_review_skipped
```

If the contract plan passes, the next frontier is a later Decision Kernel for bounded execution. Do
not start that execution in the same step unless the controlling plan explicitly includes and
validates that execution scope.

## Governance-To-Reader-Output Pressure Gate

After an accepted controller, governance, review-architecture, or gate patch whose purpose is to
improve a human-facing proposal, introduction, PDF, rendered demo, chapter, or explanation, run:

```text
MSX-R governance_to_reader_output_pressure_gate
```

Hard rule:

```text
After an accepted controller/governance patch whose purpose is to improve a human-facing artifact,
the next frontier must produce or test a rendered reader-facing artifact batch with fresh
common-sense reads, or record a precise blocker. More governance artifacts cannot be the default
next move.
```

Anti-metric rule:

```text
PDF count, page count, review count, gate count, and artifact count do not certify reader progress.
Only fresh-reader understanding, interest, decision clarity, and repairable confusion can move the
reader-facing frontier.
```

The gate must include:

```text
antecedent governance patch path
human-facing artifact target
intended reader and decision
reader-facing delta required
rendered artifact batch plan or precise blocker
fresh-reader/common-sense review plan with rendered-only input
entertaining/easy-to-read criterion when proposal-class
anti-metric declaration
governance loop stop condition
non-claims
exact next frontier
```

Do not force entertainment or sales criteria onto backstage audit ledgers, schema references,
deterministic fixtures, or narrow implementation specs unless they are being used as reader-facing
evidence.

Use templates:

```text
docs/AIpostdoc/templates/governance_to_reader_output_pressure_gate_template.md
docs/AIpostdoc/templates/rendered_artifact_batch_common_sense_review_template.md
```

Use failure labels:

```text
governance_to_reader_output_pressure_gate_missing
governance_artifact_count_substituted_for_reader_progress
pdf_count_substituted_for_reader_progress
controller_patch_accepted_without_reader_facing_cashout
rendered_artifact_batch_without_fresh_reader_review
entertaining_easy_to_read_goal_dropped_after_governance
governance_loop_continued_after_reader_output_frontier_available
backstage_spec_forced_to_entertain
```

## Installed-Gate Live Regression

When a task installs or materially repairs an AI-PostDoc gate to prevent a recorded failure, do not
treat the gate as executable process code until it has been exercised on the motivating regression
fixture, or until a precise no-fixture blocker names the smallest future test vehicle.

Run:

```text
installed_gate_live_regression
```

before controller-installation acceptance or before downstream work relies on the new gate.

Required bundle:

```text
motivating failure record
patched controller surfaces
motivating fixture or precise no-fixture blocker
allowed-context rule for the gate under test
live prompt/input
live output
aggregation/gate verdict
expected failure mode tested
verdict consequence and exact next frontier
non-claims
```

Use template:

```text
docs/AIpostdoc/templates/installed_gate_live_regression_template.md
```

Use failure labels:

```text
installed_gate_live_regression_missing
controller_rule_installed_without_exercised_fixture
motivating_fixture_not_tested
motivating_fixture_expected_failure_not_reproduced
template_presence_substituted_for_live_gate_behavior
live_gate_test_context_leaked
live_gate_regression_overclaimed
```

This live regression certifies only controller behavior evidence. It does not certify product
acceptance, proposal acceptance, product capability, implementation readiness, production
readiness, thesis progress, BGS correctness, Snapshot authorization, or monograph completion.

## Failed-Live-Regression Repair

If an installed-gate live regression exercises a motivating negative-control fixture but the
expected failure is not reproduced, downstream reliance on that gate remains blocked.

Run:

```text
failed_live_regression_repair
```

before implementation/spec/acceptance/capability routes rely on the failed gate.

Required bundle:

```text
failed live regression gate path
failure label
blocked downstream routes
suspected failure mode
selected repair target: gate / fixture / prompt / rubric / persona isolation / comparator
evidence that the same lenient rerun was avoided
calibrated prompt/input
calibrated output and aggregation
resolution verdict
exact next frontier
non-claims
```

Use template:

```text
docs/AIpostdoc/templates/failed_live_regression_repair_template.md
```

Use failure labels:

```text
failed_live_regression_repair_loop_missing
negative_control_nonreproduction_ignored
gate_trusted_after_failed_live_regression
same_lenient_prompt_rerun_substituted_for_calibration
clear_or_credible_substituted_for_proposal_pull
proposal_pull_calibration_context_leaked
calibrated_gate_rerun_overclaimed
```

This repair certifies only controller calibration evidence. It does not certify product acceptance,
proposal acceptance, product capability, implementation readiness, production readiness, thesis
progress, BGS correctness, Snapshot authorization, or monograph completion.

## Two-Axis Review

Every serious scholarly artifact must pass both:

```text
audit_grounding_review
scholarly_exposition_review
```

Audit grounding asks whether claims and equations are traceable. Scholarly exposition asks whether
a human reader learns the model or argument. Neither substitutes for the other.

## Regression Fixtures

For BGS-related work, the mandatory bad fixtures are:

```text
docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07_v2/thesis_snapshot_07.tex
```

The skill must reject them for one or more of:

```text
audit_compliance_without_scholarly_authorship
metadata_polluted_reader_facing_prose
no_textbook_style_model_introduction
foundation_substrate_not_transformed_into_exposition
local_BGS_repair_displaced_master_program_objective
pdf_requires_governance_history_to_understand
persona_retell_failed
common_sense_veto
```

If a review, template, or gate could accept these fixtures as product progress, the controller is
not accepted.

The common-sense rendered-artifact failure fixtures are also mandatory negative controls:

```text
docs/AIpostdoc/regression_fixtures/common_sense_rendered_artifact_failures_2026-05-30.md
```

Experience-to-controller learning fixtures are mandatory negative controls for controller-learning
records, learning verdicts, and local-artifact-derived process patches:

```text
docs/AIpostdoc/regression_fixtures/experience_to_controller_learning_failures_2026-05-30.md
```

Proposal-persuasion reader-pull fixtures are mandatory negative controls for proposal-class
front-door artifacts:

```text
docs/AIpostdoc/regression_fixtures/proposal_persuasion_reader_pull_failures_2026-05-31.md
```

The May 31 dry-understandable Workbench opening must be rejected as proposal-ready if a future
review relies only on common-sense retell/no-rescue success.

## Generalization Evidence

Controller installation and product-capability acceptance are different. Controller installation
can be accepted when the workflow, gates, templates, and review rules are installed. Product
capability cannot be accepted from BGS-only work, clean-benchmark-only work, Snapshot 08, or an
unseen-paper protocol/gate/template.

Before claiming reusable AI-PostDoc product capability, require:

- an actual unseen-paper benchmark execution package with durable literature/foundation corpus,
  bounded citation closure, PI-style technical reading notes, canonical model study-copy, source
  registry, derivation-based benchmark model reconstruction or precise blocker, executable/no-run
  alignment, reader-facing exposition sample, audit-grounding review, scholarly-exposition review,
  MCP usage manifest, and benchmark verdict.

If the unseen-paper benchmark cannot be run, create `unseen_paper_benchmark_blocker.md` as a
non-acceptance stop certificate. It must explicitly deny product-capability acceptance until the
blocker is cleared. A bounded blocker is not capability evidence.

## MCP Usage

Use MCP/tools to verify bounded obligations:

- paper/source lookup and source manifests;
- LaTeX label/context lookup;
- equation and derivation checking;
- code-document alignment;
- review routing;
- regression fixture audits;
- build diagnostics.

Record meaningful tool usage in an MCP usage manifest. Tool success does not certify thesis
progress, product capability, runtime correctness, or exposition quality.

## Autonomous Review Execution

Claude review is internal validation, not PI approval. If the task or plan specifies the exact
Claude command/model, target class, maximum rounds, files to inspect, and stop conditions, run the
review loop automatically.

On rejection, patch and rerun within budget. On invalid/no-verdict output, rerun, tighten the
prompt, or embed inspection transcripts within budget. Do not ask the PI whether to run Claude
review unless the task lacks authorization details or the next action crosses a separate boundary:
commit/push, install/clone, destructive command, private/large download, long compute, pydsge,
MCMC/HMC/posterior/long likelihood work, or explicit PI judgment.

Redundant review-permission requests are:

```text
prompt_fatigue_due_to_redundant_review_permission_request
```

## Snapshot Authorization

Do not create or materially edit a future thesis snapshot until the snapshot authorization gate is
`AUTHORIZED`.

For BGS Snapshot 08, authorization requires:

- controller execution review accepted;
- durable literature and foundation corpus gate passed;
- citation closure gate passed;
- PI-style technical reading notes gate passed;
- foundation candidate comparison and primary benchmark model choice passed;
- canonical model study-copy gate passed;
- derivation-based baseline model and executable/no-run alignment gates passed;
- `MS01`-`MS06` foundation substrate block passed;
- `audit_grounding_review` accepted;
- `scholarly_exposition_review` accepted;
- `reader_facing_exposition_gate` passed;
- regression fixtures rejected for intended reasons.

Snapshot 08 is only BGS benchmark evidence. It is not reusable AI-PostDoc product-capability
acceptance without the unseen-paper benchmark result. A bounded blocker denies product capability;
it does not support it.

## Automatic Execution Mode

When `ai_postdoc_automatic_execution_plan_review` accepts an automatic execution plan, continue to
the next safe frontier named by that plan instead of ending with a status-only summary. For the BGS
Snapshot 08 benchmark lane, the next safe frontier is consolidated controller installation review;
BGS benchmark micro-steps begin only after that review accepts.

The automatic execution loop must keep the review contracts operational: exact command/model,
target class, artifacts to inspect, maximum rounds, valid rejection patch-and-rerun,
invalid/no-verdict retry or prompt tightening, stop certificates, no-fresh-PI-approval rule, and
automatic continuation after each passing micro-step.

## Stop Discipline

Valid stops include explicit user pause, permission/safety blocker, review unavailable with no
independent safe work, true micro-step blocker, execution review rejected after maximum rounds, or
authorization denied.

Invalid stops include naming the next best move without executing it, producing only local BGS
artifacts, or stopping after a failed gate when safe repair or controller patching remains.
