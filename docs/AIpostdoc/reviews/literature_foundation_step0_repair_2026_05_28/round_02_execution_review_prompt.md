# Claude Execution Review Prompt: Literature Foundation Step 0 Repair Round 02

Your first line must be exactly one of:

```text
ACCEPT
```

or

```text
REJECT
```

No preamble. If uncertain, return `REJECT`.

Target class:

```text
ai_postdoc_literature_foundation_step0_execution_review
```

Round 01 was invalid due to a tool-read error. This prompt embeds a live inspection transcript.

## Patched High-Level Controller Evidence

`AGENTS.md` now contains:

```text
For AI-PostDoc scholarly synthesis, thesis, monograph, DSGE/model-reconstruction, paper-analysis,
or research-salvage tasks, the first scholarly step is not a source registry. The first scholarly
step is a durable literature and foundation corpus gate. No source registry, foundation prose,
benchmark path, thesis snapshot, readiness report, or approval surface may certify literature,
foundation, benchmark, thesis, or product progress until the following gates pass:

durable_literature_and_foundation_corpus_gate
-> citation_closure_gate
-> PI_style_technical_reading_notes_gate
-> foundation_candidate_comparison_gate
-> primary_benchmark_model_choice_gate
-> derivation_based_baseline_model_gate
-> executable_or_no_run_alignment_gate
-> only then source registry / foundation prose / thesis synthesis
```

`AGENTS.md` also requires the corpus layout, paper/source row fields, bounded citation closure,
PI-style technical reading notes, the 100-200 displayed equation/derivation-unit target with
anti-padding verdicts, executable/no-run alignment, and these blocking labels:

```text
paper_repository_missing
citation_closure_missing
paper_reading_not_technical
literature_control_without_literature_review
equation_count_padding_without_derivation_value
foundation_model_not_derived
source_registry_substituted_for_literature_review
benchmark_model_too_thin_for_downstream_work
```

`AGENTS.md` updates the default AI-PostDoc controller to start with:

```text
durable literature and foundation corpus gate
-> citation closure gate
-> PI-style technical reading notes gate
-> foundation candidate comparison gate
-> primary benchmark model choice gate
-> derivation-based baseline model gate
-> executable or no-run alignment gate
-> source registry
```

`CLAUDE.md` now requires reviewers to reject literature/foundation/benchmark/thesis progress
claims unless the live artifact enforces the same Step 0 order. It adds review targets:

```text
ai_postdoc_literature_foundation_step0_plan_review
ai_postdoc_literature_foundation_step0_execution_review
literature_foundation_corpus_gate_review
PI_style_technical_reading_notes_review
derivation_based_baseline_model_review
equation_derivation_unit_anti_padding_review
```

and tells reviewers to reject source-registry substitution, abstract/title reading, equation
anchors as reading, missing model-bearing citations/appendices, composite or missing primary
benchmark, non-derived baseline, missing code/no-run alignment, padding of the 100-200 unit target,
and governance compliance overclaims.

## Patched Master/Subplan Evidence

`docs/plans/ai_postdoc_master_program_2026-05-25.md` now lists non-progress labels:

```text
paper_repository_missing
citation_closure_missing
paper_reading_not_technical
literature_control_without_literature_review
source_registry_substituted_for_literature_review
equation_count_padding_without_derivation_value
foundation_model_not_derived
benchmark_model_too_thin_for_downstream_work
```

It changes controller stages so Stage 1 is durable literature/foundation corpus, Stage 2 is
PI-style technical reading, Stage 3 is foundation benchmark gate, and later stages inherit Step 0.
It states:

```text
Source registry, code registry, foundation prose, benchmark status, Snapshot 08 authorization, and
thesis synthesis are non-authoritative if this Step 0 gate is missing or failed.
```

Product-capability acceptance now requires:

```text
BGS and clean canonical benchmark status recorded after their Step 0 literature/foundation gates;
actual unseen-paper benchmark execution package with Step 0 corpus, PI-style reading notes,
derivation-based benchmark model or precise blocker, executable/no-run alignment, and a verdict.
```

`docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md` now inserts:

```text
MS00A durable literature and foundation corpus
MS00B citation closure
MS00C PI-style technical reading notes
MS00D foundation candidate comparison
MS00E derivation-based baseline model
MS00F executable or no-run alignment
MS01 source registry downstream of MS00
```

It states that if MS00A-MS00F have not passed, MS01 and later artifacts are only
non-authoritative planning scaffolds and cannot certify progress.

`docs/plans/ai_postdoc_automatic_thesis_generation_execution_plan_2026-05-26.md` adds BGS Step 0
artifacts:

```text
bgs_literature_foundation_corpus_gate.md
bgs_citation_closure_gate.md
bgs_pi_technical_reading_notes_gate.md
bgs_foundation_candidate_comparison.md
bgs_primary_benchmark_model_choice.md
bgs_derivation_based_baseline_model_gate.md
bgs_executable_or_no_run_alignment_gate.md
```

It adds Snapshot 08 blockers:

```text
BLOCKED_PENDING_DURABLE_LITERATURE_CORPUS
BLOCKED_PENDING_CITATION_CLOSURE
BLOCKED_PENDING_PI_TECHNICAL_READING_NOTES
BLOCKED_PENDING_FOUNDATION_CANDIDATE_COMPARISON
BLOCKED_PENDING_PRIMARY_BENCHMARK_MODEL_CHOICE
BLOCKED_PENDING_DERIVATION_BASED_BASELINE_MODEL
BLOCKED_PENDING_EXECUTABLE_OR_NO_RUN_ALIGNMENT
```

It maps BGS Step 0 micro-steps to review targets:

```text
durable literature and foundation corpus gate -> literature_foundation_corpus_gate_review
citation closure gate -> literature_foundation_corpus_gate_review
PI-style technical reading notes -> PI_style_technical_reading_notes_review
foundation candidate comparison -> bgs_benchmark_micro_step_review
primary benchmark model choice -> bgs_benchmark_micro_step_review
derivation-based baseline model gate -> derivation_based_baseline_model_review and
  equation_derivation_unit_anti_padding_review
executable or no-run alignment gate -> bgs_benchmark_micro_step_review or audit_grounding_review
```

## Patched Skill Evidence

`docs/AIpostdoc/skills/ai_postdoc/SKILL.md` now starts required workflow with:

```text
durable literature and foundation corpus gate
-> citation closure gate
-> PI-style technical reading notes gate
-> foundation candidate comparison gate
-> primary benchmark model choice gate
-> derivation-based baseline model gate
-> executable or no-run alignment gate
-> source registry
```

It states:

```text
The source registry is not evidence that literature review happened. It is only an organizer for
papers and technical sections already made durable and read through the Step 0 corpus and PI-style
reading gates.
```

It adds Snapshot 08 authorization requirements for durable corpus, citation closure, technical
reading, foundation comparison, primary benchmark choice, derivation baseline, and executable/no-run
alignment.

It adds unseen-paper product-capability requirements for durable corpus, bounded citation closure,
PI reading notes, derivation-based benchmark model or blocker, executable/no-run alignment, and
verdict.

## Patched Template Evidence

`docs/AIpostdoc/templates/literature_foundation_corpus_gate_template.md` requires corpus layout:

```text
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

It requires every source row to include:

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

It requires depth-0/depth-1/depth-2 citation closure and row-level skip reasons.

`docs/AIpostdoc/templates/pi_technical_reading_note_template.md` requires:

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

and rejects title/abstract/intro/conclusion/bibliography only, paper-family summary, selected
equation anchors without surrounding model argument, missing appendix status, missing
solution/inference inspection, and no claims/derivation/unchecked separation.

`docs/AIpostdoc/templates/derivation_unit_ledger_template.md` requires unit columns:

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

with `BLOCK_PADDING_NO_DERIVATION_VALUE`, `foundation_model_not_derived`, and
`benchmark_model_too_thin_for_downstream_work` blockers.

`docs/AIpostdoc/templates/literature_foundation_step0_review_template.md` requires LF00-LF10 checks
for source-registry downstream, durable corpus, manifest access/hash status, citation closure,
PI-style reading, source registry non-substitution, primary benchmark, derived baseline,
anti-padding target, executable/code alignment, and no overclaiming.

## Review Task

Return `ACCEPT` only if this execution closes the Step 0 loopholes. Return `REJECT` if any material
approval surface still lets literature/foundation/benchmark/thesis progress pass without the Step
0 gates, or if any required template field is missing.

Acceptance certifies only controller repair installation. It does not certify paper downloads,
paper reading, foundation quality, thesis progress, Snapshot 08 authorization, executable
correctness, posterior validity, or AI-PostDoc product capability.

If `REJECT`, give exact patch instructions.
