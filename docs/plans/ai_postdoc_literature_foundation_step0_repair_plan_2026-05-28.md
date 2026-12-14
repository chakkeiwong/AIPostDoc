# AI-PostDoc Literature Foundation Step 0 Repair Plan

Date: 2026-05-28
Workspace: `/home/chakwong/python/DynareMCP`
Status: plan candidate pending Claude review
Target class: `ai_postdoc_literature_foundation_step0_plan_review`

## Objective-Output Contract

Goal: repair the AI-PostDoc master program so an agent cannot again pass
`literature review`, `foundation`, `source registry`, or thesis-readiness controls without first
building a durable paper repository, technically reading the relevant DSGE papers, deriving a
substantial benchmark model, and producing a reader-facing DSGE foundation/literature layer.

This task is governance/controller repair only. It does not download papers, write thesis prose,
create Snapshot 08, run pydsge, run MCMC/HMC/posterior/long likelihood jobs, clone packages, or
install dependencies.

Contracted outputs:

- this repair plan;
- a skeptical pre-execution plan audit;
- Claude plan-review records, looping to convergence or five rounds;
- patched controller/governance/skill/template files after plan acceptance;
- Claude execution-review records, looping to convergence or five rounds;
- a final critical loophole audit.

The next real scholarly execution frontier after this repair is a paper-corpus construction task.
That later task must download or register the durable literature corpus and read the papers. This
repair installs the gates that make that later work mandatory.

## Failure Being Repaired

The previous controller let the agent satisfy literature/foundation controls by producing source
registries, equation anchors, derivation-obligation ledgers, review files, and narrow acceptance
labels. Snapshot 08 still lacked a real DSGE introduction and literature review. The failure label
for that mode is:

```text
literature_control_without_literature_review
```

The repair must block these shortcuts:

- treating paper titles, abstracts, or bibliographic metadata as literature review;
- treating selected equations as evidence that a paper was read;
- treating source registry acceptance as foundation/literature acceptance;
- producing 100-200 equations by padding rather than derivation;
- avoiding cited papers and appendices;
- skipping executable or code/no-run alignment;
- letting a narrow Claude review target certify thesis/foundation progress.

## New Mandatory Scholarly Controller Order

Replace the first scholarly controller sequence with:

```text
durable_literature_and_foundation_corpus_gate
-> citation_closure_gate
-> PI_style_technical_reading_notes_gate
-> foundation_candidate_comparison_gate
-> primary_benchmark_model_choice_gate
-> derivation_based_baseline_model_gate
-> executable_or_no_run_alignment_gate
-> only then source registry / thesis synthesis
```

The existing source registry remains useful, but it becomes downstream of the durable corpus and
technical reading gates. A source registry can organize already-read material; it cannot certify
that literature review happened.

## Required Repository Layout

Every serious scholarly lane must create a durable corpus directory before source registry,
foundation prose, or thesis synthesis:

```text
docs/AIpostdoc/literature/<case_or_paper>_foundation_corpus_<date>/
  README.md
  corpus_manifest.jsonl
  citation_graph.md
  00_seed_papers/
  01_primary_foundation_candidates/
  02_citation_closure/
  03_code_and_replication_sources/
  04_text_extracts/
  05_pi_reading_notes/
  06_equation_inventory/
  07_derivation_notes/
  08_foundation_model/
  09_reviews/
```

Each paper/source manifest row must include:

```text
source_id
title
authors
year
doi_or_url
local_path_or_stable_access_record
sha256_or_access_hash_status
source_role
cited_by_source_ids
cites_source_ids_when_relevant
technical_sections_required
appendices_required
reading_status
reading_note_path
equation_inventory_path
code_or_replication_status
foundation_relevance
exclusion_or_blocker_if_not_used
```

## Bounded Citation Closure

The literature corpus must include a bounded citation graph:

```text
depth 0: seed project paper or project corpus;
depth 1: all technically relevant foundation, solution-method, policy-mechanism, and code papers
         cited by the seed or primary foundation candidates;
depth 2: only sources needed to justify imported equations, primitives, solution methods,
         OBC/ZLB/QE mechanisms, estimation/inference blocks, or executable baseline code.
```

Skipping a cited paper is allowed only with a row-level reason:

```text
irrelevant_after_technical_triage
duplicate_or_superseded
background_only_not_model_bearing
unavailable_with_access_attempt_record
permission_blocked
deferred_not_needed_for_current_foundation
```

A missing citation graph fails closed as:

```text
citation_closure_missing
```

## PI-Style Technical Reading Notes Gate

A paper cannot count as read unless its note covers, at minimum:

```text
research_question
model_primitives
household_block
firm_or_intermediary_block
policy_block
constraints_and_timing
state_variables_and_controls
shock_processes
solution_or_inference_method
main_equations_read
appendix_equations_read_or_not_applicable
what_the_paper_claims_or_proves
what_follows_by_derivation_for_this_project
what_remains_empirical_or_unchecked
mapping_to_project_or_foundation
code_or_replication_evidence
open_questions_or_blockers
```

Paper-level summaries, abstracts, introductions, conclusions, and generic source-family summaries
do not satisfy this gate. Equation anchors without the above note fail as:

```text
paper_reading_not_technical
```

## Foundation Candidate And Benchmark Model Gates

Before source registry, foundation prose, or thesis synthesis, the agent must compare candidate
foundation papers/models and select exactly one primary benchmark model. The comparison must state:

- closest canonical paper(s);
- closest available executable code, preferably `.mod` or equivalent model code;
- what the benchmark excludes relative to the project;
- why the selected primary model is more suitable than rejected candidates;
- how project-specific mechanisms will later enter as extensions or gaps.

The primary benchmark model cannot be a composite. Other papers may be extension foundations, not
co-primary foundations.

The derivation-based baseline model gate requires a foundation package with:

```text
foundation_model.tex
foundation_derivation_notes.md
source_equation_inventory.md
derivation_unit_ledger.md
foundation_to_code_alignment.md
baseline_model.mod or executable_baseline_code/ or precise_no_code_no_run_certificate.md
reader_facing_foundation_review.md
```

The first benchmark must be a baseline model before project-specific extensions. If no derived
baseline model exists, use:

```text
foundation_model_not_derived
```

If the benchmark is too thin to support downstream project work, use:

```text
benchmark_model_too_thin_for_downstream_work
```

## 100-200 Displayed Equation/Derivation Unit Target

For serious DSGE foundation work, the default target is normally:

```text
100-200 displayed source-grounded equation/derivation units
```

The units may be distributed across foundation model, derivation notes, source equation inventory,
alignment appendices, and technical appendix. They do not all need to appear in reader-facing main
prose.

Every counted unit must have:

```text
unit_id
source_id
source_equation_id_or_exact_location
display_location
derivation_role
notation_ids
derivation_status
code_alignment_id_or_no_code_reason
why_this_unit_is_needed
not_padding_verdict
```

Valid roles:

```text
benchmark_primitive
first_order_condition
constraint_or_budget_identity
equilibrium_condition
policy_rule
shock_process
measurement_or_observation_equation
solution_method_condition
estimation_or_likelihood_component
extension_mapping
code_alignment_witness
transformation_or_normalization
```

Padding fails as:

```text
equation_count_padding_without_derivation_value
```

A corpus-justified exception may allow fewer than 100 units only if a review explicitly says the
source corpus is thin and the artifact must not claim full foundation readiness or thesis progress.

## Executable Or No-Run Alignment Gate

When code is relevant, the baseline model must map to executable code or a precise no-code/no-run
certificate. The alignment artifact must name:

- code source IDs;
- inspected code blocks or model files;
- equation-to-code mappings;
- timing/index conventions;
- parameter naming;
- known non-equivalences;
- whether the code was run, not run, or cannot be run;
- blockers and next executable diagnostics.

A missing alignment blocks progress as:

```text
latex_foundation_without_code_alignment
```

## Review Targets

Plan review target:

```text
ai_postdoc_literature_foundation_step0_plan_review
```

Execution review target:

```text
ai_postdoc_literature_foundation_step0_execution_review
```

Both review loops are automatic internal validation steps with:

```text
exact command/model: claude -p --model claude-opus-4-7 --effort max '<review prompt>'
maximum rounds: 5 per review class
valid rejection handling: patch the plan or execution surface and rerun
invalid/no-verdict handling: rerun, tighten prompt, or embed inspection transcript
stop certificates: claude_hard_veto_after_max_rounds, review_unavailable_no_independent_work,
                   permission_blocker, safety_blocker, objective_conflict
```

Claude must reject unless the plan/execution closes loopholes where an agent can:

- treat paper titles or abstracts as literature review;
- treat equation anchors as reading;
- use source registry as a substitute for PI reading notes;
- produce 100-200 equations by padding rather than derivation;
- avoid downloading cited papers in the later corpus task;
- avoid reading appendices;
- skip executable/code alignment;
- claim thesis progress from governance artifacts;
- pass because Claude reviewed a narrow target class.

Plan acceptance does not certify execution, literature progress, thesis progress, or product
capability. Execution acceptance certifies only that the controller repair was installed.

## Files To Patch After Plan Acceptance

Patch only these governance/controller files and templates unless Claude review identifies a
material bypass surface:

```text
AGENTS.md
CLAUDE.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_automatic_thesis_generation_execution_plan_2026-05-26.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
docs/AIpostdoc/templates/literature_foundation_corpus_gate_template.md
docs/AIpostdoc/templates/pi_technical_reading_note_template.md
docs/AIpostdoc/templates/derivation_unit_ledger_template.md
docs/AIpostdoc/templates/literature_foundation_step0_review_template.md
```

## Skeptical Pre-Execution Audit

Baseline audit result: the plan is executable and answers the stated task only if it remains
governance/controller-only and does not begin paper downloads or thesis writing.

| risk | audit verdict | plan response |
| --- | --- | --- |
| wrong baseline | pass | Baseline is the failed controller that let source/equation substrate substitute for literature review. |
| proxy metrics promoted | pass with guard | 100-200 units are not a pass criterion by count alone; each unit needs derivation value and anti-padding verdict. |
| missing stop conditions | pass | Plan and execution review loops have max five rounds and explicit stop certificates. |
| unfair comparison | pass | Repair is evaluated against known failure modes, not against file-count completion. |
| hidden assumptions | pass with guard | Durable downloads are required in later corpus execution, not this task; stable access records are allowed only when local PDF is blocked. |
| stale context | pass | Reset memo and current master/subplans were read before this plan. |
| artifacts would not answer question | pass | Planned patches alter the control surfaces that allowed the literature-review loophole. |
| narrow Claude review target | pass with guard | Plan and execution review targets must inspect all patched approval surfaces and deny thesis/literature progress claims. |
| paper titles as review | pass | PI reading-note fields and failure label block this. |
| equation anchors as reading | pass | Reading notes require model primitives, solution/inference, appendix inspection, and claims/proofs mapping. |
| source registry substitute | pass | Source registry is downstream of corpus and reading gates. |
| equation padding | pass | Derivation-unit ledger requires role, necessity, code/source linkage, and not-padding verdict. |
| avoided appendices | pass | Reading notes require appendix-equation status or not-applicable reason. |
| skipped code alignment | pass | Executable/no-run alignment gate blocks progress when code is relevant. |

Material flaw found: none for this governance-only repair. Execution begins only after
`ai_postdoc_literature_foundation_step0_plan_review` accepts.

## Execution Loop

1. Write this plan and skeptical audit.
2. Run Claude plan review.
3. If valid `REJECT`, patch plan and rerun up to five rounds.
4. If `ACCEPT`, patch the listed control files and templates.
5. Run Claude execution review.
6. If valid `REJECT`, patch execution surfaces and rerun up to five rounds.
7. Write final critical loophole audit.

## Final Loophole Audit Questions

The final audit must answer:

1. Can an agent still get away with no proper literature review?
2. Can an agent still get away with only equation anchors?
3. Can an agent still get away with a thin baseline model?
4. Can an agent pad equations to hit 100-200 without derivational value?
5. Can a narrow Claude review target falsely certify thesis progress?
6. What exact gate now blocks each failure?
