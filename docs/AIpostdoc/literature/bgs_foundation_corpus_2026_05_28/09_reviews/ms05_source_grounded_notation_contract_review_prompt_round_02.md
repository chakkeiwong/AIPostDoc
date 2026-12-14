# Claude Review Prompt Round 02

First token must be `ACCEPT`, `REJECT`, or `PROCEDURAL_LIVE_READ_FAILURE`.
No preamble, no insight block, no plan before the verdict.

Target:

```text
bgs_step0_ms05_source_grounded_notation_contract_review
```

Repository:

```text
/home/chakwong/python/DynareMCP
```

Review the patched BGS MS05 source-grounded notation contract under:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/
```

Required files to inspect:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms05_source_grounded_notation_contract_contract.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/source_grounded_notation_contract.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/source_equation_inventory.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms05_source_grounded_notation_contract_round_01_reject.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/selected_primary_foundation.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/canonical_source_registry.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/executable_code_registry.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms01_source_registry_close.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms02_code_registry_close.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms03_selected_primary_foundation_close.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms04_source_equation_inventory_close.md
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

Reject unless the live MS05 artifact satisfies all of these:

- every notation token used by the current MS04 inventory has a stable `notation_id`;
- rows use accepted source IDs from MS01 or accepted code IDs from MS02;
- every row points to source-equation IDs or exact source/code locations;
- primary GK2013 notation is separated from SW/BGS extension notation and method notation;
- ambiguous symbols, including `A/B/C/G/I/K/L/Pi/phi/ZLB`, are explicitly disambiguated before
  displayed-equation use;
- method/procedure notation cannot be counted as economic foundation notation;
- displayed-equation permission remains blocked until MS06 and accepted
  `foundation_substrate_block_gate`;
- full 100-200-unit serious DSGE foundation readiness remains explicitly blocked;
- MS05 acceptance remains local prerequisite only and cannot authorize literature review,
  foundation prose, model reconstruction, thesis progress, Snapshot authorization, executable
  validation, benchmark completion, or product capability.

Output if accepted:

```text
ACCEPT
Certification: ...
Remaining non-certifications: ...
Next frontier: MS06_derivation_obligation_ledger
```

Output if rejected:

```text
REJECT
Findings:
- [severity] file:line issue and required patch
```
