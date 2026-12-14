# Claude Review Prompt Round 01

First token must be `ACCEPT`, `REJECT`, or `PROCEDURAL_LIVE_READ_FAILURE`.
No preamble, no insight block, no plan before the verdict.

Target:

```text
bgs_step0_ms03_selected_primary_foundation_review
```

Repository:

```text
/home/chakwong/python/DynareMCP
```

Review the current BGS MS03 selected primary foundation artifact under:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/
```

Required files to inspect:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms03_selected_primary_foundation_contract.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/selected_primary_foundation.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/canonical_source_registry.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/executable_code_registry.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/foundation_candidate_comparison.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/primary_benchmark_model_choice.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms01_source_registry_close.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms02_code_registry_close.md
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

Do not treat read/tool failure as substantive rejection.

Reject unless the live MS03 artifact satisfies all of these:

- exactly one primary foundation is selected;
- the selected primary is `SRC-BGS-001` / `GK2013_IJCB_QE123`, or a stronger source-grounded
  alternative is justified;
- BGS is project target/extension, not primary foundation;
- SW2007 is macro backbone, not sufficient primary;
- GK2011 is lineage, not current primary;
- GI2015/Boehl/Boehl-Strobel are method layers only;
- direct GK2013 executable code absence and no-run certificate remain explicit;
- no composite source-family primary is used;
- MS03 acceptance remains local prerequisite only and cannot be interpreted as source-equation
  inventory, notation contract, derivation ledger, model reconstruction, foundation prose,
  literature review, thesis progress, Snapshot authorization, executable validation, benchmark
  completion, or product-capability evidence;
- the full 100-200 unit serious DSGE foundation package remains non-certified.

Output if accepted:

```text
ACCEPT
Certification: ...
Remaining non-certifications: ...
Next frontier: MS04_source_equation_inventory
```

Output if rejected:

```text
REJECT
Findings:
- [severity] file:line issue and required patch
```
