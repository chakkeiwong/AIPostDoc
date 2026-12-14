# Canonical-To-Code Alignment And No-Run Boundary

Date: 2026-06-03

Micro-step:

```text
MS00D2_BGS_CANONICAL_GK2013_STUDY_COPY
```

## Authority Boundary

This artifact compares the GK2013 canonical sequence to available local code/model witnesses. It
does not run pydsge, Dynare, OccBin, posterior, MCMC, HMC, likelihood, or long jobs. It does not
claim direct GK2013 executable replication.

## Certificate

| field | value |
| --- | --- |
| certificate_id | `NO_DIRECT_GK2013_CODE_LOCAL_BGS_STATIC_ALIGNMENT_ONLY_MS00D2_2026_06_03` |
| direct GK2013 `.mod` or replication code locally present | no |
| local code/model witnesses used | `03_code_and_replication_sources/bgs_rnk_exo.yaml`; `projectlib_bgs_estimation_script_raw.py`; `projectlib_qe_bgs_readme.md`; `dynare_occbin_example.mod`; prior `08_foundation_model/foundation_to_code_alignment.md` |
| allowed claim | Static BGS extension code contains analogous GK/SW/BGS mechanism blocks and no-run boundaries. |
| forbidden claim | GK2013 has been executed, replicated, solved, estimated, or validated locally. |
| reason no run attempted | User forbids installs/clones and pydsge/MCMC/HMC/posterior/long likelihood jobs; direct GK2013 code absent locally. |

## Code / No-Run Comparison Rows

| code_alignment_id | sequence_id | code_source_id_or_certificate | code_file_or_block | match_status | mismatch_or_no_code_reason | downstream_action |
| --- | --- | --- | --- | --- | --- | --- |
| `CSC-ALIGN-001` | `CSC-GK2013-001` | `BGS_MODEL_YAML`; certificate | BGS YAML consumption/labor/rate blocks; `ALIGN-007`; `ALIGN-008` | `MATCHES_WITH_NOTATION_TRANSLATION` | BGS uses SW/BGS empirical notation, not exact GK2013 household level model. | Chapter 1 uses GK2013 notation; extension map can mention BGS/SW household block. |
| `CSC-ALIGN-002` | `CSC-GK2013-002` | `BGS_MODEL_YAML`; certificate | return/spread rows in `ALIGN-004` to `ALIGN-006` | `MATCHES_WITH_NOTATION_TRANSLATION` | Static BGS variables map to capital and bond returns; direct GK2013 code absent. | Use only as implementation relevance, not executable verification. |
| `CSC-ALIGN-003` | `CSC-GK2013-003` | `BGS_MODEL_YAML`; certificate | bank balance/net worth rows `ALIGN-002`; `ALIGN-010` | `MATCHES_WITH_NOTATION_TRANSLATION` | BGS linearized bank block differs from GK2013 level notation. | Preserve GK2013 balance-sheet notation in foundation. |
| `CSC-ALIGN-004` | `CSC-GK2013-004` | `BGS_MODEL_YAML`; certificate | bank leverage/incentive rows `ALIGN-003`; shadow value rows `ALIGN-009` | `MATCHES_WITH_NOTATION_TRANSLATION` | BGS implements analogous financial block but not direct GK2013 source equations. | Use as bridge to BGS Appendix C after canonical derivation. |
| `CSC-ALIGN-005` | `CSC-GK2013-005` | `BGS_MODEL_YAML`; certificate | spread/shadow-value rows `ALIGN-004`; `ALIGN-005`; `ALIGN-009` | `MATCHES_WITH_NOTATION_TRANSLATION` | Code witness is extension/linearized; `lambda/(1+lambda)` source structure may not appear literally. | Chapter 1 should explain source FOCs before code mapping. |
| `CSC-ALIGN-006` | `CSC-GK2013-006` | `BGS_MODEL_YAML`; certificate | leverage rows `ALIGN-003`; value rows `ALIGN-009` | `MATCHES_WITH_NOTATION_TRANSLATION` | Static alignment cannot certify binding/slack regime solution. | Do not claim OBC/regime execution. |
| `CSC-ALIGN-007` | `CSC-GK2013-007` | `BGS_MODEL_YAML`; certificate | aggregate/net-worth rows `ALIGN-010`; `ALIGN-012` | `MATCHES_WITH_NOTATION_TRANSLATION` | BGS has related net-worth and market-clearing variables, not exact GK2013 levels. | Keep as extension witness. |
| `CSC-ALIGN-008` | `CSC-GK2013-008` | `BGS_MODEL_YAML`; certificate | QE/market clearing rows `ALIGN-012` | `MATCHES_WITH_NOTATION_TRANSLATION` | BGS QE variables and scaling are project-specific. | Chapter 1 uses GK2013 LSAP balance sheet before BGS QE observables. |
| `CSC-ALIGN-009` | `CSC-GK2013-009` | `BGS_MODEL_YAML`; certificate | relative spread rows `ALIGN-005`; QE rows `ALIGN-012` | `MATCHES_WITH_NOTATION_TRANSLATION` | Static code does not prove purchase potency or simulate responses. | State mechanism only; no IRF or quantitative claim. |
| `CSC-ALIGN-010` | `CSC-GK2013-010` | `BGS_MODEL_YAML`; certificate | household asset holding and portfolio-cost rows `ALIGN-011`; `ALIGN-013` | `MATCHES_WITH_NOTATION_TRANSLATION` | BGS household holdings are extension-specific. | Explain `\kappa` in GK2013, then map BGS household portfolio costs later. |
| `CSC-ALIGN-011` | `CSC-GK2013-011` | certificate | no direct code block for comparative-static limiting cases | `NO_CODE_RELEVANT_WITH_CERTIFICATE` | Limiting-case claims are source mechanism/prose, not executable local code evidence. | Keep as source-grounded qualitative mechanism. |
| `CSC-ALIGN-012` | `CSC-GK2013-012` | `BGS_MODEL_YAML`; certificate | production/capital rows `ALIGN-014`; `ALIGN-015` | `MATCHES_WITH_NOTATION_TRANSLATION` | BGS macro block is SW-style, not the sparse GK2013 closure. | Use GK closure first; bridge to SW/BGS later. |
| `CSC-ALIGN-013` | `CSC-GK2013-013` | `BGS_MODEL_YAML`; certificate | investment/q rows `ALIGN-016`; return rows `ALIGN-004` | `MATCHES_WITH_NOTATION_TRANSLATION` | Static alignment only; no Dynare/pydsge solution. | Explain investment/Q channel in Chapter 1. |
| `CSC-ALIGN-014` | `CSC-GK2013-014` | `BGS_MODEL_YAML`; certificate | price block `ALIGN-017`; SW block rows | `MATCHES_WITH_NOTATION_TRANSLATION` | BGS/SW price block richer than GK2013 minimal Calvo closure. | Do not import full SW detail into the canonical section. |
| `CSC-ALIGN-015` | `CSC-GK2013-015` | `BGS_MODEL_YAML`; certificate | fiscal/policy/Fisher rows `ALIGN-018`; `ALIGN-019`; `ALIGN-007` | `MATCHES_WITH_NOTATION_TRANSLATION` | BGS includes ZLB/constrained rate beyond GK2013 normal-times Taylor rule. | Keep ZLB/OBC for extension map, not primary GK derivation. |
| `CSC-ALIGN-016` | `CSC-GK2013-016` | `BGS_MODEL_YAML`; certificate | LSAP/resource/market-clearing rows `ALIGN-012`; `ALIGN-020`; shock rows `ALIGN-025` | `MATCHES_WITH_NOTATION_TRANSLATION` | BGS QE scaling and shock processes are project-specific. | Use as bridge to BGS observables after source model is learned. |
| `CSC-ALIGN-017` | `CSC-BGS-EXT-001` | `BGS_MODEL_YAML`; `BGS_PROJECTLIB_ESTIMATION_SCRIPT`; certificate | BGS Appendix/YAML/pydsge static witnesses `ALIGN-023` to `ALIGN-029` | `MISMATCH_LOGGED` | This is extension/method/estimation evidence, not direct GK2013 code. | Later extension map and no-run certificate must keep this boundary. |
| `CSC-ALIGN-018` | `CSC-CODE-001` | `NO_DIRECT_GK2013_CODE_LOCAL_BGS_STATIC_ALIGNMENT_ONLY_MS00D2_2026_06_03` | no direct GK2013 `.mod` file | `NO_CODE_RELEVANT_WITH_CERTIFICATE` | Direct code not present; no download/run authorized. | Future executable work requires permission and a separate plan. |

## No-Run Vetoes

| veto | verdict |
| --- | --- |
| pydsge run attempted | `NO` |
| MCMC/HMC/posterior/likelihood attempted | `NO` |
| Dynare/OBC solve attempted | `NO` |
| direct GK2013 code claimed | `NO` |
| static BGS alignment overclaimed as execution | `BLOCKED` |

## Alignment Verdict

```text
canonical_to_code_alignment_static_no_run_ready_for_review
```
