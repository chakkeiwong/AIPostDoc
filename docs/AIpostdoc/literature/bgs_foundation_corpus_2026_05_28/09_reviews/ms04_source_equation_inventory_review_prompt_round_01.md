# Claude Review Prompt Round 01

First token must be `ACCEPT`, `REJECT`, or `PROCEDURAL_LIVE_READ_FAILURE`.
No preamble, no insight block, no plan before the verdict.

Target:

```text
bgs_step0_ms04_source_equation_inventory_review
```

Repository:

```text
/home/chakwong/python/DynareMCP
```

Review the current BGS MS04 source equation inventory under:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/
```

Required files to inspect:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms04_source_equation_inventory_contract.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/source_equation_inventory.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/selected_primary_foundation.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/canonical_source_registry.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/executable_code_registry.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/derivation_unit_ledger.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms01_source_registry_close.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms02_code_registry_close.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms03_selected_primary_foundation_close.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
AGENTS.md
CLAUDE.md
```

If live file reading fails procedurally, return:

```text
PROCEDURAL_LIVE_READ_FAILURE
Failed reads/tools: ...
```

Reject unless the live MS04 artifact satisfies all of these:

- every current Step 0 derivation unit has a stable `source_equation_id`;
- rows use accepted source IDs from MS01 or accepted code IDs from MS02;
- rows have exact source locations: equations, lines, appendices, or code blocks;
- primary-source GK2013 rows dominate the baseline inventory;
- BGS/SW/GK2011 rows are extension/lineage/project rows, not primary;
- method rows are not treated as economic foundation;
- broad source-family rows are absent;
- displayed-equation permission remains blocked until MS05/MS06/MS06G;
- full 100-200 unit serious DSGE foundation readiness remains explicitly blocked;
- MS04 acceptance remains local prerequisite only and cannot authorize literature review,
  foundation prose, model reconstruction, thesis progress, Snapshot authorization, executable
  validation, benchmark completion, or product capability.

Output if accepted:

```text
ACCEPT
Certification: ...
Remaining non-certifications: ...
Next frontier: MS05_source_grounded_notation_contract
```

Output if rejected:

```text
REJECT
Findings:
- [severity] file:line issue and required patch
```
