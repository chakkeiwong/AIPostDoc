# BGS Executable Code Registry / No-Run Certificate

Date: 2026-05-30
Micro-step: `MS02 code registry or precise no-run certificate`
Corpus: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/`

## Authority Boundary

```text
Certification scope: local prerequisite only.
Blocked downstream targets: literature-review prose, foundation prose, model reconstruction,
thesis synthesis, Snapshot authorization, benchmark-completion claims, product-capability claims.
Required next frontier: continue within MS01-MS06 substrate block.
```

This registry is a static code/source witness and no-run certificate. It does not authorize
pydsge, Dynare, OccBin, posterior, MCMC/HMC, likelihood, install, clone, large download, empirical
replication, foundation prose, thesis progress, Snapshot authorization, benchmark completion, or
AI-PostDoc product-capability claims.

## Metadata

| Field | Value |
| --- | --- |
| Project | AI-PostDoc BGS foundation substrate |
| Foundation package path | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/` |
| Date | 2026-05-30 |
| Review artifact | `09_reviews/ms02_code_registry_gate.md` |
| Review target | `bgs_step0_ms02_code_registry_review` |
| No-code/no-run certificate path, if used | this file, section `Precise No-Run Certificate` |
| Foundation substrate block status | `MS02_local_prerequisite_only` |
| Prior local prerequisite | `MS01_ACCEPTED_LOCAL_PREREQUISITE_ONLY` |

## Precise No-Run Certificate

| field | value |
| --- | --- |
| certificate_id | `NO_RUN_BGS_MS02_2026_05_30` |
| reason no executable run was attempted | User constraints forbid pydsge, MCMC/HMC/posterior, long likelihood jobs, installs, and clones. Exact BGS replication also requires package installs and large output files. |
| local/static code inspected | `bgs_rnk_exo.yaml`, `projectlib_bgs_estimation_script_raw.py`, `projectlib_qe_bgs_readme.md`, `dynare_occbin_example.mod`, `occbin_toolkit_page.html`, stable GitHub HTML access records. |
| private/large/download blockers | Readme lists large exact-replication files `bgs_final0_meta.npz`, `bgs_final0_res.npz`, and `bgs_final0_sampler.h5`; not downloaded here. |
| forbidden run paths identified | Estimation script imports `pydsge`, `grgrlib`, `emcwrap`; calls `DSGE.read`, `prep_estim`, posterior sampling via `mod.mcmc`, posterior parameter retrieval, shock extraction, and summary. |
| next unblocker | Separate PI-authorized executable replication plan with environment/package/download/compute permissions and veto diagnostics. |

## Code Source Rows

| code_source_id | source_id | code_path_or_url | access_date | code_type | exact_files_or_blocks_inspected | executable_status | relation_to_primary_foundation | canonical_status | blocker_if_not_executable |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `CODE-BGS-001` | `BGS_MODEL_YAML` / `SRC-BGS-004` | `03_code_and_replication_sources/bgs_rnk_exo.yaml` | local corpus 2026-05-28 | pydsge/YAML model specification | Variables and constraint declaration; macro equations; bank equations; fiscal/long-bond block; QE market-clearing/scaling/rules; observables; shock covariance/calibration blocks, as mapped in `foundation_to_code_alignment.md` `ALIGN-001` through `ALIGN-025`. | `cited_not_run_static_model_witness` | project variation aligned to GK2013/SW/BGS, not direct GK2013 canonical code | `project_variation_local_witness_not_primary_canonical_code` | pydsge execution/install not authorized. |
| `CODE-BGS-002` | `BGS_PROJECTLIB_README` / `SRC-BGS-004` | `03_code_and_replication_sources/projectlib_qe_bgs_readme.md` | local corpus 2026-05-28 | replication documentation | Included-file list; package requirements `pydsge`, `grgrlib`, `econsieve`; exact replication large files; data update caveat; script descriptions. | `cited_not_run_replication_docs` | project replication witness and blocker source | `project_variation_replication_docs` | package installs, large output downloads, and exact replication not authorized. |
| `CODE-BGS-003` | `BGS_PROJECTLIB_ESTIMATION_SCRIPT` / `SRC-BGS-004` | `03_code_and_replication_sources/projectlib_bgs_estimation_script_raw.py` | local corpus 2026-05-28 | Python estimation script | Imports; `DSGE.read`; CSV load and ELB adjustment; `prep_estim`; observation covariance; DIME move; prior sample; `mod.mcmc`; posterior parameter retrieval; shock extraction; summary. | `blocked_no_run_forbidden_posterior_path` | project estimation witness and no-run blocker | `project_variation_replication_script_not_run` | posterior/MCMC/long likelihood path explicitly forbidden. |
| `CODE-BGS-004` | `DYNARE_OCCBIN_EXAMPLE_MOD` / `SRC-BGS-005` | `03_code_and_replication_sources/dynare_occbin_example.mod` | local corpus 2026-05-28 | Dynare `.mod` / OccBin example | OccBin example model file with bind/relax equations and `occbin_constraints`; used as method comparator witness in `ALIGN-026`. | `cited_not_run_external_method_witness` | method comparator, not BGS/GK2013 executable baseline | `extension_external_method_code` | Dynare/OccBin execution not authorized. |
| `CODE-BGS-005` | `OCCBIN_TOOLKIT_PAGE` / `SRC-BGS-005` | `03_code_and_replication_sources/occbin_toolkit_page.html` | local corpus 2026-05-28 | stable HTML/code availability record | OccBin toolkit page preserved as access record. | `stable_access_record_not_code_run` | method/source availability witness | `extension_external_method_docs` | toolkit zip/install/run not downloaded or authorized. |
| `CODE-BGS-006` | `BGS_PROJECTLIB_REPO_LISTING` / `SRC-BGS-004` | `03_code_and_replication_sources/projectlib_bgs_repo_listing.html` | local corpus 2026-05-28 | stable repository listing | GitHub HTML listing for BGS projectlib folder. | `stable_access_record_not_code_run` | project source availability witness | `project_variation_access_record` | no clone authorized. |
| `CODE-BGS-007` | `BGS_EST_DATA` / `SRC-BGS-004` | `03_code_and_replication_sources/BGS_est_data.csv` | local corpus 2026-05-28 | data witness | Estimation CSV registered with hash; not transformed or used. | `data_witness_not_run` | project data witness | `project_variation_data_witness` | no empirical estimation or data-rebuild claim. |

## Inspected Code Blocks

| code_block_id | code_source_id | exact_location | block_purpose | linked_source_equation_ids | notes |
| --- | --- | --- | --- | --- | --- |
| `CB-BGS-001` | `CODE-BGS-001` | YAML variables and constrained-rate declaration | Identify model variables and ZLB/OBC hook | BGS C.39-C.43; DU-058, DU-061 | Static witness only. |
| `CB-BGS-002` | `CODE-BGS-001` | YAML macro/production/investment/price/wage blocks | SW/BGS macro backbone alignment | SW eqs. (1)-(14); DU-046-DU-054; DU-059 | Static witness only. |
| `CB-BGS-003` | `CODE-BGS-001` | YAML bank net worth, shadow value, return, leverage, and spread blocks | GK/BGS bank mechanism alignment | GK2013 eqs. (5)-(18); BGS C.22-C.38; DU-007-DU-021, DU-057, DU-060 | Static witness only. |
| `CB-BGS-004` | `CODE-BGS-001` | YAML long-bond, fiscal, QE market-clearing, QE scaling, and QE rule blocks | GK2013/BGS two-asset QE and long-bond alignment | GK2013 eqs. (19)-(22), (38), (41), (43)-(44); BGS C.39-C.43, C.82-C.85; DU-022-DU-026, DU-041-DU-044, DU-058, DU-062 | Static witness only. |
| `CB-BGS-005` | `CODE-BGS-001` | YAML observables and shock covariance/calibration blocks | BGS empirical observable/shock expansion witness | BGS C.84-C.96; DU-062-DU-063 | Static witness only; no likelihood claim. |
| `CB-BGS-006` | `CODE-BGS-002` | Readme package/install section and large exact-replication file list | No-run blocker evidence | none | Records why no executable replication is attempted. |
| `CB-BGS-007` | `CODE-BGS-003` | Estimation script model/data load, ELB adjustment, `prep_estim`, covariance setup | Static preparation path witness | BGS ZLB and observable equations; DU-061-DU-063, DU-066 | Not run. |
| `CB-BGS-008` | `CODE-BGS-003` | Estimation script DIME move, `mod.mcmc`, posterior retrieval, shock extraction, summary | Forbidden posterior/MCMC path witness | DU-068 | Explicit no-run blocker. |
| `CB-BGS-009` | `CODE-BGS-004` | Dynare OccBin example bind/relax equations and `occbin_constraints` | OBC method comparator syntax | GI2015 OBC systems; DU-064 | External method witness only. |

## Minimum Floors

| floor | measured_value | pass_fail | evidence |
| --- | ---: | --- | --- |
| code/model sources inspected >= 2 when code is relevant, or accepted certificate | 7 | PASS | `CODE-BGS-001` through `CODE-BGS-007` plus precise no-run certificate. |
| inspected blocks have `code_block_id` = 100% | 9/9 | PASS | `CB-BGS-001` through `CB-BGS-009`. |
| local didactic code counted as canonical source = 0 | 0 | PASS | BGS YAML/script are project-variation witnesses; Dynare OccBin example is method comparator only. |
| direct GK2013 executable code available | 0 | RECORDED | `NO_DIRECT_GK2013_CODE_LOCAL_BGS_STATIC_ALIGNMENT_ONLY`; does not block MS02, but blocks executable benchmark claims. |
| forbidden posterior/MCMC paths identified | 1+ | PASS | `CB-BGS-008`; no-run certificate. |

## MS02 Verdict

```text
MS02_CODE_REGISTRY_LOCAL_PREREQUISITE_READY_FOR_REVIEW
```

This local verdict does not authorize `MS03` until Claude review accepts this micro-step. Even if
review accepts, the certification scope remains:

```text
Certification scope: local prerequisite only.
Blocked downstream targets: literature-review prose, foundation prose, model reconstruction,
thesis synthesis, Snapshot authorization, benchmark-completion claims, product-capability claims.
Required next frontier: continue within MS01-MS06 substrate block.
```
