# Claude Plan Review Prompt: Literature Foundation Step 0 Repair Round 03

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
ai_postdoc_literature_foundation_step0_plan_review
```

Round 01 and round 02 were invalid because they returned no top-level verdict. Round 02 also
reported an artifact-read/tool issue. This prompt embeds a live inspection transcript so you can
return a verdict without additional file reads.

## Live Inspection Transcript

The current master controller still starts with later-stage substrate:

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md:
Controller Stages include objective lock, controller installation, benchmark setup,
micro-gated substrate, reader-facing foundation, audit grounding, thesis authorization, thesis
synthesis, product evaluation.
```

The current micro-gated workflow still starts at source registry:

```text
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md:
MS01 | source registry | canonical_source_registry.md | inspected technical locations, not paper titles
MS02 | code registry
MS03 | primary foundation choice
...
```

The current AI-PostDoc skill still starts at source registry:

```text
docs/AIpostdoc/skills/ai_postdoc/SKILL.md:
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

The current AGENTS controller text also starts at source registry:

```text
AGENTS.md:
The default AI-PostDoc controller is:
source registry
-> code registry
-> primary foundation choice
...
```

The repair plan says its goal is:

```text
repair the AI-PostDoc master program so an agent cannot again pass `literature review`,
`foundation`, `source registry`, or thesis-readiness controls without first building a durable paper
repository, technically reading the relevant DSGE papers, deriving a substantial benchmark model,
and producing a reader-facing DSGE foundation/literature layer.
```

The repair plan says this task is governance/controller repair only:

```text
It does not download papers, write thesis prose, create Snapshot 08, run pydsge, run
MCMC/HMC/posterior/long likelihood jobs, clone packages, or install dependencies.
```

The repair plan states the failure label:

```text
literature_control_without_literature_review
```

The repair plan installs this mandatory order:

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

The repair plan requires this corpus layout:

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

The repair plan requires each paper/source row to include:

```text
source_id, title, authors, year, doi_or_url, local_path_or_stable_access_record,
sha256_or_access_hash_status, source_role, cited_by_source_ids, cites_source_ids_when_relevant,
technical_sections_required, appendices_required, reading_status, reading_note_path,
equation_inventory_path, code_or_replication_status, foundation_relevance,
exclusion_or_blocker_if_not_used
```

The repair plan defines bounded citation closure:

```text
depth 0: seed project paper or project corpus;
depth 1: all technically relevant foundation, solution-method, policy-mechanism, and code papers
         cited by the seed or primary foundation candidates;
depth 2: only sources needed to justify imported equations, primitives, solution methods,
         OBC/ZLB/QE mechanisms, estimation/inference blocks, or executable baseline code.
```

The repair plan requires PI-style reading notes with:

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

The repair plan says:

```text
Paper-level summaries, abstracts, introductions, conclusions, and generic source-family summaries
do not satisfy this gate. Equation anchors without the above note fail as:
paper_reading_not_technical
```

The repair plan requires foundation comparison and primary benchmark choice:

```text
Before source registry, foundation prose, or thesis synthesis, the agent must compare candidate
foundation papers/models and select exactly one primary benchmark model.
The primary benchmark model cannot be a composite.
```

The repair plan requires a derivation-based baseline model package:

```text
foundation_model.tex
foundation_derivation_notes.md
source_equation_inventory.md
derivation_unit_ledger.md
foundation_to_code_alignment.md
baseline_model.mod or executable_baseline_code/ or precise_no_code_no_run_certificate.md
reader_facing_foundation_review.md
```

The repair plan defines the target scale and anti-padding gate:

```text
100-200 displayed source-grounded equation/derivation units
```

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

Padding fails as:

```text
equation_count_padding_without_derivation_value
```

The repair plan requires executable/no-run alignment:

```text
When code is relevant, the baseline model must map to executable code or a precise no-code/no-run
certificate.
```

The repair plan specifies review loops:

```text
Plan review target: ai_postdoc_literature_foundation_step0_plan_review
Execution review target: ai_postdoc_literature_foundation_step0_execution_review
exact command/model: claude -p --model claude-opus-4-7 --effort max '<review prompt>'
maximum rounds: 5 per review class
valid rejection handling: patch the plan or execution surface and rerun
invalid/no-verdict handling: rerun, tighten prompt, or embed inspection transcript
stop certificates: claude_hard_veto_after_max_rounds, review_unavailable_no_independent_work,
                   permission_blocker, safety_blocker, objective_conflict
```

The repair plan lists exact files to patch after plan acceptance:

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

The skeptical plan audit gives `PASS_FOR_PLAN_REVIEW` and explicitly audits these loopholes:

```text
paper titles or abstracts as literature review
equation anchors as reading
source registry as substitute for PI reading notes
100-200 equation padding
avoiding cited papers
avoiding appendices
skipping executable/code alignment
claiming thesis progress from governance artifacts
narrow Claude target-class transfer
```

The Decision Kernel record validates locally with accepted=true and selects the branch:

```text
A_install_step0_gate_then_review
```

## Review Question

Does this plan, if executed as written, provide a sufficient governance/controller repair plan?

Reject if the plan is missing a material requirement for the repair. Accept only if the plan is
fit to execute and any remaining issues can be checked during execution review.

Acceptance certifies only plan fitness. It does not certify execution, paper download, paper
reading, foundation quality, thesis progress, or product capability.

If `REJECT`, give the smallest material gaps and exact patch instructions.

If `ACCEPT`, list execution-review risks to check after patching.
