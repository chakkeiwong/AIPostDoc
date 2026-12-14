# BGS Foundation v2 Executable Code Registry

Date: 2026-05-25

Foundation package path: `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/`

Objective-output contract: pre-prose code/model substrate. No code was run. No pydsge, Dynare,
MCMC, HMC, posterior, or likelihood jobs were executed.

Authority status: non-authoritative by function. This file cannot certify, imply, unlock, or
indirectly support foundation/thesis/package/coverage/readiness progress by itself.

## Code Source Rows

| code_source_id | source_id | code_path_or_url | access_date | code_type | exact_files_or_blocks_inspected | executable_status | relation_to_primary_foundation | canonical_status | blocker_if_not_executable |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CODE-001 | SRC-002 | `https://raw.githubusercontent.com/lucaguerrieri/occbin/master/occbin_20130531/model_dnk/dnk.mod` | 2026-05-25 | Dynare `.mod` | model equations 1-19; rate equation `r = rnot`; parameters in `paramfile_dnk.m`; steady state in `dnk_steadystate.m` | cited_not_run | primary | canonical_external | External code was inspected by raw URL but not copied into repo and not run. |
| CODE-002 | SRC-002 | `https://raw.githubusercontent.com/lucaguerrieri/occbin/master/occbin_20130531/model_dnk/dnk_zlb.mod`; `runsim_dnk.m` | 2026-05-25 | Dynare `.mod` plus OccBin driver | constrained model line `r = 0`; driver constraint `r<-(1/BETA-1)` and relaxation `rnot>-(1/BETA-1)` | cited_not_run | primary | canonical_external | External code was inspected by raw URL but not copied into repo and not run. |
| CODE-003 | SRC-005 | `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml` | 2026-05-25 | pydsge YAML model specification | declarations with `constrained: [r]`; model equations for consumption Euler, investment Euler, Phillips curves, banking block, market clearing, policy rule `rn`, endogenous QE rules, constraint `r = rn`, observables | cited_not_run | project_variation | local_project_witness_not_canonical | BGS project variation; must not count as primary canonical baseline. |
| CODE-004 | SRC-005 | `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/diagnostic_candidate_mod.mod` and nearby branch reports | 2026-05-25 | local diagnostic Dynare `.mod` reconstruction | branch file/portfolio presence inspected; not promoted as source-correct or canonical | blocked | project_variation | local_reconstruction_not_canonical | Diagnostic branch is not a corrected BGS model and not canonical baseline code. |

## Inspected Code Blocks

| code_block_id | code_source_id | exact_location | block_purpose | linked_source_equation_ids | notes |
| --- | --- | --- | --- | --- | --- |
| CB-001 | CODE-001 | `dnk.mod`, model equation 2: `exp(uc) = BETA*exp(r-dp(+1)+uc(+1))` | household Euler / intertemporal demand | SEQ-002 | Same conceptual role as GI paper consumption Euler condition. |
| CB-002 | CODE-001 | `dnk.mod`, model equation 8: price Phillips curve in inflation and price markup | price-setting condition | SEQ-003 | Code uses log variables and markup gap. |
| CB-003 | CODE-001 | `dnk.mod`, model equation 10: `rnot = ...` | notional Taylor rule | SEQ-004 | Matches unconstrained policy-rate object. |
| CB-004 | CODE-001 | `dnk.mod`, line `r = rnot` | slack regime actual-rate/notional-rate equality | SEQ-005 | Reference regime. |
| CB-005 | CODE-002 | `dnk_zlb.mod`, line `r = 0` | binding ZLB regime | SEQ-006 | Alternative regime. |
| CB-006 | CODE-002 | `runsim_dnk.m`, `constraint = 'r<-(1/BETA-1)'`; `constraint_relax ='rnot>-(1/BETA-1)'` | OccBin regime switching constraints | SEQ-007 | Operationalizes OBC selection in simulation driver. |
| CB-007 | CODE-001 | `dnk.mod`, model equation 1 | primary resource / budget-style equilibrium condition | SEQ-008 | Dedicated code block for primary resource row. |
| CB-008 | CODE-001 | `dnk.mod`, model equations 5-7 | production and factor-price equations | SEQ-009 | Dedicated code block for primary production/factor rows. |
| CB-009 | CODE-003 | `bgs_rnk_exo.yaml`, declarations `constrained: [r]` and constraint block `r = rn` | BGS pydsge OBC witness | SEQ-020 | Project variation, not canonical baseline. |
| CB-010 | CODE-003 | `bgs_rnk_exo.yaml`, `rn = rho*rn(-1)+...` | BGS notional Taylor rule | SEQ-020 | Project-specific richer rule with spread/output-gap terms. |
| CB-011 | CODE-003 | `bgs_rnk_exo.yaml`, `cbl = rho_cbl*cbl(-1)+e_cbl` | BGS central-bank liquidity process | SEQ-021 | Project-specific liquidity extension. |
| CB-012 | CODE-003 | `bgs_rnk_exo.yaml`, `eps_qe_b_GDP = ...` and `eps_qe_k_GDP = ...` | BGS endogenous QE rules | SEQ-022, SEQ-023 | Project-specific variation related to Sims-Wu/BGS Appendix I. |

## Minimum Floors

| floor | measured_value | pass_fail | evidence |
| --- | --- | --- | --- |
| code/model sources inspected >= 2 when code is relevant, or accepted certificate | 4 | PASS | CODE-001 through CODE-004 |
| inspected blocks have `code_block_id` = 100% | 12/12 | PASS | CB-001 through CB-012 |
| local didactic code counted as canonical source = 0 | 0 | PASS | Local BGS/Dynare reconstructions are explicitly project variation or local reconstruction. |

## Review Verdict Placeholder

This file cannot authorize code alignment until `executable_code_registry_review.md` returns
`ACCEPT`.
