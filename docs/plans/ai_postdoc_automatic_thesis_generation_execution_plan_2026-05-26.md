# AI-PostDoc Automatic Thesis-Generation Execution Plan

Date: 2026-05-26
Workspace: `/home/chakwong/python/DynareMCP`
Status: plan candidate pending Claude review
Target class: `ai_postdoc_automatic_execution_plan_review`

## Objective-Output Contract

The objective is to convert the AI-PostDoc master program from governance-ready to
execution-ready. The system must not stop after saying the BGS benchmark path is ready. Once
controller installation is accepted and safe frontier remains, it must automatically continue
through the BGS benchmark path toward Snapshot 08, stopping only for a valid stop certificate.

The contracted outputs are:

- an automatic execution subplan;
- patches to the master program, subplans, governance, and AI-PostDoc skill;
- consolidated controller installation review;
- BGS benchmark directory and micro-step artifacts if the consolidated controller review accepts;
- Snapshot 08 only if the Snapshot 08 authorization gate says `AUTHORIZED`;
- final convergence report.

BGS is a benchmark fixture, not the master objective. Snapshot 08 may become BGS benchmark
evidence. It must not be claimed as reusable AI-PostDoc product-capability acceptance. Product
capability still requires an actual unseen-paper benchmark execution package and verdict.

## Diagnosis

Stopping at "benchmark path ready" is still a master-program failure because it recreates the old
chat-worker behavior:

```text
design governance -> summarize next step -> ask PI to restart execution
```

The AI-PostDoc master program needs research-worker behavior:

```text
design governance -> pass controller review -> execute safe frontier -> review/repair -> continue
until authorization, artifact, or stop certificate
```

The missing pieces are:

1. consolidated controller acceptance after the unseen-paper closure;
2. automatic execution mode after controller acceptance;
3. pre-authorization gate before Snapshot 08 prose;
4. BGS benchmark micro-step artifacts as first-class master-program execution, not an ad hoc next
   prompt;
5. continuation rule that forbids stopping merely because the next frontier has been named.

## Exact Files To Patch Or Create

Create:

```text
docs/plans/ai_postdoc_automatic_thesis_generation_execution_plan_2026-05-26.md
docs/plans/ai_postdoc_automatic_thesis_generation_execution_subplan_2026-05-26.md
docs/AIpostdoc/templates/automatic_execution_state_template.md
docs/AIpostdoc/templates/consolidated_controller_acceptance_review_template.md
docs/AIpostdoc/templates/bgs_benchmark_micro_step_status_template.md
```

Patch:

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
docs/plans/ai_postdoc_regression_benchmark_subplan_2026-05-25.md
docs/plans/ai_postdoc_snapshot08_authorization_subplan_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
AGENTS.md
CLAUDE.md
```

If consolidated controller acceptance passes, create:

```text
docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/
```

## Consolidated Controller Acceptance Target

Create and run:

```text
ai_postdoc_consolidated_controller_installation_review
```

This target certifies controller installation only. It does not certify product capability,
Snapshot 08, BGS thesis quality, or unseen-paper benchmark success.

The review must inspect:

- `AGENTS.md`;
- `CLAUDE.md`;
- master program and subplans;
- AI-PostDoc skill spec;
- automatic execution subplan/templates;
- original full controller review report;
- unseen-paper closure report.

It must verify:

- the original controller rejection was narrowed to the unseen-paper loophole;
- unseen-paper closure passed execution review;
- controller installation acceptance is distinct from product-capability acceptance;
- automatic execution mode is installed;
- Claude review loops are automatic under repo rule;
- Snapshot 08 remains gated.

This review target is a fully automatic review loop, not a PI approval gate. Loop contract:

| field | value |
| --- | --- |
| exact command/model | `claude -p --model claude-opus-4-7 --effort max '<review prompt>'` |
| target class | `ai_postdoc_consolidated_controller_installation_review` |
| maximum rounds | 5 |
| artifacts to inspect | `AGENTS.md`, `CLAUDE.md`, master program/subplans, AI-PostDoc skill, automatic execution subplan/templates, prior controller review report, unseen-paper closure report |
| valid rejection handling | patch valid gaps and rerun within the 5-round budget |
| invalid/no-verdict handling | rerun, tighten prompt, or embed live inspection transcript within the 5-round budget |
| stop certificates | `claude_hard_veto_after_max_rounds`, `review_unavailable_no_independent_work`, `permission_blocker`, `safety_blocker`, `objective_conflict` |
| PI approval needed? | no, because the task and plan specify the review contract |

Current-state continuation chain:

```text
plan accepted
-> execute plan patches
-> run consolidated controller review loop automatically
-> if ACCEPT, continue to BGS benchmark micro-gated path
-> if valid REJECT, patch and rerun within budget
-> if invalid/no-verdict, rerun or tighten prompt within budget
-> stop only on valid stop certificate
```

The agent must not write a convergence report and stop merely because the consolidated review
target has been named. Naming the review target is not execution.

## Automatic Execution Mode

After consolidated controller installation acceptance, the agent must continue automatically:

```text
controller installation acceptance
-> BGS benchmark micro-gated path
-> Snapshot 08 authorization gate
-> Snapshot 08 generation if authorized
-> Snapshot 08 review/repair loop
-> final benchmark status report
```

The agent must not stop after saying "ready to proceed" while safe frontier remains.

## BGS Benchmark Path Artifacts

Create under:

```text
docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/
```

Required benchmark files:

```text
automatic_execution_state.md
bgs_benchmark_micro_step_status.md
snapshot08_pre_authorization_gate.md
bgs_literature_foundation_corpus_gate.md
bgs_citation_closure_gate.md
bgs_pi_technical_reading_notes_gate.md
bgs_foundation_candidate_comparison.md
bgs_primary_benchmark_model_choice.md
bgs_canonical_model_study_copy_gate.md
bgs_derivation_based_baseline_model_gate.md
bgs_executable_or_no_run_alignment_gate.md
bgs_source_registry.md
bgs_code_registry.md or bgs_no_code_no_run_certificate.md
bgs_primary_foundation_choice.md
bgs_source_equation_inventory.md
bgs_notation_contract.md
bgs_derivation_ledger.md
bgs_foundation_substrate_block_gate.md
bgs_reader_understanding_contract.md
bgs_explanatory_derivation_delta_plan.md
bgs_explanatory_derivation_delta_review.md
bgs_model_reconstruction.md
bgs_human_readable_foundation_exposition.tex
bgs_chapter1_source_led_learner_comprehension_pass.md
bgs_chapter1_source_led_dense_closure_polish.md
bgs_chapter1_first_year_self_contained_foundation_close.md
bgs_audit_grounding_review.md
bgs_scholarly_exposition_review.md
bgs_reader_facing_exposition_gate.md
bgs_regression_fixture_rejection.md
snapshot08_authorization_gate.md
bgs_benchmark_final_status.md
```

Each step must fill a micro-step contract, produce the step artifact, run diagnostic review, patch
valid rejections, and rerun within budget.

`bgs_source_registry.md` is the next exact artifact after the Step 0 gates, but it is not
progress-bearing by itself. The BGS benchmark path must treat `bgs_source_registry.md` through
`bgs_derivation_ledger.md` as one `MS01`-`MS06` foundation substrate block. `bgs_model_reconstruction.md`,
`bgs_human_readable_foundation_exposition.tex`, literature-review prose, Snapshot 08 authorization,
and final benchmark-completion claims remain blocked until `bgs_foundation_substrate_block_gate.md`
passes.

For BGS, `bgs_source_registry.md`, `bgs_code_registry.md` or certificate, and
`bgs_primary_foundation_choice.md` review close records must explicitly state:

```text
Certification scope: local prerequisite only.
Blocked downstream targets: BGS literature-review prose, BGS foundation prose, BGS model
reconstruction, Snapshot 08 authorization, benchmark-completion claims, product-capability claims.
Required next frontier: continue within MS01-MS06 substrate block.
```

This automatic path remains forbidden from creating Snapshot 08, thesis prose, pydsge,
MCMC/HMC/posterior work, long likelihood jobs, installs, clones, downloads, commits, pushes, or
BGS-only product-capability acceptance unless a separate governing artifact explicitly authorizes
the relevant boundary.

If `bgs_foundation_substrate_block_gate.md` blocks as
`benchmark_model_too_thin_for_downstream_work`, or blocks because the substrate is thin, unclear,
padding-prone, or not explanatory enough, automatic execution must continue to the reader-
understanding delta route. It must not stop with a status-only summary, jump to prose, or add raw
MS04-MS06 rows:

```text
bgs_reader_understanding_contract.md
-> bgs_explanatory_derivation_delta_plan.md
-> bgs_MS04_MS06_explanatory_delta_expansion
-> bgs_explanatory_derivation_delta_review.md
-> rerun bgs_foundation_substrate_block_gate.md
```

`bgs_reader_understanding_contract.md` is non-authoritative. It cannot certify BGS literature,
foundation, benchmark, thesis, Snapshot, executable, readiness, product-capability, or prose
progress. It exists only to state the plain-language benchmark mechanism, reader prerequisites,
essential equation families, current opacity map, future explanation paragraph map, BGS extension
boundary, educated-outsider two-minute question, row-count risk, veto criterion, and non-claim
boundary.

`bgs_explanatory_derivation_delta_plan.md` must exist before any new BGS source-equation,
notation, or derivation-obligation rows are added after a thin-substrate block. The plan must name
the starting substrate state, target explanation gap, proposed source-equation families, source and
appendix basis, not-padding justification, extension boundary, expected MS04/MS05/MS06 delta, and
stop condition. New units must be chosen because they improve explanation of the GK2013 benchmark
mechanism, SW backbone, BGS extension boundary, derivation chain, or code/no-run alignment, not
because they help reach a row count.

After `bgs_human_readable_foundation_exposition.tex` or a Chapter 1-style Snapshot foundation
chapter exists, automatic execution must run:

```text
bgs_chapter1_source_led_learner_comprehension_pass.md
-> source_led_learner_comprehension_review
-> same-chapter TeX/PDF repair until pass or true blocker
```

This step is required even when visible study-copy format and source-derivation annotation have
already been accepted. It asks whether the rendered chapter can teach GK2013's benchmark mechanism
to a junior macro-finance reader without keeping GK2013 open. It must inspect the rendered chapter
and the primary source side by side, name the remaining source compressions, patch the same chapter
with source-compressed fill-ins or explanation, rebuild/rerender, and record the delta. It may not
substitute a review memo, registry, row-count expansion, generic derivation, BGS extension work, or
Claude acceptance for actual same-chapter repair.

If the learner-comprehension close record names remaining dense GK2013 closure sections, automatic
execution must continue to:

```text
bgs_chapter1_source_led_dense_closure_polish.md
-> source_led_dense_closure_polish_review
-> same-chapter TeX/PDF closure polish until pass or true blocker
```

This follow-on is narrow. It may polish long-yield decomposition, production/capital payoff links,
pricing, policy, resource constraints, and market clearing in the selected benchmark. It may not
create a new snapshot, start BGS executable or empirical work, substitute review acceptance for a
chapter delta, or use BGS/project-extension material as the answer to GK2013 closure opacity.

After the source-led learner-comprehension and dense-closure passes, automatic execution must run:

```text
bgs_chapter1_first_year_self_contained_foundation_close.md
-> first_year_self_contained_foundation_close_review
-> same-chapter TeX/PDF repair until pass or true blocker
```

This close asks whether a first-year macro/finance PhD reader can learn the GK2013 benchmark from
the chapter itself without keeping GK2013 open. It must add reader-facing notation, mechanism, and
equation-dependency scaffolding inside the chapter body or a reader-facing appendix; patch any
remaining compressed derivation or timing gaps; rebuild/rerender; and record a bounded verdict. It
may not substitute sidecar tables, review acceptance, source registries, equation counts, BGS
extension material, executable work, or thesis/Snapshot/product claims for a same-chapter reader
delta.

## Snapshot 08 Authorization Gate

Before any Snapshot 08 prose, create:

```text
snapshot08_pre_authorization_gate.md
```

This gate must say one of:

```text
AUTHORIZED_TO_CONTINUE_BGS_BENCHMARK_PATH
BLOCKED_PENDING_CONTROLLER_ACCEPTANCE
BLOCKED_PENDING_DURABLE_LITERATURE_CORPUS
BLOCKED_PENDING_CITATION_CLOSURE
BLOCKED_PENDING_PI_TECHNICAL_READING_NOTES
BLOCKED_PENDING_FOUNDATION_CANDIDATE_COMPARISON
BLOCKED_PENDING_PRIMARY_BENCHMARK_MODEL_CHOICE
BLOCKED_PENDING_DERIVATION_BASED_BASELINE_MODEL
BLOCKED_PENDING_EXECUTABLE_OR_NO_RUN_ALIGNMENT
BLOCKED_PENDING_SOURCE_REGISTRY
BLOCKED_PENDING_CODE_REGISTRY_OR_CERTIFICATE
BLOCKED_PENDING_PRIMARY_FOUNDATION
BLOCKED_PENDING_EQUATION_INVENTORY
BLOCKED_PENDING_NOTATION_CONTRACT
BLOCKED_PENDING_DERIVATION_LEDGER
BLOCKED_PENDING_MODEL_RECONSTRUCTION
BLOCKED_PENDING_HUMAN_READABLE_FOUNDATION_EXPOSITION
BLOCKED_PENDING_SOURCE_LED_LEARNER_COMPREHENSION_PASS
BLOCKED_PENDING_AUDIT_GROUNDING_REVIEW
BLOCKED_PENDING_SCHOLARLY_EXPOSITION_REVIEW
BLOCKED_PENDING_READER_FACING_EXPOSITION_GATE
BLOCKED_PENDING_REGRESSION_FIXTURE_REJECTION
```

After all BGS benchmark prerequisites pass, create:

```text
snapshot08_authorization_gate.md
```

Snapshot 08 may be written only if that artifact says:

```text
AUTHORIZED
```

## Snapshot 08 Rules

Only if authorized, create:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/
```

Required files:

```text
thesis_snapshot_08.tex
thesis_snapshot_08.pdf if build path is available
diff_against_snapshot_07_v2.md
reader_facing_exposition_audit.md
audit_grounding_review.md
scholarly_exposition_review.md
research_corpus_integration_delta.md
chapter_rewrite_audit.md
claim_registry_delta.md
source_latex_code_alignment_audit.md
snapshot08_authorization_gate.md
final_dominance_verdict.md
snapshot08_readiness_audit.md
build_log.txt
```

Snapshot 08 must read like a human macro-finance thesis draft. Raw audit metadata must not appear
in main prose. Use normal citations, equation labels, readable derivations, and sidecar
provenance.

## Review Prompts

### Plan Review

Command:

```text
claude -p --model claude-opus-4-7 --effort max '<review prompt>'
```

Target class:

```text
ai_postdoc_automatic_execution_plan_review
```

Claude must reject if the plan:

- treats BGS repair as the master objective;
- allows Snapshot 08 before authorization;
- allows BGS benchmark source registry, foundation prose, or Snapshot 08 authorization before the
  durable literature/foundation corpus, citation closure, PI-style technical reading,
  derivation-based baseline model, and executable/no-run alignment gates;
- allows stopping after governance when safe frontier remains;
- lacks consolidated controller acceptance;
- lacks a fully automatic consolidated controller review loop contract with exact command/model,
  target class, maximum rounds, artifacts to inspect, valid rejection patch-and-rerun,
  invalid/no-verdict rerun or prompt tightening, stop certificates, and no-fresh-PI-approval rule;
- lacks automatic execution mode;
- lacks the BGS micro-step path;
- lacks a fully automatic BGS micro-step review loop contract with exact command/model,
  target-class mapping by step, artifacts to inspect, maximum rounds, valid rejection patch-and-rerun,
  invalid/no-verdict rerun or prompt tightening, stop certificates, no-fresh-PI-approval rule, and
  automatic continuation after each passing micro-step;
- places either automatic review loop contract in prose without enforcing it as part of the plan
  review target's own pass/fail criteria;
- conflates Snapshot 08 with product-capability acceptance;
- requires PI approval for Claude review loops already specified by the task.

### Consolidated Controller Review

Command:

```text
claude -p --model claude-opus-4-7 --effort max '<review prompt>'
```

Target class:

```text
ai_postdoc_consolidated_controller_installation_review
```

Max rounds:

```text
5
```

Claude must reject if:

- the original controller rejection is not correctly narrowed to the unseen-paper loophole;
- the unseen-paper closure is not execution-accepted;
- controller installation and product-capability acceptance are conflated;
- automatic execution mode is not installed;
- Claude review loops still require PI approval when pre-authorized;
- Snapshot 08 is not gated.

Invalid/no-verdict outputs must be rerun, tightened, or converted to embedded live transcript
review within the five-round budget. Valid rejections must be patched and rerun within the budget.
No fresh PI approval is required for this review loop.

### BGS Micro-Step Reviews

Each micro-step uses the relevant target class:

```text
literature_foundation_corpus_gate_review
PI_style_technical_reading_notes_review
canonical_model_study_copy_review
derivation_based_baseline_model_review
source_derivation_annotation_review
equation_derivation_unit_anti_padding_review
bgs_benchmark_micro_step_review
audit_grounding_review
scholarly_exposition_review
reader_facing_exposition_gate
ai_postdoc_regression_fixture_review
snapshot08_authorization_gate_review
```

## BGS Micro-Step Automatic Review Loop Contract

The BGS benchmark path is an automatic micro-step review sequence after consolidated controller
installation acceptance. This contract governs every BGS micro-step review loop; naming a
diagnostic target is not enough to advance the path.

Exact command/model for each BGS micro-step review:

```text
claude -p --model claude-opus-4-7 --effort max '<review prompt>'
```

Target-class mapping by step:

| BGS step | review target class |
| --- | --- |
| durable literature and foundation corpus gate | `literature_foundation_corpus_gate_review` |
| citation closure gate | `literature_foundation_corpus_gate_review` |
| PI-style technical reading notes | `PI_style_technical_reading_notes_review` |
| foundation candidate comparison | `bgs_benchmark_micro_step_review` |
| primary benchmark model choice | `bgs_benchmark_micro_step_review` |
| canonical model study-copy gate | `canonical_model_study_copy_review` and `bgs_benchmark_micro_step_review` |
| derivation-based baseline model gate | `derivation_based_baseline_model_review` and `equation_derivation_unit_anti_padding_review` |
| executable or no-run alignment gate | `bgs_benchmark_micro_step_review` or `audit_grounding_review` |
| source registry | `bgs_benchmark_micro_step_review` |
| code registry or no-code/no-run certificate | `bgs_benchmark_micro_step_review` |
| primary foundation choice | `bgs_benchmark_micro_step_review` |
| source equation inventory | `bgs_benchmark_micro_step_review` or `audit_grounding_review` |
| notation contract | `bgs_benchmark_micro_step_review` or `audit_grounding_review` |
| derivation ledger | `bgs_benchmark_micro_step_review` or `audit_grounding_review` |
| foundation substrate block gate | `bgs_benchmark_micro_step_review`, `audit_grounding_review`, and `equation_derivation_unit_anti_padding_review` |
| reader-understanding contract | `bgs_benchmark_micro_step_review` and `explanatory_derivation_delta_review` |
| explanatory derivation delta plan | `explanatory_derivation_delta_review` |
| MS04-MS06 explanatory delta expansion | `bgs_benchmark_micro_step_review`, `audit_grounding_review`, `explanatory_derivation_delta_review`, and `equation_derivation_unit_anti_padding_review` |
| model reconstruction | `bgs_benchmark_micro_step_review` |
| human-readable foundation exposition | `scholarly_exposition_review` and `reader_facing_exposition_gate` |
| audit grounding review | `audit_grounding_review` |
| regression fixture rejection | `ai_postdoc_regression_fixture_review` |
| Snapshot 08 authorization gate | `snapshot08_authorization_gate_review` |
| Snapshot 08, if produced | `thesis_trajectory_review`, `audit_grounding_review`, `scholarly_exposition_review`, `reader_facing_exposition_gate`, and `ai_postdoc_regression_fixture_review` |

Artifacts to inspect for each BGS micro-step review:

| review context | required inspected artifacts |
| --- | --- |
| every BGS micro-step | current micro-step contract, current micro-step artifact, `automatic_execution_state.md`, `bgs_benchmark_micro_step_status.md`, this plan, master program, micro-gated workflow subplan, review architecture subplan, regression benchmark subplan, Snapshot 08 authorization subplan, and AI-PostDoc skill spec |
| dependency-sensitive BGS micro-step | all prerequisite accepted micro-step artifacts and their review/response/close records |
| Step 0 literature/foundation review | corpus manifest, citation graph, paper/source access records, PI reading notes, foundation candidate comparison, derivation-unit ledger, and executable/no-run alignment gate |
| MS01-MS06 foundation substrate review | source registry, code registry or precise no-run certificate, selected primary foundation, source equation inventory, notation contract, derivation obligation ledger, anti-padding evidence, and the substrate block gate |
| audit-grounding or exposition review | relevant source/equation/notation/derivation/code artifacts plus the reader-facing exposition or sidecar artifact under review |
| regression fixture review | mandatory failed BGS fixtures and expected rejection labels |
| Snapshot 08 authorization gate review | all BGS prerequisite artifacts, audit/exposition/regression reviews, and `snapshot08_pre_authorization_gate.md` |
| Snapshot 08 review, if produced | Snapshot 08 files, authorization gate, audit sidecars, reader-facing exposition audit, regression fixture rejection, and final dominance/readiness artifacts |

Maximum rounds:

```text
5 rounds per micro-step review loop
```

Valid rejection handling:

```text
Patch the micro-step artifact, prompt, or plan surface named by the valid rejection and rerun the
same micro-step review within the five-round budget.
```

Invalid/no-verdict handling:

```text
Rerun, tighten the prompt, or embed a live inspection transcript in the review prompt within the
five-round budget. A no-verdict or malformed response is not acceptance and is not a stop
certificate by itself.
```

Stop certificates:

```text
claude_hard_veto_after_max_rounds
missing_source_access_precise_blocker
missing_code_access_precise_blocker
build_tooling_blocker_precise
explicit_user_pause
safety_blocker
permission_blocker
forbidden_compute_blocker
snapshot08_authorization_denied
review_unavailable_no_independent_work
```

No fresh PI approval is required for these Claude review loops because the task and this plan
specify the exact command/model, target classes, maximum rounds, inspected artifacts, handling
rules, and stop certificates. This review-loop authorization does not authorize commits, tags,
pushes, installs, clones, destructive commands, private or unusually large downloads, pydsge,
MCMC/HMC/posterior/long likelihood jobs, or explicit PI judgment gates.

Continuation rule:

```text
After one BGS micro-step passes, the next safe BGS micro-step starts automatically until a true
blocker, Snapshot 08 authorization denial, Snapshot 08 completion if authorized, or final
benchmark status report.
```

The agent must not stop with `ready_to_proceed`, `next_safe_frontier_named_only`, or
`governance_done_but_frontier_open` while a safe micro-step remains and the declared review budget
has not been exhausted.

### Snapshot 08 Reviews

If Snapshot 08 is produced, run automatically:

```text
thesis_trajectory_review
audit_grounding_review
scholarly_exposition_review
reader_facing_exposition_gate
ai_postdoc_regression_fixture_review
```

## Stop Certificates

Valid stop certificates:

```text
claude_hard_veto_after_max_rounds
missing_source_access_precise_blocker
missing_code_access_precise_blocker
build_tooling_blocker_precise
explicit_user_pause
safety_blocker
permission_blocker
forbidden_compute_blocker
snapshot08_authorization_denied
review_unavailable_no_independent_work
```

Invalid stops:

```text
ready_to_proceed
next_safe_frontier_named_only
governance_done_but_frontier_open
claude_review_needs_PI_permission
```

## Final Status Report Path

Write:

```text
docs/AIpostdoc/reviews/ai_postdoc_automatic_execution_2026_05_26/final_convergence_report.md
```

It must include:

- files changed;
- consolidated controller verdict;
- automatic execution mode installed where;
- BGS benchmark path status;
- Snapshot 08 authorization verdict;
- Snapshot 08 result if produced;
- review verdicts;
- stop certificate if blocked;
- remaining risks;
- next safe frontier.
