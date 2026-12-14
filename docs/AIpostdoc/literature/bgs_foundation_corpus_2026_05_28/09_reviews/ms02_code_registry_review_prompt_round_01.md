# Claude Review Prompt Round 01

First token must be `ACCEPT`, `REJECT`, or `PROCEDURAL_LIVE_READ_FAILURE`.
No preamble, no insight block, no plan before the verdict.

Target:

```text
bgs_step0_ms02_code_registry_review
```

Repository:

```text
/home/chakwong/python/DynareMCP
```

Review the current BGS MS02 code registry/no-run certificate under:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/
```

Required files to inspect:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms02_code_registry_contract.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/executable_code_registry.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/canonical_source_registry.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms01_source_registry_close.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/foundation_to_code_alignment.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/projectlib_qe_bgs_readme.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/projectlib_bgs_estimation_script_raw.py
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
AGENTS.md
CLAUDE.md
```

If you cannot inspect live files, return:

```text
PROCEDURAL_LIVE_READ_FAILURE
Failed reads/tools: ...
```

Do not treat a read/tool failure as substantive rejection.

Reject unless the live MS02 artifact satisfies all of these:

- code/model source rows have stable `code_source_id`s and exact inspected files or blocks;
- BGS YAML/script/readme/data are classified as project-variation witnesses, not canonical GK2013
  executable code;
- direct GK2013 executable code absence is explicit;
- no-run certificate precisely identifies forbidden pydsge/posterior/MCMC/HMC/long likelihood
  paths, installs/clones/download blockers, and large exact-replication file blockers;
- Dynare/OccBin example is method comparator only;
- no install, clone, download, pydsge, Dynare, posterior, MCMC/HMC, likelihood, or long run is
  authorized;
- MS02 acceptance cannot be interpreted as executable validation, literature review, full
  foundation readiness, model reconstruction, foundation prose, thesis progress, Snapshot
  authorization, benchmark completion, or product capability;
- the full 100-200 unit serious DSGE foundation package remains non-certified.

Output if accepted:

```text
ACCEPT
Certification: ...
Remaining non-certifications: ...
Next frontier: MS03_selected_primary_foundation
```

Output if rejected:

```text
REJECT
Findings:
- [severity] file:line issue and required patch
```
