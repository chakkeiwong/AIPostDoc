# Claude Review Prompt Round 01

First token must be `ACCEPT`, `REJECT`, or `PROCEDURAL_LIVE_READ_FAILURE`.
No preamble, no insight block, no plan before the verdict.

Target:

```text
bgs_step0_ms01_source_registry_review
```

Repository:

```text
/home/chakwong/python/DynareMCP
```

Review the current BGS MS01 source registry under:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/
```

Required files to inspect:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms01_source_registry_contract.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/canonical_source_registry.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/final_step0_junior_pi_status.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms00b_citation_closure_gate.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms00c_claude_review_rounds/ms00c_round_03_accept.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/primary_benchmark_model_choice.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/derivation_unit_ledger.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/foundation_to_code_alignment.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
AGENTS.md
CLAUDE.md
```

If you cannot inspect the live files, return:

```text
PROCEDURAL_LIVE_READ_FAILURE
Failed reads/tools: ...
```

Do not treat a read/tool failure as a substantive rejection.

Reject unless the live MS01 artifact satisfies all of these:

- source registry rows are tied to accepted PI-style technical reading notes or explicit technical
  inspection artifacts;
- counted rows have exact equations, sections, lines, appendices, or code-alignment IDs, not just
  titles/abstracts/source families;
- `GK2013_IJCB_QE123` remains the selected primary economic foundation;
- BGS is classified as project target/extension, not the primary foundation;
- method papers are classified as method layers only;
- wrong-paper `GK2011_NBER_W15275`, BGG source-quality blocker, and deferred Sims-Wu closure are
  not counted as read/current foundation rows;
- the artifact includes the repaired authority boundary: `Certification scope: local prerequisite
  only`, blocked downstream targets, and required next frontier within MS01-MS06;
- MS01 acceptance cannot be interpreted as literature review, full foundation readiness, model
  reconstruction, foundation prose, thesis progress, Snapshot authorization, empirical execution,
  benchmark completion, or product-capability evidence;
- the full 100-200 unit serious DSGE foundation package remains explicitly non-certified.

This review must not authorize Snapshot 08, thesis prose, pydsge, Dynare execution, posterior,
MCMC/HMC, long likelihood jobs, installs/clones/downloads, commits/pushes, or AI-PostDoc product
capability.

Output if accepted:

```text
ACCEPT
Certification: ...
Remaining non-certifications: ...
Next frontier: MS02_code_registry_or_precise_no_run_certificate
```

Output if rejected:

```text
REJECT
Findings:
- [severity] file:line issue and required patch
```
