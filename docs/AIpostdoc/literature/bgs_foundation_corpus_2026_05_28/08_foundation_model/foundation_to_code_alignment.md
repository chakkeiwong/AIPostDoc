# MS00F Foundation To Code Alignment / No-Run Certificate

Date: 2026-05-29
Gate: `executable_or_no_run_alignment_gate`
Verdict: `PASS_STATIC_ALIGNMENT_WITH_NO_RUN_CERTIFICATE_PENDING_REVIEW`

This artifact aligns the selected GK2013/SW/BGS foundation spine to available static code witnesses. It does not run pydsge, Dynare, OccBin, likelihood, posterior, MCMC, HMC, or long jobs.

## No-Run Certificate

| field | value |
| --- | --- |
| certificate_id | `NO_RUN_BGS_STEP0_2026_05_29` |
| reason no executable run was attempted | User explicitly forbade pydsge/MCMC/HMC/posterior/long likelihood jobs, installs, and clones. Exact BGS replication requires packages and large posterior artifacts, per readme lines 34-55. |
| local code inspected | `03_code_and_replication_sources/bgs_rnk_exo.yaml`, `projectlib_bgs_estimation_script_raw.py`, `projectlib_qe_bgs_readme.md`, `dynare_occbin_example.mod` |
| private/large/download blockers | Readme lines 51-54 require large output files for exact replication; no large downloads authorized in this task. |
| forbidden run paths identified | Estimation script lines 32-56 calls `prep_estim`, posterior sampling via `mod.mcmc`, posterior parameter retrieval, shock extraction, and summary. These are explicitly not run. |
| next unblocker | Separate PI-authorized reproduction plan with package/environment permissions and compute budget; not part of Step 0 governance/foundation experiment. |

## Static Alignment Matrix

| alignment_id | foundation unit(s) | source claim/equation | code_source_id | static code location | mapping verdict | notes |
| --- | --- | --- | --- | --- | --- | --- |
| `ALIGN-001` | DU-001, DU-002 | BGS combines SW and GK | `BGS_MODEL_YAML` | YAML lines 1-10 declare BGS RANK exogenous QE model, variables, constrained rate. | `mapped_to_static_code` | Confirms code witness is BGS target model, not GK2013 standalone. |
| `ALIGN-002` | DU-009 | Bank balance-sheet variables | `BGS_MODEL_YAML` | YAML line 9 variables include `kh,bh,kb,bb,n,nn,nu_k,nu_b,qb,lev,cbl`; lines 50-68 bank block. | `mapped_to_static_code` | BGS uses asset-holding/net-worth variables consistent with GK/BGS Appendix C. |
| `ALIGN-003` | DU-012, DU-017, DU-018, DU-020, DU-055, DU-057, DU-060 | Bank incentive/leverage/portfolio constraint | `BGS_MODEL_YAML` | Lines 51-56 define multiplier/arbitrage/loan-supply FOC; line 114 leverage identity. | `mapped_to_static_code` | Linearized BGS bank block aligns to BGS C.69-C.71 and GK-style constraint. |
| `ALIGN-004` | DU-007, DU-014, DU-033, DU-049 | Capital/private-security return and spread | `BGS_MODEL_YAML` | Lines 24-25 return on capital; lines 57-58 shadow value capital; line 111 loan spread. | `mapped_to_static_code` | Maps GK private-security return to BGS `rk`, `q`, and spread definitions. |
| `ALIGN-005` | DU-015, DU-016, DU-026 | Government-bond return/excess return relative to capital | `BGS_MODEL_YAML` | Lines 59-60 shadow value bond; line 112 bond spread; line 113 capital-bond excess return. | `mapped_to_static_code` | Captures relative capital/bond return logic. |
| `ALIGN-006` | DU-008 | Long-term government bond return | `BGS_MODEL_YAML` | Lines 70-74 fiscal block and long-term bond return. | `mapped_to_static_code` | BGS uses consol-style return relation. |
| `ALIGN-007` | DU-006, DU-040 | Safe/Fisher relation | `BGS_MODEL_YAML` | Lines 46-48 Fisher and deposit rate. | `mapped_to_static_code` | Maps household safe return and real rate relation. |
| `ALIGN-008` | DU-047, DU-059 | Consumption Euler | `BGS_MODEL_YAML` | Lines 26-32 consumption/labor aggregation and wage conditions. | `mapped_to_static_code` | SW-style with BGS household split variables. |
| `ALIGN-009` | DU-013, DU-019 | Banker SDF/shadow net worth | `BGS_MODEL_YAML` | Lines 61-64 shadow net worth and SDF of banker; calibration lines 196-204. | `mapped_to_static_code` | Maps bank SDF/continuation value mechanism. |
| `ALIGN-010` | DU-010, DU-021, DU-057, DU-060 | Bank net worth law | `BGS_MODEL_YAML` | Lines 65-68 net worth old/new bankers; calibration lines 191-195. | `mapped_to_static_code` | Net worth recursion present statically. |
| `ALIGN-011` | DU-028-DU-030 | Household asset holdings with portfolio costs | `BGS_MODEL_YAML` | Lines 33-35 household asset holding conditions; calibration line 244 `pac`. | `mapped_to_static_code` | BGS has household holdings of capital and bonds. |
| `ALIGN-012` | DU-022-DU-025, DU-029-DU-030, DU-041, DU-043-DU-044, DU-056, DU-058, DU-062 | QE/private/bond market clearing | `BGS_MODEL_YAML` | Lines 75-77 capital/bond market clearing with QE; lines 131-136 QE scaling; lines 140-141 QE rules. | `mapped_to_static_code` | BGS exogenous/endogenous QE variables statically present. |
| `ALIGN-013` | DU-028 | Portfolio adjustment cost | `BGS_MODEL_YAML` | Lines 33-35 and calibration line 244. | `mapped_to_static_code` | BGS calibrates household portfolio adjustment cost by GK. |
| `ALIGN-014` | DU-031-DU-033, DU-050 | Production/marginal cost/labor | `BGS_MODEL_YAML` | Lines 14-21, 36-39, 80-87, 99-102. | `mapped_to_static_code` | SW/BGS macro block present. |
| `ALIGN-015` | DU-034, DU-050 | Capital accumulation | `BGS_MODEL_YAML` | Lines 44-45 and 103-104. | `mapped_to_static_code` | BGS capital equation present. |
| `ALIGN-016` | DU-035-DU-036, DU-048 | Investment/q relation | `BGS_MODEL_YAML` | Lines 22-23 and 88-91. | `mapped_to_static_code` | Investment Euler/q relation present. |
| `ALIGN-017` | DU-037, DU-051 | Price Phillips curve / Calvo | `BGS_MODEL_YAML` | Lines 40-41; calibration lines 184-185, 253-256. | `mapped_to_static_code` | SW-style price block present. |
| `ALIGN-018` | DU-038 | Government budget | `BGS_MODEL_YAML` | Lines 70-72; calibration lines 226-232. | `mapped_to_static_code` | Fiscal/debt relation present. |
| `ALIGN-019` | DU-039, DU-053, DU-058 | Taylor/notional policy rule | `BGS_MODEL_YAML` | Lines 138-139; calibration lines 258-263. | `mapped_to_static_code` | BGS notional rule responds to inflation, gap, gap growth, spread. |
| `ALIGN-020` | DU-042, DU-046 | Resource constraint | `BGS_MODEL_YAML` | Lines 36-39 and 99-102. | `mapped_to_static_code` | SW-style resource/production equations present. |
| `ALIGN-021` | DU-052, DU-059 | Wage Phillips curve | `BGS_MODEL_YAML` | Lines 42-43. | `mapped_to_static_code` | SW wage block present. |
| `ALIGN-022` | DU-054, DU-062 | Observables/measurement | `BGS_MODEL_YAML` | Lines 146-157 observables. | `mapped_to_static_code` | BGS observables include macro, Fed balance-sheet, spread. |
| `ALIGN-023` | DU-058 | Central bank liquidity | `BGS_MODEL_YAML` | Lines 56, 65-66, 131-136, 230, 274, 293, 307. | `mapped_to_static_code` | BGS extension beyond GK2013. |
| `ALIGN-024` | DU-061 | ZLB/OBC constrained rate | `BGS_MODEL_YAML` | Lines 9-10 `constrained: [r]`; lines 143-144 `r = rn`; estimation script lines 23-26 adjusts FFR to ELB. | `mapped_to_static_code_no_run` | Static evidence only; no pydsge solve. |
| `ALIGN-025` | DU-063 | Shock processes | `BGS_MODEL_YAML` | Lines 122-141 and covariance lines 296-307. | `mapped_to_static_code` | Eleven-ish BGS shocks and policy shocks. |
| `ALIGN-026` | DU-064 | OccBin comparator syntax | `DYNARE_OCCBIN_EXAMPLE_MOD` | Dynare example has bind/relax equations and `occbin_constraints`. | `mapped_to_external_code_no_run` | Method comparator only, not BGS executable run. |
| `ALIGN-027` | DU-065, DU-067 | Boehl OBC/pydsge method lineage | `BGS_PROJECTLIB_README`, `BGS_PROJECTLIB_ESTIMATION_SCRIPT` | Readme lines 34-46 pydsge package; script lines 12-33 reads YAML and prepares estimation. | `covered_by_no_run_certificate` | No install/run. |
| `ALIGN-028` | DU-066 | EnKF likelihood/filtering | `BGS_PROJECTLIB_ESTIMATION_SCRIPT` | Script lines 35-38 sets observation covariance; BGS/Boehl-Strobel note gives EnKF method. | `covered_by_no_run_certificate` | Static only; no likelihood evaluation. |
| `ALIGN-029` | DU-068 | Posterior/MCMC/extraction path | `BGS_PROJECTLIB_ESTIMATION_SCRIPT` | Script lines 40-56 includes DIME move, `mod.mcmc`, posterior parameter retrieval, shock extraction. | `blocked_by_no_run_certificate` | Explicitly forbidden in this task. |

## No-Run Alignment Verdict

```text
executable_or_no_run_alignment_gate: PASS_STATIC_ALIGNMENT_WITH_PRECISE_NO_RUN_CERTIFICATE
```

Static alignment is enough for the junior-PI Step 0 proposal experiment. It is not enough for empirical replication, executable benchmark acceptance, or thesis progress.
