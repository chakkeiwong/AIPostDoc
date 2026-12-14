# AI-PostDoc Review Architecture Subplan

Date: 2026-05-25

## Two-Axis Review

Every progress-bearing scholarly artifact must pass both axes:

```text
audit_grounding_review
scholarly_exposition_review
```

`audit_grounding_review` certifies traceability: source, equation, notation, derivation, code, and
claim-status grounding.

`scholarly_exposition_review` certifies usability: a human reader can learn the model,
motivation, mathematics, and interpretation from the prose.

Neither axis can substitute for the other.

## Common-Sense Rendered-Artifact Review

For any reader-facing rendered artifact, common-sense review precedes both review axes and all
stronger acceptance surfaces. The rendered artifact is the authority: PDF, PDF screenshots, or
PDF-derived text. Source TeX, package summaries, prior reviews, acceptance labels, governance
claims, and approval probabilities are not allowed in the persona context.

Core rule:

```text
A document is not reader-facing if it requires governance history to understand why it exists.
```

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

Aggregation is fail-closed. Every persona must retell the artifact correctly, no persona may need
repo history or governance context, the same confusion in two personas blocks, and one friendly
persona cannot override another persona's confusion. Governance compliance, technical traceability,
approval probability, and final acceptance are non-authoritative until the common-sense rendered
artifact gate passes.

A review artifact that certifies reader-facing rendered progress but omits this gate, supplies
source text instead of rendered artifact input, or exposes persona reviewers to prior governance
context is itself non-authoritative.

Use the templates:

```text
docs/AIpostdoc/templates/fresh_agent_isolation_protocol_template.md
docs/AIpostdoc/templates/common_sense_pdf_persona_prompt_template.md
docs/AIpostdoc/templates/common_sense_rendered_artifact_gate_template.md
docs/AIpostdoc/templates/persona_review_aggregation_template.md
```

## Persuasive Proposal / Reader Pull Review

For proposal-class front-door artifacts, a passed common-sense review is necessary but not
sufficient. The next review target is:

```text
persuasive_proposal_reader_pull_review
```

It applies to product proposals, panel-facing design documents, thesis introductions, research
pitches, benchmark proposals, product-opening sections, and other artifacts whose job is to win a
reader decision.

It does not apply to backstage audit appendices, raw trace ledgers, schema references, deterministic
fixture ledgers, or narrow implementation specs except as support evidence. A review that forces
backstage artifacts to entertain or sell fails as:

```text
backstage_artifact_forced_to_sell
```

This review runs after `common_sense_rendered_artifact_review` and before implementation-spec
scaling, approval probability, proposal/product acceptance, thesis-introduction claims,
implementation readiness, production readiness, or product-capability claims.

Required tests:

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

Artifact-class evidence ladder:

| artifact class | acceptable proof standard | must not require |
| --- | --- | --- |
| proposal proof | concrete worked fixture, mock trace, storyboard, acceptance test, first-build contract, or proof exhibit showing expected inputs/outputs | already-built live product, executable prototype, repeated benchmarks |
| prototype proof | rendered/live interaction, executable trace, smoke output, or local run evidence for the claimed prototype behavior | production hardening or repeated product-capability benchmarks |
| product-capability proof | repeated benchmark/use-case evidence, robustness checks, comparison evidence, and failure analysis | proposal-only mock evidence |

The reviewer must first identify the artifact class and apply the matching proof standard. For a
proposal-class artifact, skepticism may require a concrete first-build proof plan, but must not
require that the product already be built. A live trace is optional stronger proposal evidence; it
is mandatory only when the artifact claims prototype behavior, implementation readiness, or product
capability.

The review must reject if a proposal is understandable but unpersuasive, if non-claims substitute
for a positive offer, if compliance theater substitutes for reader pull, if persuasion becomes
unsupported hype, or if a common-sense pass is treated as proposal readiness.

If the reader-pull block is caused by weak persuasion rather than missing proof, the required
repair target is:

```text
same_artifact_persuasive_front_door_repair
```

This repair patches the same proposal front door. It must not create a governance sidecar, approval
probability estimate, implementation spec, appendix, or second independent proposal as the main
repair. Required repair targets are cost of inaction, why-now urgency, reader desire, repeatable
pitch, action-triggering reader-pull sentence, compliance-theater reduction, and direct connection
to the concrete first build/test. After repair, rerun `persuasive_proposal_reader_pull_review`.
If a Phase -1 narrative prototype or humorous retrospective explains the product more vividly than
the formal proposal, the repair must cite and consume that story before rerun. Otherwise the repair
blocks as `phase_minus_one_motivation_not_consumed_by_proposal_repair` or
`formal_proposal_less_motivating_than_retrospective`.

The review must also reject its own verdict as invalid if it blocks a proposal-class artifact
solely because no live implementation trace or built product exists. Use:

```text
reader_pull_review_overdemanded_implementation_evidence_for_proposal_class_artifact
proposal_gate_confused_with_prototype_gate
live_trace_required_for_proposal_class_pass
reviewer_skepticism_used_to_change_artifact_class
```

If proposal-only proof is used to certify product capability, use:

```text
proposal_proof_plan_accepted_as_product_capability
```

Use the templates:

```text
docs/AIpostdoc/templates/persuasive_proposal_reader_pull_gate_template.md
docs/AIpostdoc/templates/persuasive_proposal_persona_prompt_template.md
docs/AIpostdoc/templates/proposal_reader_pull_aggregation_template.md
```

## Proof Exhibit Repair Review

When `persuasive_proposal_reader_pull_review` blocks a proposal-class front door because the first
proof is described but not demonstrated, the review target for the bounded repair is:

```text
proof_exhibit_repair_review
```

This target applies only after the reusable controller lesson has been installed or explicitly
authorized by the lesson-to-controller/installed-consumption chain. It reviews a six-slot
artifact-level exhibit, not a full product demo or implementation spec.

Required exhibit slots:

```text
Objective Contract
failing proposal excerpt
BLOCK output
repaired excerpt
PASS output
saved-next-step resume example
```

Review order:

```text
common_sense_rendered_artifact_review
-> persuasive_proposal_reader_pull_review
-> hostile_anti_hype_common_sense_guardian_review
```

The review must reject if:

- any of the six slots is missing;
- the BLOCK/PASS outputs are treated as external product or readiness evidence rather than bounded
  demonstration fixtures;
- the exhibit expands into implementation-spec, architecture, benchmark, approval-probability, or
  readiness work;
- a common-sense pass substitutes for reader pull;
- one friendly persona overrides another persona's proof/demonstration confusion;
- the artifact claims or implies product acceptance, proposal acceptance, product capability,
  implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot
  authorization, or monograph completion.

Use template:

```text
docs/AIpostdoc/templates/proof_exhibit_repair_template.md
```

Failure labels:

```text
proof_exhibit_repair_missing
first_proof_described_but_not_demonstrated
six_slot_exhibit_contract_missing
proof_exhibit_expanded_into_implementation_spec
proof_exhibit_claimed_as_product_capability
proof_exhibit_review_skipped
proof_exhibit_acceptance_overclaimed
```

## Post-Proposal First-Slice Contract Review

After a proposal-class front door, proof exhibit, or combined package passes common-sense,
reader-pull, and hostile evidence-ladder review, the next review target is:

```text
post_proposal_first_slice_contract_gate_review
```

This review verifies only the transition from proposal-class pass to a bounded first-slice
build/review contract plan. It must reject both overclaim and premature execution.

The review must reject if:

- the plan treats proposal PASS as direct implementation authorization;
- the plan treats proposal PASS as implementation readiness, product capability, product acceptance,
  proposal acceptance, thesis progress, BGS correctness, Snapshot authorization, or monograph
  completion;
- the plan is not fixture-bounded;
- the plan lacks expected BLOCK, same-artifact repair, PASS, and interruption/resume behavior;
- the plan starts coding, implementation-spec scaling, approval probability, or product-build
  expansion;
- the plan lacks forbidden actions, non-claims, stop condition, or exact next frontier.

The review must not reject merely because the product has not already been built. This is a
contract-plan review, not prototype or product-capability review.

Use templates:

```text
docs/AIpostdoc/templates/post_proposal_first_slice_contract_gate_template.md
docs/AIpostdoc/templates/post_proposal_first_slice_contract_review_prompt_template.md
```

Failure labels:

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

## Bounded Proposal Draft-Read Loop Review

After bounded proposal-proof evidence or a first-slice execution exists, a proposal-class artifact
may run:

```text
bounded_proposal_draft_read_loop_review
```

This review checks the human-style habit of drafting, stepping back, and common-sense reading, but
with a hard boundary. It is a reader-output loop, not an acceptance surface.

The review must reject if:

- the round creates more than one revised proposal draft;
- the draft is not tied to a named antecedent proposal-proof or first-slice evidence record;
- draft count, page count, review count, persona count, or clean formatting is treated as progress;
- common-sense understanding is treated as proposal acceptance or proposal readiness;
- first-slice evidence is described as product capability, implementation readiness, production
  readiness, thesis progress, BGS correctness, Snapshot authorization, or monograph completion;
- persona reviewers receive repo history, source TeX, prior reviews, acceptance labels,
  governance claims, approval probabilities, or any rescue context beyond rendered/PDF-derived text;
- a common-sense block is routed to a new draft, implementation spec, appendix, approval
  probability, or unrelated review instead of same-draft repair.

If the common-sense aggregation passes for a proposal-class artifact, the next review target is
`persuasive_proposal_reader_pull_review`. If it blocks, the next action is same-draft reader-facing
repair. Either way, this review does not certify product acceptance, proposal acceptance, product
capability, implementation readiness, production readiness, thesis progress, BGS correctness,
Snapshot authorization, or monograph completion.

Use template:

```text
docs/AIpostdoc/templates/bounded_proposal_draft_read_loop_template.md
```

Failure labels:

```text
bounded_proposal_draft_read_loop_missing
proposal_draft_loop_unbounded
draft_count_substituted_for_reader_progress
common_sense_pass_substituted_for_proposal_acceptance
first_slice_evidence_overclaimed_as_product_capability
persona_review_given_repo_history_rescue
same_draft_repair_bypassed
second_draft_without_new_decision_kernel
```

## Full Reader-Facing Proposal Review

When a repaired proposal slice, proof exhibit, or bounded draft passes common-sense review and the
next goal is a human reader decision, the review target is:

```text
full_reader_facing_proposal_review
```

This review verifies that the agent produced the artifact a human would actually read before
creating more governance work. It is not an acceptance review and not a product-capability review.

The review must reject if:

- no full rendered proposal PDF exists;
- a proposal slice, proof exhibit, review packet, governance patch, appendix, approval probability,
  implementation spec, or close record is substituted for the proposal;
- the proposal lacks reader-facing sections for problem, user/decision, product idea, evidence so
  far, next build, evaluation, risks, and ask;
- the ask is mainly to approve another review, governance pass, approval-probability estimate,
  implementation spec, or artifact packet instead of a named human action on a concrete slice or
  artifact;
- the first build/test action is missing or buried in sidecars;
- post-output reviews are treated as the approved activity rather than checks after the concrete
  output exists;
- the proposal implies product acceptance, proposal acceptance, product capability, implementation
  readiness, production readiness, thesis progress, BGS correctness, Snapshot authorization, or
  monograph completion;
- fresh common-sense readers receive repo history, source TeX, prior reviews, governance claims, or
  approval probabilities instead of rendered/PDF-derived proposal text;
- a common-sense block routes to new governance or a second independent proposal instead of
  same-proposal reader-facing repair.

If the full proposal common-sense aggregation passes, the next review target is
`persuasive_proposal_reader_pull_review`. If it blocks, the next action is same-proposal
reader-facing repair.

Use template:

```text
docs/AIpostdoc/templates/full_reader_facing_proposal_template.md
```

Failure labels:

```text
full_reader_facing_proposal_missing
proposal_slice_substituted_for_full_proposal
governance_sidecar_substituted_for_full_proposal
review_packet_substituted_for_proposal
full_proposal_pdf_missing_before_more_governance
proposal_sections_missing_reader_decision
first_build_action_missing_from_full_proposal
direct_requested_action_missing_from_full_proposal
proposal_asks_for_more_review_instead_of_reader_action
same_proposal_repair_bypassed
full_proposal_common_sense_review_missing
```

## Panel Russian-Doll Proposal Architecture Review

When the proposal target is a funding panel, institutional review, working group, serious funder,
technical due-diligence team, or equivalent, the review target is:

```text
panel_russian_doll_proposal_architecture_review
```

This review corrects the genre assumption. A serious panel proposal is not a short pitch deck. It is
a layered due-diligence dossier whose outer shell is understandable and whose inner layers become
more detailed, more persuasive, and more inspectable.

Meeting-grade PDF lane:

```text
meeting_grade_panel_proposal_pdf_review
```

When the artifact under review is produced for a PI/junior-postdoc meeting, this review target is a
bounded application of `panel_russian_doll_proposal_architecture_review`. It must accept only if
the proposal itself is the rendered main artifact, incorporates the Russian-doll architecture enough
to guide discussion, and stops before full dossier scaling. Architecture packets, layer maps, and
due-diligence maps are sidecars or embedded support; they cannot substitute for the proposal. The
review must reject if the meeting proposal is overclaimed as a complete panel dossier, funding-ready
proposal, product acceptance, implementation readiness, product capability, or approval-probability
artifact.

The review must also apply a meeting-substance floor. A PI/junior-postdoc meeting artifact must have
roughly 3-5 pages of non-governance, non-filler, real human-facing core material that a serious human
reader is not likely to skip. Appendix material, architecture sidecars, governance scaffolding, raw
evidence tables, trace ledgers, and homework maps do not count toward the floor. If a technically
correct update is less persuasive than the stronger prior proposal, the review should block or require
same-proposal repair from the stronger prior draft.

The review must require:

- artifact class declared as `panel_due_diligence_proposal`;
- target panel, working group, funder, or due-diligence reader named;
- Layer 1 outer shell with big idea, pain, decision ask, evidence boundary, and non-claims;
- Layer 2 persuasive case with use cases, value, urgency, alternatives, and cost of inaction;
- Layer 3 technical build/evaluation plan with architecture, components, APIs, tool boundaries,
  state model, evaluation, and milestones;
- Layer 4 evidence/execution dossier with code evidence, tests, validators, monitored runs, reviews,
  limits, risks, budget, reproducibility, and claim map;
- Layer 5 appendices with working-group inspection materials and reader-utility verdicts;
- navigation design: table of contents, evidence map, appendix map, or equivalent;
- internal-scaffold translation: gate IDs and governance records translated into due-diligence
  questions and evidence roles;
- progressive-persuasion verdict: deeper layers strengthen the case rather than merely adding bulk.
- explicit invocation: the execution packet under review names
  `panel_russian_doll_proposal_architecture_review`, not only a generic proposal, common-sense,
  reader-pull, rendered-PDF, or full-proposal review.
- meeting stop condition when applicable: if this is a PI/junior-postdoc meeting artifact, it
  produces one updated rendered proposal PDF and stops for discussion before full dossier scaling.
- meeting-substance floor when applicable: roughly 3-5 pages of non-governance, non-filler,
  human-facing proposal substance that is unlikely to be skipped.

The review must reject if:

- a short understandable proposal is called panel-ready;
- an architecture packet, homework map, review packet, or governance sidecar is substituted for the
  updated proposal as the meeting's main artifact;
- a meeting artifact lacks roughly 3-5 pages of substantive human-facing core material;
- skippable maps, appendix-like material, governance, or architecture sidecars are counted as the
  meeting core;
- the proposal becomes a meeting memo and loses the persuasive force of the stronger prior draft;
- pitch-deck compression substitutes for a due-diligence dossier;
- "too long" is used as a default panel-review rejection;
- page count, appendix count, artifact count, or review count is treated as readiness;
- detail exists without navigation, evidence role, or due-diligence question;
- appendices are included for completeness rather than reader utility;
- internal governance residue is not translated for panel and working-group readers;
- the outer shell is clear but the persuasive, technical, evidence, risk, budget, milestone, or
  reproducibility layers are missing.
- the execution packet claims panel-dossier routing without explicitly invoking this review target.
- a meeting-grade architecture packet is treated as the full panel dossier or lacks a stop-for-PI
  discussion boundary.

Failure labels:

```text
panel_russian_doll_architecture_missing
compressed_pitch_deck_substituted_for_panel_dossier
panel_proposal_too_short_for_due_diligence
meeting_grade_pdf_lane_missing
meeting_doc_substituted_for_updated_proposal
architecture_packet_substituted_for_meeting_proposal
meeting_substance_floor_missing
meeting_core_pages_below_floor
skippable_material_counted_as_meeting_substance
governance_or_architecture_counted_as_meeting_core
proposal_became_meeting_memo_not_proposal
automatic_panel_dossier_scaling_before_meeting_pdf
meeting_pdf_overclaimed_as_full_panel_dossier
meeting_pdf_generated_without_pi_discussion_stop
details_without_navigation
governance_residue_substituted_for_due_diligence
internal_scaffold_not_translated_to_panel_questions
outer_shell_clear_but_inner_layers_missing
appendix_mass_without_due_diligence_role
deeper_layers_do_not_increase_persuasion
page_count_treated_as_panel_readiness
too_long_used_as_default_panel_rejection
panel_dossier_execution_without_panel_architecture_review
```

## Governance-To-Reader-Output Pressure Review

After a controller/governance patch whose stated purpose is to improve a human-facing artifact, the
next review target is:

```text
governance_to_reader_output_pressure_gate_review
```

This review asks whether the governance work has an executable path back to rendered reader-facing
evidence. It must reject if the patch or close record allows more governance artifacts as the
default next move when a rendered reader-facing output frontier is available.

The review must reject if:

- no rendered reader-facing artifact batch plan or precise blocker is named;
- fresh common-sense reads are missing or not isolated from repo/governance history;
- PDF count, page count, review count, gate count, or artifact count is treated as progress;
- the entertaining/easy-to-read or proposal-pull goal is dropped for proposal-class artifacts;
- backstage specs, audit ledgers, schema references, or deterministic fixtures are forced to sell or
  entertain when they are not reader-facing evidence;
- the patch claims or implies product/proposal acceptance, product capability, implementation
  readiness, production readiness, thesis progress, BGS correctness, Snapshot authorization, or
  monograph completion.

Use templates:

```text
docs/AIpostdoc/templates/governance_to_reader_output_pressure_gate_template.md
docs/AIpostdoc/templates/rendered_artifact_batch_common_sense_review_template.md
```

Failure labels:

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

## Target-Class Discipline

Plan acceptance does not certify execution. Execution acceptance does not certify Snapshot 08.
Audit acceptance does not certify exposition. Exposition acceptance does not certify source
grounding. Thesis trajectory acceptance does not certify AI-PostDoc product capability unless the
target explicitly includes product-level benchmark performance.

## Controller-Learning Review

When a local artifact attempt, failed review, surprising success, humorous retrospective, common
sense result, or repeated behavioral failure reveals a reusable agent-behavior lesson, the review
target is:

```text
ai_postdoc_controller_learning_review
```

The reviewer must try to reject the learning record before accepting it. It must reject when:

- the artifact only summarizes what happened locally;
- the reusable controller lesson is missing;
- no target controller surface is named;
- no anti-overfit check exists;
- no regression fixture delta or fixture-not-needed reason exists;
- the lesson is captured but its installation status is missing;
- a close-record local frontier is executed before the installation check;
- local repair, mini-demo creation, proposal rewrite, or implementation-spec work is recommended
  before reusable controller installation or validated local-only/no-change verdict;
- common-sense review success is treated as product capability;
- Claude/governance acceptance is treated as the lesson;
- conversation-only governance is copied directly into product governance instead of translated
  into reusable AI-PostDoc process code;
- the learning verdict does not change, validate, or explicitly decline process-code changes with
  evidence.

Valid review outcomes:

```text
ACCEPT_CONTROLLER_LEARNING
REJECT_PATCH_PROCESS_CODE
REJECT_LEARNING_RECORD_CEREMONIAL
REJECT_LOCAL_ARTIFACT_SUBSTITUTED_FOR_CONTROLLER_LEARNING
REJECT_OVERCLAIM
```

This review can accept controller-learning installation or a no-change learning verdict. It cannot
certify BGS correctness, product capability, product acceptance, thesis progress, implementation
readiness, production readiness, proposal acceptance, Snapshot authorization, or monograph
completion.

## Fixable Plan Blocker Repair Review

When a plan, master-program row, close-record frontier, or review surface is discovered to be
stale, wrong, missing, or internally inconsistent but locally repairable, the review target is:

```text
ai_postdoc_fixable_plan_blocker_repair_controller_review
```

This review applies to `material_fixable`, `major_or_repeated`, and reusable-controller repairs.
It is optional for `minor_fixable` repairs, but the blocker plan, visible patch, focused checks, and
blocker result are still required.

The reviewer must reject when:

- the stale/wrong plan surface is not named with exact evidence;
- no severity class is selected;
- the repair crosses a human/PI decision boundary while calling itself fixable;
- the blocker repair plan is missing;
- the repair patch is not visible in the live plan/controller/review surface;
- focused checks are missing after the repair;
- a material or major/repeated blocker is repaired without Claude/colleague review or a
  review-unavailable certificate;
- the same blocker exceeds five Claude review rounds without stopping as a true blocker;
- a major/repeated blocker lacks a meeting-escalation docket row;
- the result claims or implies BGS correctness, product capability, implementation readiness,
  thesis progress, proposal acceptance, Snapshot authorization, or model/runtime readiness.

Valid review outcomes:

```text
ACCEPT_FIXABLE_PLAN_BLOCKER_REPAIR
REJECT_FIXABLE_PLAN_BLOCKER_ROUTINE_MISSING
REJECT_STALE_PLAN_POINTER_EXECUTED_WITHOUT_REPAIR_PLAN
REJECT_MATERIAL_PLAN_BLOCKER_REPAIRED_WITHOUT_REVIEW
REJECT_FOCUSED_CHECKS_MISSING_AFTER_PLAN_REPAIR
REJECT_MAJOR_REPEATED_BLOCKER_MISSING_MEETING_DOCKET
REJECT_FIXABLE_BLOCKER_USED_TO_CROSS_HUMAN_DECISION_BOUNDARY
REJECT_OVERCLAIM
```

The maximum review loop for the same blocker is:

```text
5 Claude/colleague review rounds
```

If the fifth round still blocks, the reviewer must require a true-blocker result and meeting docket
instead of another repair attempt.

## Lesson-To-Controller Installation Review

Controller-learning review must distinguish lesson capture from lesson installation. A learning
record, close record, or guardian rejection that states a reusable lesson is not enough to authorize
local artifact repair.

Before a review blesses a next local artifact action after a failed review, it must verify:

| row | pass condition |
| --- | --- |
| reusable/local-only classification | stated with evidence |
| installation status | installed, patched now, validated no-change/local-only, or blocked |
| target surfaces | master program, subplans, templates, skill, review prompts, and regression fixtures considered |
| close-record frontier check | local frontier is not executed before installation check |
| local action authorization | local repair/exhibit/rewrite is allowed only after the gate passes |
| regression fixture | repeated next-step drift is covered or waived with reason |

Reject as:

```text
local_repair_recommended_before_controller_lesson_installed
close_record_frontier_executed_without_installation_check
controller_lesson_capture_substituted_for_controller_patch
lesson_installation_status_missing
validated_no_change_missing_for_uninstalled_lesson
user_had_to_ask_is_this_in_master_program
```

## Installed Lesson Consumption Review

Review target:

```text
ai_postdoc_installed_lesson_consumption_anti_recursion_review
```

Reject if an accepted Lesson-To-Controller Installation Gate can still recurse into another
installation decision as the immediate next frontier. Also reject if the patch authorizes local
artifact work without a consumption verdict and later Decision Kernel.

Required review rows:

| row | pass condition |
| --- | --- |
| accepted installation evidence | accepted installation/no-change/local-only artifact named |
| anti-recursion | accepted gate transitions to consumption verdict, not installation again |
| authorization boundary | consumption authorizes only next Decision Kernel frontier |
| patched surfaces | master program, micro workflow, skill, template, memory, and live close record checked |
| non-claims | no product/proposal/readiness/thesis/BGS/Snapshot claim |

Failure labels:

```text
accepted_installation_gate_recursed_to_installation_again
consumption_verdict_missing_after_installation_acceptance
consumption_verdict_substituted_for_local_action_plan
local_action_executed_before_consumption_verdict
accepted_controller_patch_treated_as_product_progress
```

## Installed-Gate Live Regression Review

When a controller patch installs or materially repairs a gate to prevent a recorded failure, the
review target is:

```text
ai_postdoc_installed_gate_live_regression_review
```

The reviewer must reject when:

- the gate was installed only as prose, template, or search-visible wording;
- no motivating failure record is named;
- no motivating fixture is supplied and no precise no-fixture blocker exists;
- the live gate input leaks context forbidden by the gate under test;
- the output does not directly exercise the failure mode the gate was created to catch;
- the motivating negative-control fixture is exercised but the expected failure is not reproduced;
- a template or checklist is substituted for live gate behavior;
- the result claims product/proposal/thesis/readiness/capability acceptance.

Valid review outcomes:

```text
ACCEPT_INSTALLED_GATE_LIVE_REGRESSION
REJECT_INSTALLED_GATE_LIVE_REGRESSION_MISSING
REJECT_MOTIVATING_FIXTURE_NOT_TESTED
REJECT_MOTIVATING_FIXTURE_EXPECTED_FAILURE_NOT_REPRODUCED
REJECT_LIVE_GATE_CONTEXT_LEAKED
REJECT_TEMPLATE_SUBSTITUTED_FOR_BEHAVIOR
REJECT_OVERCLAIM
```

This review can certify only controller behavior evidence for the installed gate. It cannot certify
BGS correctness, product capability, product acceptance, thesis progress, implementation readiness,
production readiness, proposal acceptance, Snapshot authorization, or monograph completion.

## Failed-Live-Regression Repair Review

When an installed-gate live regression blocks because the expected negative-control failure was not
reproduced, the review target is:

```text
ai_postdoc_failed_live_regression_repair_review
```

The reviewer must reject when:

- the failed live regression is not named;
- downstream reliance on the failed gate is not blocked;
- the repair target is not one of gate, fixture, prompt, rubric, persona isolation, or comparator;
- the rerun uses the same lenient prompt or test vehicle without calibration;
- clear/credible/prototype-worthy is treated as proposal-pull strong;
- context forbidden by the gate under test leaks into the calibrated prompt;
- the result claims product/proposal/thesis/readiness/capability acceptance.

Valid review outcomes:

```text
ACCEPT_FAILED_LIVE_REGRESSION_REPAIR
REJECT_FAILED_LIVE_REGRESSION_REPAIR_LOOP_MISSING
REJECT_NEGATIVE_CONTROL_NONREPRODUCTION_IGNORED
REJECT_SAME_LENIENT_PROMPT_RERUN
REJECT_CLEAR_OR_CREDIBLE_SUBSTITUTED_FOR_PROPOSAL_PULL
REJECT_CALIBRATED_RERUN_OVERCLAIM
```

This review certifies only controller calibration evidence. It cannot certify BGS correctness,
product capability, product acceptance, thesis progress, implementation readiness, production
readiness, proposal acceptance, Snapshot authorization, or monograph completion.

## Autonomous Review Loop Rule

Review loops are automatic once a plan or task specifies:

- exact Claude command and model;
- target class;
- maximum rounds;
- files/artifacts to inspect;
- rejection conditions;
- stop conditions.

The agent must run the loop, patch valid rejections, rerun invalid/no-verdict responses, and record
review artifacts without asking the PI for fresh review permission. A request for redundant PI
approval in this state is:

```text
prompt_fatigue_due_to_redundant_review_permission_request
```

This rule does not authorize actions outside review: commits, pushes, installs, clones,
destructive commands, private/large downloads, long compute jobs, pydsge, MCMC/HMC/posterior/long
likelihood work, or explicit PI judgment gates.

## Required Review Targets

| target | purpose |
| --- | --- |
| `ai_postdoc_master_program_behavior_controller_plan_review` | plan-level controller adequacy |
| `ai_postdoc_master_program_behavior_controller_execution_review` | installed controller adequacy |
| `ai_postdoc_automatic_execution_plan_review` | automatic execution plan adequacy |
| `ai_postdoc_consolidated_controller_installation_review` | consolidated installed-controller acceptance after unseen-paper closure |
| `bgs_benchmark_micro_step_review` | BGS benchmark micro-step artifact adequacy and continuation |
| `audit_grounding_review` | traceability and substrate grounding |
| `scholarly_exposition_review` | reader-facing academic usability |
| `reader_facing_exposition_gate` | no audit metadata pollution in main prose |
| `common_sense_rendered_artifact_review` | isolated multi-persona rendered-artifact common-sense review before governance/traceability/acceptance |
| `persuasive_proposal_reader_pull_review` | proposal-class reader-pull review after common-sense review and before implementation/spec/acceptance escalation |
| `post_proposal_first_slice_contract_gate_review` | verifies that proposal-class PASS transitions only to a fixture-bounded first-slice contract plan before implementation/spec/acceptance/readiness escalation |
| `bounded_proposal_draft_read_loop_review` | verifies one-draft proposal revision plus isolated common-sense reads after bounded first-slice/proof evidence, before proposal reader-pull or same-draft repair |
| `current_rendered_proposal_reread_after_material_edit` | checks the rebuilt current proposal PDF/PDF-derived text after a material same-artifact edit made after a prior pass, before relying on stale proposal reviews for downstream transitions |
| `panel_russian_doll_proposal_architecture_review` | verifies that panel/funder/working-group proposal work is routed as a layered due-diligence dossier with navigable, progressively persuasive, inspectable layers rather than a compressed pitch deck or generic proposal review |
| `meeting_grade_panel_proposal_pdf_review` | bounded panel-architecture review for exactly one updated PI/junior-postdoc meeting proposal PDF as the main artifact; permits architecture sidecars but rejects substituting them for the proposal |
| `governance_to_reader_output_pressure_gate_review` | verifies that accepted governance/controller patches meant to improve human-facing artifacts cash out into rendered reader-facing artifact batches and fresh common-sense reads, or a precise blocker |
| `ai_postdoc_controller_learning_review` | checks that local experience becomes reusable process-code learning rather than local artifact polishing |
| `lesson_to_controller_installation_gate_review` | checks that reusable lessons are installed or explicitly declined before local artifact repair or close-record frontier execution |
| `ai_postdoc_installed_gate_live_regression_review` | checks that a newly installed/repaired gate is exercised on its motivating fixture before downstream reliance |
| `ai_postdoc_failed_live_regression_repair_review` | checks that a failed live regression blocks downstream reliance and triggers calibrated gate/fixture/prompt/rubric repair |
| `ai_postdoc_regression_fixture_review` | failed fixtures are rejected for intended reasons |
| `snapshot08_authorization_gate_review` | Snapshot 08 may or may not begin |

## Regression Review Rule

The reviewer must inspect negative controls whenever the artifact can bless foundation prose,
thesis prose, benchmark completion, or product-level progress. Required BGS fixtures:

```text
docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07_v2/thesis_snapshot_07.tex
```

The expected rejection reasons are:

```text
audit_compliance_without_scholarly_authorship
metadata_polluted_reader_facing_prose
no_textbook_style_model_introduction
foundation_substrate_not_transformed_into_exposition
local_BGS_repair_displaced_master_program_objective
```

Common-sense rendered-artifact negative controls are also mandatory for any review that can bless a
reader-facing PDF, proposal, thesis chapter, foundation exposition, benchmark report, or product
design document:

```text
docs/AIpostdoc/regression_fixtures/common_sense_rendered_artifact_failures_2026-05-30.md
```

Expected rejection reasons include:

```text
pdf_requires_governance_history_to_understand
persona_retell_failed
decision_test_failed
first_action_test_failed
page_proportion_failed
same_confusion_across_personas
common_sense_veto
```

Experience-to-controller learning fixtures are mandatory for any review that can bless a
controller change, learning verdict, or local-artifact-derived process lesson:

```text
docs/AIpostdoc/regression_fixtures/experience_to_controller_learning_failures_2026-05-30.md
```

Expected rejection reasons include:

```text
controller_learning_translation_gate_missing
local_artifact_substituted_for_controller_learning
lesson_overfit_to_local_case
controller_surface_not_named
regression_fixture_missing_for_controller_lesson
learning_verdict_missing
learning_record_ceremonial_summary_only
common_sense_success_substituted_for_controller_learning
local_repair_recommended_before_controller_lesson_installed
close_record_frontier_executed_without_installation_check
controller_lesson_capture_substituted_for_controller_patch
lesson_installation_status_missing
user_had_to_ask_is_this_in_master_program
```

Proposal-persuasion reader-pull fixtures are mandatory for any review that can bless proposal,
product-opening, panel-facing design, thesis-introduction, or benchmark-proposal readiness:

```text
docs/AIpostdoc/regression_fixtures/proposal_persuasion_reader_pull_failures_2026-05-31.md
```

Expected rejection reasons include:

```text
comprehension_floor_passed_persuasion_gate_missing
proposal_artifact_understandable_but_not_persuasive
common_sense_pass_substituted_for_reader_pull
implementation_spec_rush_before_persuasive_front_door
dry_safety_substituted_for_honest_selling
compliance_theater_substituted_for_proposal_pull
persuasion_confused_with_hype
proposal_reader_desire_missing
backstage_artifact_forced_to_sell
```
