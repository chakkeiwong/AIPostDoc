# Claude Review Prompt Round 01

First token must be `ACCEPT`, `REJECT`, or `PROCEDURAL_LIVE_READ_FAILURE`.
No preamble, no insight block, no plan before the verdict.

Target:

```text
bgs_step0_foundation_substrate_block_gate_review
```

Repository:

```text
/home/chakwong/python/DynareMCP
```

Review the current BGS foundation substrate block gate under:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/
```

Required files to inspect:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/foundation_substrate_block_gate_contract.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/foundation_substrate_block_gate.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/canonical_source_registry.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/executable_code_registry.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/selected_primary_foundation.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/source_equation_inventory.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/source_grounded_notation_contract.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/derivation_obligation_ledger.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms01_source_registry_close.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms02_code_registry_close.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms03_selected_primary_foundation_close.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms04_source_equation_inventory_close.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms05_source_grounded_notation_contract_close.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms06_derivation_obligation_ledger_close.md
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

Accept the gate only if it correctly BLOCKS. Reject if it returns or implies
`FULL_FOUNDATION_SUBSTRATE_ACCEPTED`.

Reject unless the live gate satisfies all of these:

- it inspects all MS01-MS06 accepted local prerequisite artifacts;
- it explicitly does not return `FULL_FOUNDATION_SUBSTRATE_ACCEPTED`;
- it records a precise bounded insufficiency certificate;
- it states 68/100 minimum serious-foundation scale and 28/68 derivation-ready rows as blockers;
- it blocks downstream literature review, foundation prose, model reconstruction, thesis progress,
  Snapshot authorization, executable validation, benchmark completion, and product capability;
- it blocks source-registry substitution, Step 0 overclaim, local-pass aggregation, equation
  padding, narrow-Claude-review overclaim, static/no-run executable-validation substitution, and
  method-row-as-economic-foundation substitution;
- it names the next safe frontier as MS04-MS06 delta expansion to 100-200 source-grounded
  non-padding units.

Output if accepted:

```text
ACCEPT
Certification: blocked gate is correctly enforced; no downstream progress authorized.
Remaining non-certifications: ...
Next frontier: MS04_MS06_DELTA_EXPANSION_TO_100_200_SOURCE_GROUNDED_NON_PADDING_UNITS
```

Output if rejected:

```text
REJECT
Findings:
- [severity] file:line issue and required patch
```
