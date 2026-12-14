# BGS Snapshot 08 Benchmark Code Registry

Date: 2026-05-27

Benchmark lane: BGS failed-case benchmark

Code substrate inherited from:

```text
docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/executable_code_registry.md
docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/executable_code_registry_review.md
docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/no_mod_foundation_certificate.md
```

Authority status: audit/code substrate only. This registry does not authorize foundation prose,
Snapshot 08 prose, local executable baseline claims, BGS correctness claims, pydsge/Dynare
execution claims, or AI-PostDoc product-capability acceptance.

## Benchmark Code Source Rows

| benchmark_code_source_id | inherited_code_source_id | benchmark_source_id | code_path_or_url | code_type | exact_files_or_blocks_inspected | executable_status | benchmark role | caveats/non-claims |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BGS-CODE-001 | CODE-001 | BGS-SRC-002 | `https://raw.githubusercontent.com/lucaguerrieri/occbin/master/occbin_20130531/model_dnk/dnk.mod` | Dynare `.mod` | model equations 1-19; rate equation `r = rnot`; parameters in `paramfile_dnk.m`; steady state in `dnk_steadystate.m` | cited_not_run | primary external code substrate | Inspected by raw URL in inherited substrate; not cloned, copied wholesale, installed, or run. |
| BGS-CODE-002 | CODE-002 | BGS-SRC-002 | `https://raw.githubusercontent.com/lucaguerrieri/occbin/master/occbin_20130531/model_dnk/dnk_zlb.mod`; `runsim_dnk.m` | Dynare `.mod` plus OccBin driver | constrained model line `r = 0`; driver constraints `r<-(1/BETA-1)` and `rnot>-(1/BETA-1)` | cited_not_run | primary external constrained-code substrate | Inspected by raw URL in inherited substrate; no Dynare/OccBin run claim. |
| BGS-CODE-003 | CODE-003 | BGS-SRC-005 | `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml` | pydsge YAML model specification | declarations with `constrained: [r]`; model equations for consumption Euler, investment Euler, Phillips curves, banking block, market clearing, policy rule `rn`, QE rules, constraint `r = rn`, observables | cited_not_run | BGS project-variation witness | Local BGS YAML is not canonical baseline and was not executed. |
| BGS-CODE-004 | CODE-004 | BGS-SRC-005 | `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/diagnostic_candidate_mod.mod` and nearby branch reports | local diagnostic Dynare `.mod` reconstruction | diagnostic branch file and named model-equation slice presence inspected | blocked | local diagnostic witness | Not a corrected BGS model, not implementation-ready, not canonical baseline, and not run here. |

## Benchmark Code Block Rows

| benchmark_code_block_id | inherited_code_block_id | benchmark_code_source_id | exact_location | block_purpose | linked_source_equation_ids | benchmark notes |
| --- | --- | --- | --- | --- | --- | --- |
| BGS-CB-001 | CB-001 | BGS-CODE-001 | `dnk.mod`, model equation 2: `exp(uc) = BETA*exp(r-dp(+1)+uc(+1))` | household Euler / intertemporal demand | SEQ-002 | primary code correspondence, cited not run |
| BGS-CB-002 | CB-002 | BGS-CODE-001 | `dnk.mod`, model equation 8 | price Phillips curve | SEQ-003 | primary code correspondence, cited not run |
| BGS-CB-003 | CB-003 | BGS-CODE-001 | `dnk.mod`, model equation 10: `rnot = ...` | notional Taylor rule | SEQ-004 | primary code correspondence, cited not run |
| BGS-CB-004 | CB-004 | BGS-CODE-001 | `dnk.mod`, line `r = rnot` | slack regime actual/notional rate equality | SEQ-005 | primary slack-regime witness |
| BGS-CB-005 | CB-005 | BGS-CODE-002 | `dnk_zlb.mod`, line `r = 0` | binding ZLB regime | SEQ-006 | primary binding-regime witness |
| BGS-CB-006 | CB-006 | BGS-CODE-002 | `runsim_dnk.m`, `constraint = 'r<-(1/BETA-1)'`; `constraint_relax ='rnot>-(1/BETA-1)'` | OccBin regime switching constraints | SEQ-007 | driver-level OBC witness |
| BGS-CB-007 | CB-007 | BGS-CODE-001 | `dnk.mod`, model equation 1 | resource / budget-style equilibrium condition | SEQ-008 | primary resource-row witness |
| BGS-CB-008 | CB-008 | BGS-CODE-001 | `dnk.mod`, model equations 5-7 | production and factor-price equations | SEQ-009 | primary production/factor witness |
| BGS-CB-009 | CB-009 | BGS-CODE-003 | `bgs_rnk_exo.yaml`, declarations `constrained: [r]` and constraint block `r = rn` | BGS pydsge OBC witness | SEQ-020 | project variation only |
| BGS-CB-010 | CB-010 | BGS-CODE-003 | `bgs_rnk_exo.yaml`, `rn = rho*rn(-1)+...` | BGS notional Taylor rule | SEQ-020 | project-specific richer policy rule |
| BGS-CB-011 | CB-011 | BGS-CODE-003 | `bgs_rnk_exo.yaml`, `cbl = rho_cbl*cbl(-1)+e_cbl` | BGS central-bank liquidity process | SEQ-021 | project-specific liquidity extension |
| BGS-CB-012 | CB-012 | BGS-CODE-003 | `bgs_rnk_exo.yaml`, `eps_qe_b_GDP = ...` and `eps_qe_k_GDP = ...` | BGS QE rules | SEQ-022, SEQ-023 | project-specific QE witness |

## No-Run Certificate

No pydsge, Dynare, OccBin, MCMC/HMC, posterior, likelihood, or long compute job was run for this
benchmark micro-step.

The benchmark inherits the no-local-baseline certificate:

```text
docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/no_mod_foundation_certificate.md
```

Permitted statement:

```text
baseline code correspondence = cited_not_run external code
```

Forbidden statements:

- local executable baseline exists;
- external code was cloned or installed;
- Dynare/OccBin run succeeded;
- pydsge model executed;
- BGS diagnostic `.mod` is corrected or implementation-ready.

## Inherited Review Status

| inherited artifact | inherited verdict | benchmark use | limitation |
| --- | --- | --- | --- |
| `executable_code_registry_review.md` | `ACCEPT_AS_SUBSTRATE_WITH_NO_RUN_CAVEAT` | MS02 starting substrate | non-authoritative for prose/readiness/execution |
| `no_mod_foundation_certificate.md` | no-local `.mod` / no-run certificate | prevents false executable baseline claims | does not block later explicit approved run plan |
| `bgs_source_registry.md` | MS01 accepted | source-to-code ID bridge | does not certify code execution |

## Minimum Floors

| floor | measured_value | verdict | evidence |
| --- | --- | --- | --- |
| code/model sources inspected >= 2 when code is relevant | 4 | PASS | BGS-CODE-001 through BGS-CODE-004 |
| inspected blocks have stable IDs = 100% | 12/12 | PASS | BGS-CB-001 through BGS-CB-012 |
| primary baseline has external code pair | 2 rows | PASS_WITH_NO_RUN_CAVEAT | BGS-CODE-001/BGS-CODE-002 |
| BGS project code counted as canonical baseline | 0 | PASS | BGS-CODE-003/BGS-CODE-004 labeled project/local diagnostic |
| local run/execution claims | 0 | PASS | all executable statuses are cited_not_run or blocked |

## Next Safe Frontier

If MS02 review accepts, proceed to:

```text
MS03 primary foundation choice
```

Do not proceed to Snapshot 08. Do not claim AI-PostDoc product capability.
