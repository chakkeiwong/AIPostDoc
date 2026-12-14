# Claude Review Prompt Round 02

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

Round 01 was procedural only: Claude reported `Read` failed because of an invalid `pages`
parameter. Do not treat that as substantive rejection. This rerun includes a local inspection
transcript from Codex plus the live file paths.

Live files to inspect when possible:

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

Local inspection transcript:

```text
executable_code_registry.md authority boundary says:
Certification scope: local prerequisite only.
Blocked downstream targets: literature-review prose, foundation prose, model reconstruction,
thesis synthesis, Snapshot authorization, benchmark-completion claims, product-capability claims.
Required next frontier: continue within MS01-MS06 substrate block.

executable_code_registry.md no-run certificate:
certificate_id NO_RUN_BGS_MS02_2026_05_30.
No executable run because user constraints forbid pydsge, MCMC/HMC/posterior, long likelihood jobs,
installs, and clones. Exact BGS replication requires package installs and large output files.
Local/static code inspected: bgs_rnk_exo.yaml, projectlib_bgs_estimation_script_raw.py,
projectlib_qe_bgs_readme.md, dynare_occbin_example.mod, occbin_toolkit_page.html, stable GitHub
HTML access records. Private/large blockers: bgs_final0_meta.npz, bgs_final0_res.npz,
bgs_final0_sampler.h5 were not downloaded. Forbidden paths: imports pydsge/grgrlib/emcwrap,
DSGE.read, prep_estim, posterior sampling via mod.mcmc, posterior parameter retrieval, shock
extraction, summary. Next unblocker is separate PI-authorized executable replication plan.

Code rows:
CODE-BGS-001 BGS YAML = project_variation_local_witness_not_primary_canonical_code; cited_not_run.
CODE-BGS-002 projectlib readme = replication docs and no-run blocker; cited_not_run.
CODE-BGS-003 estimation script = project variation replication script; blocked_no_run_forbidden_posterior_path.
CODE-BGS-004 Dynare OccBin example = extension external method code; method comparator only.
CODE-BGS-005 OccBin toolkit page = stable access record, not code run.
CODE-BGS-006 projectlib repo listing = stable access record, no clone.
CODE-BGS-007 BGS_est_data.csv = data witness, not transformed or used.

Inspected code blocks:
CB-BGS-001 YAML variables and constrained-rate declaration.
CB-BGS-002 YAML macro/production/investment/price/wage blocks.
CB-BGS-003 YAML bank net worth/shadow value/return/leverage/spread blocks.
CB-BGS-004 YAML long-bond/fiscal/QE market-clearing/scaling/rules.
CB-BGS-005 YAML observables and shock covariance/calibration blocks.
CB-BGS-006 readme package/install section and large exact-replication file list.
CB-BGS-007 script model/data load, ELB adjustment, prep_estim, covariance setup.
CB-BGS-008 script DIME move, mod.mcmc, posterior retrieval, shock extraction, summary.
CB-BGS-009 Dynare OccBin example bind/relax equations and occbin_constraints.

Minimum floors:
code/model sources inspected >= 2: 7 plus precise no-run certificate.
inspected blocks have code_block_id = 9/9.
local didactic code counted as canonical source = 0.
direct GK2013 executable code available = 0, recorded, blocks executable benchmark claims.
forbidden posterior/MCMC paths identified = yes, CB-BGS-008.

MS02 contract:
Progress-bearing status non_progress_local_prerequisite.
Certification scope local_prerequisite_only.
Pass requires stable code_source_id, exact inspected blocks, BGS code classified as project
variation not canonical GK2013, direct GK2013 code absence, precise no-run blockers, Dynare/OccBin
as method comparator only, and denial of executable, empirical, foundation, thesis, Snapshot,
benchmark-completion, and product-capability claims.
```

Reject unless the MS02 artifact satisfies all of these:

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

Output if tool failure prevents review:

```text
PROCEDURAL_LIVE_READ_FAILURE
Failed reads/tools: ...
```
