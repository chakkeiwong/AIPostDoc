# Foundation Layer Behavior Reset Memo

Date: 2026-05-23
Workspace: `/home/chakwong/python/DynareMCP`
Track: AI PostDoc / BGS thesis-governance repair

## Purpose

This memo hands off the current AI PostDoc governance problem to a new worker agent. The next agent
should not continue by producing Snapshot 07 or processing more BGS artifacts. The next job is to
create, review, and execute a plan that makes canonical foundation-building an autonomous AI
PostDoc behavior.

## Core Failure

The BGS thesis snapshots repeatedly improved proxy metrics while missing the real scholarly
behavior:

- Snapshot 00 produced a PDF but no material thesis-body progress.
- Snapshot 01 changed the body but regressed against the best prior candidate.
- Snapshot 02 preserved prior material but did not synthesize the corpus.
- Snapshot 04 passed qualitative review but failed blunt quantitative dominance.
- Snapshot 05/06 added artifact-disposition and quantitative substance, but Snapshot 06 still read
  like a logbook of research results rather than a self-contained macro-finance monograph.

The newly diagnosed failure is:

```text
artifact_disposition_without_foundational_model_spine
```

The agent processed and integrated local research artifacts before building the canonical
foundation layer that a junior postdoc would normally build first: closest standard papers, known
models, notation, derivations, baseline executable code, and a project-extension map.

## Correct Behavior

For any scholarly AI PostDoc task, the agent should autonomously do:

```text
literature_and_code_survey
-> choose_closest_canonical_foundation
-> write_self_contained_foundation_latex_chapters
-> derive_notation_and_equations
-> produce_or_cite_executable_baseline_code
-> map_project_specific_variations_to_the_foundation
-> only_then_synthesize_local_artifacts
```

The PI should not need to prompt this. If the user says "continue thesis synthesis" and the
foundation layer is missing, the agent should self-trigger:

```text
foundation_autonomy_interrupt
```

and build the foundation package first.

## Current Governance State

Initial foundation-autonomy language has already been drafted into these files:

- `AGENTS.md`
- `CLAUDE.md`
- `docs/AIpostdoc/design/ai_postdoc_application_design_2026_05_20/thesis_checkpoint_protocol.md`
- `docs/AIpostdoc/learning_notes/ai_postdoc_process_failure_ledger_2026-05-17.md`
- `docs/AIpostdoc/learning_notes/ai_postdoc_remedy_outcome_ledger_2026-05-17.md`
- `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`
- `docs/AIpostdoc/templates/foundation_autonomy_trigger_test.md`

However, those changes have not yet gone through a dedicated plan-review and execution-review loop.
The next worker must treat them as a draft state, audit them, patch as needed, and create the
missing templates/reports.

## Ten Required Governance Items

The next worker must create and execute a plan covering these ten items:

1. Add a generic canonical-foundation rule to `AGENTS.md`.
2. Add a matching reviewer rule to `CLAUDE.md`.
3. Define the required foundation package.
4. Add blunt quantitative foundation coverage gates.
5. Add the autonomous self-trigger rule `foundation_autonomy_interrupt`.
6. Add failure labels:
   - `artifact_disposition_without_foundational_model_spine`
   - `canonical_foundation_coverage_failed`
   - `literature_survey_without_foundation_authorship`
   - `latex_foundation_without_code_alignment`
7. Add a trigger test for vague "continue thesis synthesis" prompts.
8. Add a Claude review target:
   `canonical_foundation_alignment_review`.
9. Update the thesis checkpoint protocol so future snapshots must pass or cite the foundation
   layer.
10. Apply the rule to the BGS next action: the next BGS deliverable is a foundation package, not
    Snapshot 07.

## Foundation Package Defaults

The generic foundation package should require:

```text
foundation_candidate_registry.md
canonical_foundation_choice.md
literature_and_code_evidence.md
notation_contract.md
foundation_chapters.tex
foundation_chapters.pdf
baseline_model.mod or no_mod_foundation_certificate.md
source_latex_code_alignment_matrix.md
project_extension_map.md
foundation_coverage_gate.md
foundation_readiness_audit.md
final_foundation_report.md
```

## Blunt Quantitative Foundation Floors

Default floors to encode:

```text
canonical sources inspected >= 3
code/model sources inspected >= 2, when code is relevant
primary foundation selected = 1
canonical equations/claims explained in LaTeX >= 80%
canonical equations/claims mapped to code >= 70%, or valid no-code/no-run certificate
notation symbols mapped to sources >= 90%
required model/concept blocks covered = 100%
project-specific active claims mapped to foundation >= 80%
```

The next worker may refine these floors, but any weakening must be justified and accepted by
Claude review.

## BGS-Specific Next Foundation Target

For BGS, the next task should search for and select a foundation stack:

- a canonical DSGE/New Keynesian ZLB or occasionally-binding-constraint model;
- closest available Dynare `.mod` or equivalent executable baseline;
- a banking/financial-friction extension paper/code source;
- the BGS QE paper as the project-specific variation, not the baseline.

The BGS foundation package should live under:

```text
docs/AIpostdoc/foundations/bgs_foundation_YYYY_MM_DD/
```

## Claude Review Expectations

Claude must inspect actual modified files and reject if:

- the rule remains BGS-only rather than generic;
- a literature survey alone can pass as a foundation;
- LaTeX foundation chapters are optional;
- executable baseline/code alignment is optional when code is relevant;
- the quantitative floors are absent;
- the trigger test is absent;
- future thesis snapshots can bypass the foundation gate;
- BGS can proceed to Snapshot 07 without a foundation package.

## Worktree Warning

At the time this memo was written, the worktree also contained unrelated dirty files in the
industrial-design thesis-level track and `.codex`. Preserve unrelated work. Do not stage, revert, or
overwrite unrelated dirty files unless the user explicitly asks.

Known unrelated paths at handoff included:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/
docs/AIpostdoc/reviews/industrial_design_thesis_level_execution_2026_05_22/
.codex
```

The next worker should run `git status --short` before editing and stage only files relevant to the
foundation-layer governance task if a commit is later requested.

## Prompt For Next Worker

Use:

```text
docs/AIpostdoc/plans/foundation_layer_governance_worker_prompt_2026_05_23.md
```

The prompt instructs the next worker to create a plan, run Claude plan review, execute the plan,
run Claude execution review, and write a final convergence report. It stops before commit/push.
