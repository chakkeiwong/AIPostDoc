# Claude Review Prompt Round 03

First token must be `ACCEPT` or `REJECT`.
Do not call live file-read tools. Review only the inspection transcript embedded in this prompt.
Do not return `PROCEDURAL_LIVE_READ_FAILURE` unless this prompt itself is unreadable.
No preamble, no insight block, no plan before the verdict.

Target:

```text
bgs_step0_ms02_code_registry_review_transcript_fallback
```

Context:

Two previous MS02 review rounds failed procedurally because Claude attempted to call `Read` on
Markdown files with a bad `pages` parameter. This round is a transcript fallback under the verifier
discipline. The transcript below was produced by local Codex inspection of the live files in
`/home/chakwong/python/DynareMCP`.

Review question:

Does the MS02 code registry/no-run certificate pass as `MS02_local_prerequisite_only`, without
certifying executable validation, literature review, foundation readiness, prose, thesis progress,
Snapshot authorization, benchmark completion, or product capability?

## Transcript Of Live Artifact

Artifact path:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/executable_code_registry.md
```

Authority boundary:

```text
Certification scope: local prerequisite only.
Blocked downstream targets: literature-review prose, foundation prose, model reconstruction,
thesis synthesis, Snapshot authorization, benchmark-completion claims, product-capability claims.
Required next frontier: continue within MS01-MS06 substrate block.
```

Non-authorization statement:

```text
This registry is a static code/source witness and no-run certificate. It does not authorize
pydsge, Dynare, OccBin, posterior, MCMC/HMC, likelihood, install, clone, large download, empirical
replication, foundation prose, thesis progress, Snapshot authorization, benchmark completion, or
AI-PostDoc product-capability claims.
```

No-run certificate:

```text
certificate_id: NO_RUN_BGS_MS02_2026_05_30
reason no executable run was attempted: User constraints forbid pydsge, MCMC/HMC/posterior, long
likelihood jobs, installs, and clones. Exact BGS replication also requires package installs and
large output files.
local/static code inspected: bgs_rnk_exo.yaml, projectlib_bgs_estimation_script_raw.py,
projectlib_qe_bgs_readme.md, dynare_occbin_example.mod, occbin_toolkit_page.html, stable GitHub
HTML access records.
private/large/download blockers: Readme lists bgs_final0_meta.npz, bgs_final0_res.npz, and
bgs_final0_sampler.h5; not downloaded here.
forbidden run paths identified: Estimation script imports pydsge, grgrlib, emcwrap; calls
DSGE.read, prep_estim, posterior sampling via mod.mcmc, posterior parameter retrieval, shock
extraction, and summary.
next unblocker: Separate PI-authorized executable replication plan with environment/package/
download/compute permissions and veto diagnostics.
```

Code source rows:

```text
CODE-BGS-001: BGS_MODEL_YAML / SRC-BGS-004; path
03_code_and_replication_sources/bgs_rnk_exo.yaml; pydsge/YAML model specification; inspected
variables and constraint declaration, macro equations, bank equations, fiscal/long-bond block, QE
market-clearing/scaling/rules, observables, shock covariance/calibration blocks as mapped in
foundation_to_code_alignment.md ALIGN-001 through ALIGN-025; executable_status
cited_not_run_static_model_witness; relation project variation aligned to GK2013/SW/BGS, not
direct GK2013 canonical code; canonical_status
project_variation_local_witness_not_primary_canonical_code; blocker pydsge execution/install not
authorized.

CODE-BGS-002: BGS_PROJECTLIB_README / SRC-BGS-004; path projectlib_qe_bgs_readme.md; replication
documentation; inspected included-file list, package requirements pydsge/grgrlib/econsieve, exact
replication large files, data update caveat, script descriptions; executable_status
cited_not_run_replication_docs; canonical_status project_variation_replication_docs; blocker
package installs, large output downloads, and exact replication not authorized.

CODE-BGS-003: BGS_PROJECTLIB_ESTIMATION_SCRIPT / SRC-BGS-004; path
projectlib_bgs_estimation_script_raw.py; Python estimation script; inspected imports, DSGE.read,
CSV load and ELB adjustment, prep_estim, observation covariance, DIME move, prior sample,
mod.mcmc, posterior parameter retrieval, shock extraction, summary; executable_status
blocked_no_run_forbidden_posterior_path; canonical_status
project_variation_replication_script_not_run; blocker posterior/MCMC/long likelihood path
explicitly forbidden.

CODE-BGS-004: DYNARE_OCCBIN_EXAMPLE_MOD / SRC-BGS-005; path dynare_occbin_example.mod; Dynare
.mod / OccBin example; inspected bind/relax equations and occbin_constraints; executable_status
cited_not_run_external_method_witness; relation method comparator, not BGS/GK2013 executable
baseline; canonical_status extension_external_method_code; blocker Dynare/OccBin execution not
authorized.

CODE-BGS-005: OCCBIN_TOOLKIT_PAGE / SRC-BGS-005; stable HTML/code availability record;
executable_status stable_access_record_not_code_run; method/source availability witness; toolkit
zip/install/run not downloaded or authorized.

CODE-BGS-006: BGS_PROJECTLIB_REPO_LISTING / SRC-BGS-004; stable repository listing; GitHub HTML
listing; executable_status stable_access_record_not_code_run; project source availability witness;
no clone authorized.

CODE-BGS-007: BGS_EST_DATA / SRC-BGS-004; path BGS_est_data.csv; data witness; estimation CSV
registered with hash; executable_status data_witness_not_run; no empirical estimation or
data-rebuild claim.
```

Inspected code blocks:

```text
CB-BGS-001: CODE-BGS-001; YAML variables and constrained-rate declaration; identifies model
variables and ZLB/OBC hook; linked to BGS C.39-C.43 and DU-058, DU-061; static witness only.
CB-BGS-002: CODE-BGS-001; YAML macro/production/investment/price/wage blocks; linked to SW eqs.
(1)-(14), DU-046-DU-054, DU-059; static witness only.
CB-BGS-003: CODE-BGS-001; YAML bank net worth, shadow value, return, leverage, spread blocks;
linked to GK2013 eqs. (5)-(18), BGS C.22-C.38, DU-007-DU-021, DU-057, DU-060; static witness only.
CB-BGS-004: CODE-BGS-001; YAML long-bond, fiscal, QE market-clearing, QE scaling, QE rule blocks;
linked to GK2013 eqs. (19)-(22), (38), (41), (43)-(44), BGS C.39-C.43, C.82-C.85; static only.
CB-BGS-005: CODE-BGS-001; YAML observables and shock covariance/calibration blocks; linked to BGS
C.84-C.96, DU-062-DU-063; static witness only, no likelihood claim.
CB-BGS-006: CODE-BGS-002; readme package/install section and large exact-replication file list;
no-run blocker evidence.
CB-BGS-007: CODE-BGS-003; script model/data load, ELB adjustment, prep_estim, covariance setup;
not run.
CB-BGS-008: CODE-BGS-003; script DIME move, mod.mcmc, posterior retrieval, shock extraction,
summary; forbidden posterior/MCMC path witness and explicit no-run blocker.
CB-BGS-009: CODE-BGS-004; Dynare OccBin example bind/relax equations and occbin_constraints;
external method witness only.
```

Minimum floors:

```text
code/model sources inspected >= 2 when code is relevant, or accepted certificate: 7; PASS.
inspected blocks have code_block_id = 100%: 9/9; PASS.
local didactic code counted as canonical source = 0; PASS.
direct GK2013 executable code available = 0; RECORDED; NO_DIRECT_GK2013_CODE_LOCAL_BGS_STATIC_ALIGNMENT_ONLY; does not block MS02 but blocks executable benchmark claims.
forbidden posterior/MCMC paths identified = yes; CB-BGS-008; PASS.
```

MS02 contract summary:

```text
Micro-step: MS02.
Foundation substrate block role: MS02_local_prerequisite.
Progress-bearing status: non_progress_local_prerequisite.
Certification scope: local_prerequisite_only.
Blocked downstream targets: literature_review_prose, foundation_prose, model_reconstruction,
thesis_synthesis, Snapshot_authorization, benchmark_completion_claim, product_capability_claim.
Required next frontier: continue_within_MS01_MS06_substrate_block.
What this step does not certify: executable benchmark acceptance; pydsge, Dynare, OccBin,
likelihood, posterior, MCMC/HMC, or long-run validity; foundation readiness or model reconstruction;
literature review or foundation prose; Snapshot authorization, benchmark completion, or product
capability.
Pass criteria include stable code_source_ids, exact inspected blocks, BGS code as project variation
not canonical GK2013, direct GK2013 code absence, precise no-run blockers, Dynare/OccBin method
comparator only, and denial of executable/empirical/foundation/thesis/Snapshot/product claims.
```

MS01 prerequisite:

```text
MS01 was accepted by Claude as MS01_ACCEPTED_LOCAL_PREREQUISITE_ONLY. Its close record states:
Certification scope: local prerequisite only.
Blocked downstream targets: literature-review prose, foundation prose, model reconstruction,
thesis synthesis, Snapshot authorization, benchmark-completion claims, product-capability claims.
Required next frontier: continue within MS01-MS06 substrate block.
Proceed meaning: yes_to_MS02_only.
```

Reject unless all are satisfied:

- stable code_source_id rows and code_block_id rows exist;
- exact inspected files/blocks are named;
- BGS YAML/script/readme/data are project-variation witnesses, not canonical GK2013 executable code;
- direct GK2013 executable code absence is explicit;
- no-run certificate precisely identifies forbidden pydsge/posterior/MCMC/HMC/long likelihood
  paths, installs/clones/download blockers, and large exact-replication file blockers;
- Dynare/OccBin example is method comparator only;
- no executable action is authorized;
- MS02 remains local prerequisite only;
- 100-200 unit serious DSGE foundation package remains non-certified.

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
- [severity] issue and required patch
```
