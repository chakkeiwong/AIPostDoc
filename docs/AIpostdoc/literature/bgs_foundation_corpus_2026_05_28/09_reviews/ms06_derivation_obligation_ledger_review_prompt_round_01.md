# Claude Review Prompt Round 01

First token must be `ACCEPT`, `REJECT`, or `PROCEDURAL_LIVE_READ_FAILURE`.
No preamble, no insight block, no plan before the verdict.

Target:

```text
bgs_step0_ms06_derivation_obligation_ledger_review
```

Repository:

```text
/home/chakwong/python/DynareMCP
```

Review the current BGS MS06 derivation obligation ledger under:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/
```

Required files to inspect:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms06_derivation_obligation_ledger_contract.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/derivation_obligation_ledger.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/source_grounded_notation_contract.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/source_equation_inventory.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/derivation_unit_ledger.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/foundation_derivation_notes.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/executable_code_registry.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms01_source_registry_close.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms02_code_registry_close.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms03_selected_primary_foundation_close.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms04_source_equation_inventory_close.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms05_source_grounded_notation_contract_close.md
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

Reject unless the live MS06 artifact satisfies all of these:

- every current MS04 source-equation row has a stable `derivation_obligation_id`;
- every obligation links to accepted source-equation and notation substrate;
- current status distinguishes derived, summarized, extension mapping, method/no-run,
  source-argument, and blocked executable rows;
- summarized, extension, method, source-argument, or no-run rows cannot be promoted to primary
  reader-facing derivations;
- anti-padding verdicts are present for all counted rows;
- displayed-equation permission remains blocked until accepted `foundation_substrate_block_gate`
  and later audit/exposition reviews;
- full 100-200-unit serious DSGE foundation readiness remains explicitly blocked;
- MS06 acceptance remains local prerequisite only and cannot authorize literature review,
  foundation prose, model reconstruction, thesis progress, Snapshot authorization, executable
  validation, benchmark completion, or product capability.

Output if accepted:

```text
ACCEPT
Certification: ...
Remaining non-certifications: ...
Next frontier: foundation_substrate_block_gate
```

Output if rejected:

```text
REJECT
Findings:
- [severity] file:line issue and required patch
```
